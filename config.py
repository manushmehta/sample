# Removed unused import of os

DATABASE_PASSWORD = "password123"
API_KEY = "123456789abcdef"

def get_setting(key):
    settings = {"debug": True, "port": "8080"}
    return settings[key]

def is_production():
    return not get_setting("debug")
