"""
Unit tests for the saltcheck execution module.

Converted from Salt's legacy unittest suite
``tests/unit/modules/test_saltcheck.py`` (saltstack/salt@e25996f4fcc9).
Test names are kept unchanged so every original test maps 1:1 to a
pytest node ID in this module.
"""

# pylint: disable=singleton-comparison

from unittest.mock import MagicMock
from unittest.mock import patch

import pytest
import salt.config

from saltext.saltcheck.modules import saltcheck


@pytest.fixture
def configure_loader_modules(tmp_path):
    # Setting the environment to be local
    local_opts = salt.config.minion_config(None, minion_id="client-test-minion")
    local_opts["file_client"] = "local"
    local_opts["conf_file"] = "/etc/salt/minion"
    local_opts["root_dir"] = str(tmp_path)
    local_opts["cachedir"] = str(tmp_path / "var" / "cache" / "salt" / "minion")
    (tmp_path / "var" / "cache" / "salt" / "minion").mkdir(parents=True, exist_ok=True)
    with patch("salt.config.minion_config", MagicMock(return_value=local_opts)):
        yield {
            saltcheck: {
                "__opts__": local_opts,
                "__salt__": {"state.show_top": MagicMock()},
            }
        }


@pytest.mark.slow_test
def test_call_salt_command():
    """test simple test.echo module"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "sys.list_modules": MagicMock(return_value=["module1"]),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        returned = sc_instance._call_salt_command(fun="test.echo", args=["hello"], kwargs=None)
        assert returned == "hello"


@pytest.mark.slow_test
def test_call_salt_command2():
    """test simple test.echo module again"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "sys.list_modules": MagicMock(return_value=["module1"]),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        returned = sc_instance._call_salt_command(fun="test.echo", args=["hello"], kwargs=None)
        assert returned != "not-hello"


def test_call_saltcheck_with_proxy():
    """test fail to load saltcheck module if proxy"""
    with (
        patch.dict(
            saltcheck.__salt__,
            {
                "config.get": MagicMock(return_value=True),
                "sys.list_modules": MagicMock(return_value=["module1"]),
                "cp.cache_master": MagicMock(return_value=[True]),
            },
        ),
        patch("salt.utils.platform.is_proxy", MagicMock(return_value=[True])),
    ):
        ret, message = saltcheck.__virtual__()
        assert not ret
        assert (
            message == "The saltcheck execution module failed to load: only available on"
            " minions."
        )


def test__assert_equal1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = {"a": 1, "b": 2}
        bbb = {"a": 1, "b": 2}
        mybool = sc_instance._SaltCheck__assert_equal(aaa, bbb)
        assert mybool


def test__assert_equal2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_equal(False, True)
        assert mybool != True


def test__assert_not_equal1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = {"a": 1, "b": 2}
        bbb = {"a": 1, "b": 2, "c": 3}
        mybool = sc_instance._SaltCheck__assert_not_equal(aaa, bbb)
        assert mybool


def test__assert_not_equal2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = {"a": 1, "b": 2}
        bbb = {"a": 1, "b": 2}
        mybool = sc_instance._SaltCheck__assert_not_equal(aaa, bbb)
        assert mybool != True


def test__assert_true1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_equal(True, True)
        assert mybool


def test__assert_true2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_equal(False, True)
        assert mybool != True


def test__assert_false1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_false(False)
        assert mybool


def test__assert_false2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_false(True)
        assert mybool != True


def test__assert_in1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = "bob"
        mylist = ["alice", "bob", "charles", "dana"]
        mybool = sc_instance._SaltCheck__assert_in(aaa, mylist)
        assert mybool


def test__assert_in2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = "elaine"
        mylist = ["alice", "bob", "charles", "dana"]
        mybool = sc_instance._SaltCheck__assert_in(aaa, mylist)
        assert mybool != True


