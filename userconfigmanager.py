test_settings = {
    'theme': 'light',
    'language': 'english',
    'notifications': 'enabled',
}


def add_setting(settings, kv_pair):
    key, value = kv_pair
    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(settings, kv_pair):
    key, value = kv_pair
    key = key.lower()
    value = value.lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"

    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(settings, key):
    key = key.lower()

    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"

    return "Setting not found!"


def view_settings(settings):
    if not settings:
        return "No settings available."

    result = "Current User Settings:\n"
    for key, value in settings.items():
        result += f"{key.capitalize()}: {value}\n"
    return result



# Test add
print(add_setting({'theme': 'light'}, ('THEME', 'dark')))
# Setting 'theme' already exists! Cannot add a new setting with this name.

print(add_setting({'theme': 'light'}, ('volume', 'high')))
# Setting 'volume' added with value 'high' successfully!

# Test update
print(update_setting({'theme': 'light'}, ('THEME', 'dark')))
# Setting 'theme' updated to 'dark' successfully!

print(update_setting({'theme': 'light'}, ('volume', 'high')))
# Setting 'volume' does not exist! Cannot update a non-existing setting.

# Test delete
print(delete_setting({'theme': 'light', 'language': 'english'}, 'THEME'))
# Setting 'theme' deleted successfully!

print(delete_setting({'theme': 'light'}, 'volume'))
# Setting not found!

# Test view
print(repr(view_settings({})))
# 'No settings available.'

print(repr(view_settings({'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'})))
# 'Current User Settings:\nTheme: dark\nNotifications: enabled\nVolume: high\n'
