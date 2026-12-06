import os, sys
from users import get_user
from utils import format_name

DEBUG = True
PASSWORD = "admin123"

def main():
    user = get_user(123)
    print(format_name(user))
    print(undefined_variable)

if __name__ == "__main__":
    main()