def test__assert_not_in1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = "elaine"
        mylist = ["alice", "bob", "charles", "dana"]
        mybool = sc_instance._SaltCheck__assert_not_in(aaa, mylist)
        assert mybool


def test__assert_not_in2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = "bob"
        mylist = ["alice", "bob", "charles", "dana"]
        mybool = sc_instance._SaltCheck__assert_not_in(aaa, mylist)
        assert mybool != True


def test__assert_greater1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 110
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_greater(aaa, bbb)
        assert mybool


def test__assert_greater2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 100
        bbb = 110
        mybool = sc_instance._SaltCheck__assert_greater(aaa, bbb)
        assert mybool != True


def test__assert_greater3():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 100
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_greater(aaa, bbb)
        assert mybool != True


def test__assert_greater_equal1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 110
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_greater_equal(aaa, bbb)
        assert mybool


def test__assert_greater_equal2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 100
        bbb = 110
        mybool = sc_instance._SaltCheck__assert_greater_equal(aaa, bbb)
        assert mybool != True


def test__assert_greater_equal3():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 100
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_greater_equal(aaa, bbb)
        assert mybool == "Pass"


def test__assert_less1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 99
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_less(aaa, bbb)
        assert mybool


def test__assert_less2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 110
        bbb = 99
        mybool = sc_instance._SaltCheck__assert_less(aaa, bbb)
        assert mybool != True


def test__assert_less3():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 100
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_less(aaa, bbb)
        assert mybool != True


def test__assert_less_equal1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 99
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_less_equal(aaa, bbb)
        assert mybool


def test__assert_less_equal2():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 110
        bbb = 99
        mybool = sc_instance._SaltCheck__assert_less_equal(aaa, bbb)
        assert mybool != True


def test__assert_less_equal3():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        aaa = 100
        bbb = 100
        mybool = sc_instance._SaltCheck__assert_less_equal(aaa, bbb)
        assert mybool == "Pass"


def test__assert_empty():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_empty("")
        assert mybool == "Pass"


def test__assert_empty_fail():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_empty("data")
        assert mybool != "Pass"


def test__assert__not_empty():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_not_empty("data")
        assert mybool == "Pass"


def test__assert__not_empty_fail():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        sc_instance = saltcheck.SaltCheck()
        mybool = sc_instance._SaltCheck__assert_not_empty("")
        assert mybool != "Pass"


@pytest.mark.slow_test
def test_run_test_1():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        returned = saltcheck.run_test(
            test={
                "module_and_function": "test.echo",
                "assertion": "assertEqual",
                "expected_return": "This works!",
                "args": ["This works!"],
            }
        )
        assert returned["status"] == "Pass"


def test_run_test_muliassert():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        returned = saltcheck.run_test(
            test={
                "module_and_function": "test.echo",
                "assertions": [
                    {"assertion": "assertEqual", "expected_return": "This works!"},
                    {"assertion": "assertEqual", "expected_return": "This works!"},
                ],
                "args": ["This works!"],
            }
        )
        assert returned["status"] == "Pass"


def test_run_test_muliassert_failure():
    """test"""
    with patch.dict(
        saltcheck.__salt__,
        {
            "config.get": MagicMock(return_value=True),
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
            "cp.cache_master": MagicMock(return_value=[True]),
        },
    ):
        returned = saltcheck.run_test(
            test={
                "module_and_function": "test.echo",
                "assertions": [
                    {"assertion": "assertEqual", "expected_return": "WRONG"},
                    {"assertion": "assertEqual", "expected_return": "This works!"},
                ],
                "args": ["This works!"],
            }
        )
        assert returned["status"] == "Fail"


def test_report_highstate_tests():
    """test report_highstate_tests"""
    expected_output = {
        "TEST REPORT RESULTS": {
            "States missing tests": ["state1"],
            "Missing Tests": 1,
            "States with tests": ["found"],
        }
    }
    with patch("saltext.saltcheck.modules.saltcheck._get_top_states") as mocked_get_top:
        mocked_get_top.return_value = ["state1", "found"]
        with patch("saltext.saltcheck.modules.saltcheck.StateTestLoader") as mocked_stl:
            instance = mocked_stl.return_value
            instance.found_states = ["found"]
            returned = saltcheck.report_highstate_tests()
            assert returned == expected_output


