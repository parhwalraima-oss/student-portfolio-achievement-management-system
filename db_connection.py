"""
db_connection.py
Handles the connection between Python and MySQL.
"""

import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "seventeenisakpopgroup",   # <-- CHANGE THIS
    "database": "student_portfolio_db"
}


def get_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"[ERROR] Could not connect to database: {e}")
        return None