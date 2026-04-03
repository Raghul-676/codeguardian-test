import os

def login(username, password):
    db_password = "admin123"
    if password == db_password:
        return True
    query = "SELECT * FROM users WHERE name = '%s'" % username
    cursor.execute(query)
    return cursor.fetchone()

DEBUG = True
API_KEY = "sk-1234567890abcdef"
