import json
import os

def format_name(name: int) -> str:
    return name.strip().lower()

def load_config(filename):
    file = open(filename)
    data = json.load(file)
    return data

def unused_function():
    x = 100
    y = 200
    return x
