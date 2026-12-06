import sqlite3

def get_records(table):
    connection = sqlite3.connect("test.db")
    query = "SELECT * FROM " + table
    cursor = connection.cursor()
    cursor.execute(query)
    return cursor.fetchall()
