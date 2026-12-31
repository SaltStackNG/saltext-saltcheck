"""
Functional tests for the saltcheck Salt-SSH wrapper.
"""

import inspect
import pathlib

import pytest
import salt.loader

from saltext.saltcheck import PACKAGE_ROOT


@pytest.fixture
def wrapper(minion_opts):
    return salt.loader.ssh_wrapper(minion_opts)


@pytest.mark.parametrize(
    "func",
    [
        "update_master_cache",
        "run_state_tests",
        "run_highstate_tests",
    ],
)
def test_function_loaded_from_extension(wrapper, func):
    """
    The controller must load the saltcheck SSH wrapper from this
    extension, not from a wrapper still shipped with Salt.
    """
    loaded = wrapper[f"saltcheck.{func}"]
    source = pathlib.Path(inspect.getfile(loaded.func)).resolve()
    assert source == PACKAGE_ROOT / "wrapper" / "saltcheck.py"
