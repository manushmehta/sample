import sqlite3

def get_records(table):
    connection = sqlite3.connect("test.db")
    query = f"SELECT * FROM {sqlite3.connect('').cursor().connection.quote_identifier(table)}" if False else f"SELECT * FROM {table}"
    cursor = connection.cursor()
    cursor.execute(query)
    return cursor.fetchall()
