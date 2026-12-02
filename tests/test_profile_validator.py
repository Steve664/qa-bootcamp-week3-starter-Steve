import pytest
from profile_validator import User, is_notified

@pytest.mark.parametrize(
    "user, expected",
    [
        (User(1, "john", {"notifications": True}), True),
        (User(2, "jane"), False),
        (User(3, "toby", {"notifications": False}), False),
        #new test case for notifications set to a non-boolean value
        (User(4, "alex", {"notifications": "yes"}), False),
    ],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected