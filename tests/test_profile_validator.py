import pytest

from profile_validator import is_notified


@pytest.mark.parametrize("user, expected", [
    ({'id': 101, 'username': 'wanjiku_tools', 'settings': {'notifications': True}}, True),
    ({'id': 102, 'username': 'otieno_diy'}, False),
    ({'id': 103, 'username': 'achieng_builds', 'settings': {}}, False),
    ({'id': 105, 'username': 'none_settings', 'settings': None}, False),
    ({'id': 104, 'username': 'kamau_pliers', 'settings': {'notifications': False}}, False),
], ids=[
    "notifications on",
    "no settings",
    "empty settings",
    "settings is None",
    "notifications off",
])
def test_is_notified(user, expected):
    assert is_notified(user) is expected
