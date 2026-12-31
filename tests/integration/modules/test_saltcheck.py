"""
Integration tests for the saltcheck execution module.

Ported from Salt's legacy ``tests/integration/modules/test_saltcheck.py``
(saltstack/salt@e25996f4fcc9). The original ran through ``salt`` against
a master/minion pair; every test here runs through ``salt``, ``salt-call``
and ``salt-call --local`` to cover the local and master/minion topologies.
"""

import pytest

pytestmark = [
    pytest.mark.slow_test,
]


@pytest.fixture(params=["salt", "salt-call", "salt-call-local"])
def run_function(request, salt_cli, salt_call_cli, minion):
    def _run(fun, *args, **kwargs):
        if request.param == "salt":
            ret = salt_cli.run(fun, *args, minion_tgt=minion.id, **kwargs)
        elif request.param == "salt-call":
            ret = salt_call_cli.run(fun, *args, **kwargs)
        else:
            ret = salt_call_cli.run("--local", fun, *args, **kwargs)
        assert ret.returncode == 0, ret
        return ret.data

    return _run


def test_saltcheck_run(run_function):
    """
    saltcheck.run_test
    """
    saltcheck_test = {
        "module_and_function": "test.echo",
        "assertion": "assertEqual",
        "expected_return": "This works!",
        "args": ["This works!"],
    }
    ret = run_function("saltcheck.run_test", test=saltcheck_test)
    assert ret.get("status") == "Pass"


def test_saltcheck_state(run_function):
    """
    saltcheck.run_state_tests
    """
    saltcheck_test = "validate-saltcheck"
    ret = run_function("saltcheck.run_state_tests", saltcheck_test)
    assert ret[0]["validate-saltcheck"]["echo_test_hello"].get("status") == "Pass"
    assert ret[1]["TEST RESULTS"].get("Failed") == 0


def test_topfile_validation(run_function):
    """
    saltcheck.run_highstate_tests
    """
    expected_top_states = run_function("state.show_top").get("base", [])
    expected_top_states.append("TEST RESULTS")
    ret = run_function("saltcheck.run_highstate_tests")
    for top_state_dict in ret:
        assert list(top_state_dict)[0] in expected_top_states


def test_saltcheck_checkall(run_function):
    """
    Validate saltcheck.run_state_tests check_all for the default saltenv of base.
    validate-saltcheck state hosts a saltcheck-tests directory with 2 .tst files. By running
      check_all=True, both files should be found and show passed results.
    """
    saltcheck_test = "validate-saltcheck"
    ret = run_function("saltcheck.run_state_tests", saltcheck_test, check_all=True)
    assert ret[0]["validate-saltcheck"]["echo_test_hello"].get("status") == "Pass"
    assert ret[0]["validate-saltcheck"]["check_all_validate"].get("status") == "Pass"


def test_saltcheck_checkall_saltenv(run_function):
    """
    Validate saltcheck.run_state_tests check_all for the prod saltenv
    validate-saltcheck state hosts a saltcheck-tests directory with 2 .tst files. By running
      check_all=True, both files should be found and show passed results.
    """
    saltcheck_test = "validate-saltcheck"
    ret = run_function(
        "saltcheck.run_state_tests",
        saltcheck_test,
        saltenv="prod",
        check_all=True,
    )
    assert ret[0]["validate-saltcheck"]["echo_test_prod_env"].get("status") == "Pass"
    assert ret[0]["validate-saltcheck"]["check_all_validate_prod"].get("status") == "Pass"


def test_saltcheck_saltenv(run_function):
    """
    Validate saltcheck.run_state_tests for the prod saltenv
    """
    saltcheck_test = "validate-saltcheck"
    ret = run_function("saltcheck.run_state_tests", saltcheck_test, saltenv="prod")
    assert ret[0]["validate-saltcheck"]["echo_test_prod_env"].get("status") == "Pass"