def test_validation():
    """test validation of tests"""
    sc_instance = saltcheck.SaltCheck()

    # Fail on empty test
    test_dict = {}
    expected_return = False
    val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
    assert val_ret == expected_return

    # Succeed on standard test
    test_dict = {
        "module_and_function": "test.echo",
        "args": ["hello"],
        "kwargs": {},
        "assertion": "assertEqual",
        "expected_return": "hello",
    }
    expected_return = True
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Succeed on standard test with older expected-return syntax
    test_dict = {
        "module_and_function": "test.echo",
        "args": ["hello"],
        "kwargs": {},
        "assertion": "assertEqual",
        "expected-return": "hello",
    }
    expected_return = True
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Do not require expected_return for some assertions
    assertions = ["assertEmpty", "assertNotEmpty", "assertTrue", "assertFalse"]
    for assertion in assertions:
        test_dict = {"module_and_function": "test.echo", "args": ["hello"]}
        test_dict["assertion"] = assertion
        expected_return = True
        with patch.dict(
            saltcheck.__salt__,
            {
                "sys.list_modules": MagicMock(return_value=["test"]),
                "sys.list_functions": MagicMock(return_value=["test.echo"]),
            },
        ):
            val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
            assert val_ret == expected_return

    # Fail on invalid module
    test_dict = {
        "module_and_function": "broken.echo",
        "args": ["hello"],
        "kwargs": {},
        "assertion": "assertEqual",
        "expected_return": "hello",
    }
    expected_return = False
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Fail on invalid function
    test_dict = {
        "module_and_function": "test.broken",
        "args": ["hello"],
        "kwargs": {},
        "assertion": "assertEqual",
        "expected_return": "hello",
    }
    expected_return = False
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Fail on missing expected_return
    test_dict = {
        "module_and_function": "test.echo",
        "args": ["hello"],
        "kwargs": {},
        "assertion": "assertEqual",
    }
    expected_return = False
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Fail on empty expected_return
    test_dict = {
        "module_and_function": "test.echo",
        "args": ["hello"],
        "kwargs": {},
        "assertion": "assertEqual",
        "expected_return": None,
    }
    expected_return = False
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Succeed on m_and_f saltcheck.state_apply with only args
    test_dict = {"module_and_function": "saltcheck.state_apply", "args": ["common"]}
    expected_return = True
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["saltcheck"]),
            "sys.list_functions": MagicMock(return_value=["saltcheck.state_apply"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return

    # Succeed on multiple assertions
    test_dict = {
        "module_and_function": "test.echo",
        "args": ["somearg"],
        "assertions": [
            {
                "assertion": "assertEqual",
                "assertion_section": "0:program",
                "expected_return": "systemd-resolve",
            },
            {
                "assertion": "assertEqual",
                "assertion_section": "0:proto",
                "expected_return": "udp",
            },
        ],
    }
    expected_return = True
    with patch.dict(
        saltcheck.__salt__,
        {
            "sys.list_modules": MagicMock(return_value=["test"]),
            "sys.list_functions": MagicMock(return_value=["test.echo"]),
        },
    ):
        val_ret = sc_instance._SaltCheck__is_valid_test(test_dict)
        assert val_ret == expected_return


def test_sls_path_generation():
    """test generation of sls paths"""
    with patch.dict(
        saltcheck.__salt__,
        {"config.get": MagicMock(return_value="saltcheck-tests")},
    ):
        test_loader = saltcheck.StateTestLoader()

        state_name = "teststate"
        expected_return = [
            "salt://teststate/saltcheck-tests",
            "salt:///saltcheck-tests",
        ]
        ret = test_loader._generate_sls_path(state_name)
        assert ret == expected_return

        state_name = "teststate.long.path"
        expected_return = [
            "salt://teststate/long/path/saltcheck-tests",
            "salt://teststate/long/saltcheck-tests",
            "salt://teststate/saltcheck-tests",
        ]
        ret = test_loader._generate_sls_path(state_name)
        assert ret == expected_return

        state_name = "teststate.really.long.path"
        expected_return = [
            "salt://teststate/really/long/path/saltcheck-tests",
            "salt://teststate/really/long/saltcheck-tests",
            "salt://teststate/saltcheck-tests",
        ]
        ret = test_loader._generate_sls_path(state_name)
        assert ret == expected_return


def test_generate_output():
    # passing states
    sc_results = {
        "a_state": {
            "test_id1": {"status": "Pass", "duration": 1.987},
            "test_id2": {"status": "Pass", "duration": 1.123},
        }
    }
    expected_output = [
        {
            "a_state": {
                "test_id1": {"status": "Pass", "duration": 1.987},
                "test_id2": {"status": "Pass", "duration": 1.123},
            }
        },
        {
            "TEST RESULTS": {
                "Execution Time": 3.11,
                "Passed": 2,
                "Failed": 0,
                "Skipped": 0,
                "Missing Tests": 0,
            }
        },
    ]
    ret = saltcheck._generate_out_list(sc_results)
    assert ret == expected_output

    # Skipped
    sc_results = {
        "a_state": {
            "test_id1": {"status": "Skip", "duration": 1.987},
            "test_id2": {"status": "Pass", "duration": 1.123},
        }
    }
    expected_output = [
        {
            "a_state": {
                "test_id1": {"status": "Skip", "duration": 1.987},
                "test_id2": {"status": "Pass", "duration": 1.123},
            }
        },
        {
            "TEST RESULTS": {
                "Execution Time": 3.11,
                "Passed": 1,
                "Failed": 0,
                "Skipped": 1,
                "Missing Tests": 0,
            }
        },
    ]
    ret = saltcheck._generate_out_list(sc_results)
    assert ret == expected_output

    # Failed (does not test setting __context__)
    sc_results = {
        "a_state": {
            "test_id1": {"status": "Failed", "duration": 1.987},
            "test_id2": {"status": "Pass", "duration": 1.123},
        }
    }
    expected_output = [
        {
            "a_state": {
                "test_id1": {"status": "Failed", "duration": 1.987},
                "test_id2": {"status": "Pass", "duration": 1.123},
            }
        },
        {
            "TEST RESULTS": {
                "Execution Time": 3.11,
                "Passed": 1,
                "Failed": 1,
                "Skipped": 0,
                "Missing Tests": 0,
            }
        },
    ]
    ret = saltcheck._generate_out_list(sc_results)
    assert ret == expected_output

    # missing states
    sc_results = {
        "a_state": {
            "test_id1": {"status": "Pass", "duration": 1.987},
            "test_id2": {"status": "Pass", "duration": 1.123},
        },
        "b_state": {},
    }
    expected_output = [
        {
            "a_state": {
                "test_id1": {"status": "Pass", "duration": 1.987},
                "test_id2": {"status": "Pass", "duration": 1.123},
            }
        },
        {"b_state": {}},
        {
            "TEST RESULTS": {
                "Execution Time": 3.11,
                "Passed": 2,
                "Failed": 0,
                "Skipped": 0,
                "Missing Tests": 1,
            }
        },
    ]
    ret = saltcheck._generate_out_list(sc_results)
    assert ret == expected_output

    # Failed with only_fails
    sc_results = {
        "a_state": {
            "test_id1": {
                "assertion1": {
                    "status": "Pass",
                    "module.function [args]": 'cmd.run ["ls /etc/salt/master"]',
                    "saltcheck assertion": "IS NOT EMPTY /etc/salt/master",
                },
                "assertion2": {
                    "status": "Pass",
                    "module.function [args]": 'cmd.run ["ls /etc/salt/master"]',
                    "saltcheck assertion": "master IN /etc/salt/master",
                },
                "status": "Pass",
                "duration": 1.4383,
            },
            "test_id2": {
                "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                "status": "Fail",
                "duration": 0.308,
            },
            "test_id3": {
                "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                "status": "Fail",
                "duration": 0.3073,
            },
        },
        "b_state": {
            "test_id4": {
                "assertion1": {
                    "status": "Pass",
                    "module.function [args]": 'cmd.run ["ls /etc/salt/master"]',
                    "saltcheck assertion": "IS NOT EMPTY /etc/salt/master",
                },
                "assertion2": {
                    "status": "Pass",
                    "module.function [args]": 'cmd.run ["ls /etc/salt/master"]',
                    "saltcheck assertion": "master IN /etc/salt/master",
                },
                "status": "Pass",
                "duration": 0.3057,
            },
            "test_id5": {
                "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                "status": "Fail",
                "duration": 0.3066,
            },
            "test_id6": {
                "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                "status": "Fail",
                "duration": 0.3076,
            },
        },
    }
    expected_output = [
        {
            "a_state": {
                "test_id2": {
                    "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                    "status": "Fail",
                    "duration": 0.308,
                },
                "test_id3": {
                    "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                    "status": "Fail",
                    "duration": 0.3073,
                },
            }
        },
        {
            "b_state": {
                "test_id5": {
                    "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                    "status": "Fail",
                    "duration": 0.3066,
                },
                "test_id6": {
                    "assertion1": {"status": "Fail: /etc/salt/master is not empty"},
                    "status": "Fail",
                    "duration": 0.3076,
                },
            }
        },
        {
            "TEST RESULTS": {
                "Execution Time": 2.9735,
                "Passed": 2,
                "Failed": 4,
                "Skipped": 0,
                "Missing Tests": 0,
            }
        },
    ]
    ret = saltcheck._generate_out_list(sc_results, only_fails=True)
    assert ret == expected_output


# ---------------------------------------------------------------------------
# From Salt's pytest suite ``tests/pytests/unit/modules/test_saltcheck.py``
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("saltenv", ["base", "dev", "howdy"])
def test__get_top_states_call_args(saltenv):
    saltcheck._get_top_states(saltenv=saltenv)
    saltcheck.__salt__["state.show_top"].assert_called_with(saltenv=saltenv)


def test__generate_junit_out_list():
    pytest.importorskip("junit_xml")
    xmldiff = pytest.importorskip("xmldiff.main")
    results = {
        "apache": {
            "echo_test_hello": {"status": "Pass", "duration": 2.5907},
            "echo_test_hello2": {
                "status": "Fail: fail expected is not equal to hello",
                "duration": 0.4503,
            },
            "echo_test_hello3": {"status": "Skip", "duration": 0.0},
        }
    }

    expected = (
        """<?xml version="1.0" ?>\n<testsuites disabled="0" errors="0" failures="1" tests="3" time="3.041">\n"""
        + """\t<testsuite disabled="0" errors="0" failures="1" name="test_results" skipped="1" tests="3" time="3.041">\n"""
        + """\t\t<testcase name="echo_test_hello" time="2.590700"/>\n"""
        + """\t\t<testcase name="echo_test_hello2" time="0.450300">\n"""
        + """\t\t\t<failure type="failure" message="Fail: fail expected is not equal to hello"/>\n\t\t</testcase>\n"""
        + """\t\t<testcase name="echo_test_hello3">\n\t\t\t<skipped type="skipped" message="Skip"/>\n\t\t</testcase>\n"""
        + """\t</testsuite>\n</testsuites>\n"""
    )
    ret = saltcheck._generate_junit_out_list(results)
    diff = xmldiff.diff_texts(ret, expected)
    assert diff == []
