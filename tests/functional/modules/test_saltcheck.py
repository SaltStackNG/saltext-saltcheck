"""
Functional tests for the saltcheck execution module, run through the
real Salt loader.

``test_saltcheck_render_pyobjects_state`` and
``test_saltcheck_allow_remote_fileclient`` are ported from Salt's
``tests/pytests/functional/modules/test_saltcheck.py``
(saltstack/salt@e25996f4fcc9).
"""

import inspect
import pathlib

import pytest

from saltext.saltcheck import PACKAGE_ROOT

pytestmark = [
    pytest.mark.requires_salt_modules("saltcheck.run_test"),
]


@pytest.fixture
def saltcheck(modules):
    return modules.saltcheck


@pytest.mark.parametrize(
    "func",
    [
        "run_test",
        "state_apply",
        "run_state_tests",
        "run_state_tests_ssh",
        "run_highstate_tests",
        "report_highstate_tests",
    ],
)
def test_function_loaded_from_extension(modules, func):
    """
    The loader must serve every public saltcheck function from this
    extension, not from a saltcheck module still shipped with Salt.
    """
    loaded = modules[f"saltcheck.{func}"]
    source = pathlib.Path(inspect.getfile(loaded.func)).resolve()
    assert source == PACKAGE_ROOT / "modules" / "saltcheck.py"


def test_saltcheck_render_pyobjects_state(state_tree, saltcheck):
    with pytest.helpers.temp_file("pyobj_touched.txt") as tpath:
        _run_pyobjects_state(state_tree, saltcheck, tpath)


def _run_pyobjects_state(state_tree, saltcheck, tpath):
    # Forward slashes keep Windows paths free of backslash escapes in the
    # Python (pyobjects) and YAML (.tst) sources below.
    tpath = pathlib.Path(tpath).as_posix()
    sls_content = f"""
    #!pyobjects

    File.touch("{tpath}")
    """
    tst_content = f"""
    is_stuff_there:
      module_and_function: file.file_exists
      args:
        - "{tpath}"
      assertion: assertTrue
    """
    with (
        pytest.helpers.temp_file("pyobj_touched/init.sls", sls_content, state_tree),
        pytest.helpers.temp_file("pyobj_touched/saltcheck-tests/init.tst", tst_content, state_tree),
    ):
        ret = saltcheck.run_state_tests("pyobj_touched")
        assert ret[0]["pyobj_touched"]["is_stuff_there"]["status"] == "Pass"
        assert ret[1]["TEST RESULTS"]["Passed"] == 1
        assert ret[1]["TEST RESULTS"]["Missing Tests"] == 0
        assert ret[1]["TEST RESULTS"]["Failed"] == 0
        assert ret[1]["TEST RESULTS"]["Skipped"] == 0


def test_saltcheck_allow_remote_fileclient(state_tree, saltcheck):
    sls_content = """
    test_state:
      test.show_notification:
        - text: The test state
    """

    tst_content = """
    test cp.cache_file:
      module_and_function: cp.cache_file
      args:
        - salt://sltchk_remote/download_me.txt
      kwargs:
        saltenv: base
      assertion: assertNotEmpty
      output_details: True
    """

    with (
        pytest.helpers.temp_file("sltchk_remote/init.sls", sls_content, state_tree),
        pytest.helpers.temp_file("sltchk_remote/saltcheck-tests/init.tst", tst_content, state_tree),
        pytest.helpers.temp_file("sltchk_remote/download_me.txt", "salty", state_tree),
    ):
        ret = saltcheck.run_state_tests("sltchk_remote")
        assert ret[0]["sltchk_remote"]["test cp.cache_file"]["status"] == "Pass"
        assert ret[1]["TEST RESULTS"]["Passed"] == 1
        assert ret[1]["TEST RESULTS"]["Missing Tests"] == 0
        assert ret[1]["TEST RESULTS"]["Failed"] == 0
        assert ret[1]["TEST RESULTS"]["Skipped"] == 0
