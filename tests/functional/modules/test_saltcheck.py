import pytest

pytestmark = [
    pytest.mark.requires_salt_modules("saltcheck.example_function"),
]


@pytest.fixture
def saltcheck(modules):
    return modules.saltcheck


def test_replace_this_this_with_something_meaningful(saltcheck):
    echo_str = "Echoed!"
    res = saltcheck.example_function(echo_str)
    assert res == echo_str
