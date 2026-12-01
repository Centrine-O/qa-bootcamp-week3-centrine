# Toolshop shopper profiles. Settings are optional, like settings? in TypeScript.

# Wants every deal alert
wanjiku = {
    'id': 101,
    'username': 'wanjiku_tools',
    'settings': {'notifications': True},
}

# Never opened the settings page
otieno = {
    'id': 102,
    'username': 'otieno_diy',
}

# Opened settings but never picked anything
achieng = {
    'id': 103,
    'username': 'achieng_builds',
    'settings': {},
}

# Turned alerts off on purpose
kamau = {
    'id': 104,
    'username': 'kamau_pliers',
    'settings': {'notifications': False},
}


def is_notified(user: dict) -> bool:
    # Missing settings or a missing notifications value both count as "no"
    settings = user.get('settings') or {}
    return settings.get('notifications', False)


for shopper in [wanjiku, otieno, achieng, kamau]:
    status = 'gets alerts' if is_notified(shopper) else 'no alerts'
    print(f"#{shopper['id']} {shopper['username']}: {status}")
