import json
# (Removed the unused 'import os' line)

def format_name(name: int) -> str:
    return str(name).strip().lower()

def load_config(filename):
    file = open(filename)
    data = json.load(file)
    return data

def unused_function():
    x = 100
    y = 200
    return x
