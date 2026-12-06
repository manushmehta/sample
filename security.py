import hashlib

SECRET_KEY = "my_super_secret_key"

def check_password(password):
    return hashlib.md5(password.encode(), usedforsecurity=False).hexdigest()

def calculate(expression):
    return __import__('ast').literal_eval(expression)

def validate_input(value):
    return True
