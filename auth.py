"""
auth.py
Handles admin authentication for the system.
"""

import hashlib
from db_connection import get_connection


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_admin(username, password):
    connection = get_connection()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        hashed_pw = hash_password(password)
        query = "INSERT INTO admins (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, hashed_pw))
        connection.commit()
        print("Admin account created successfully.")
        return True
    except Exception as e:
        print(f"[ERROR] Could not register admin: {e}")
        return False
    finally:
        cursor.close()
        connection.close()


def login(username, password):
    connection = get_connection()
    if connection is None:
        return False

    try:
        cursor = connection.cursor()
        hashed_pw = hash_password(password)
        query = "SELECT * FROM admins WHERE username = %s AND password = %s"
        cursor.execute(query, (username, hashed_pw))
        result = cursor.fetchone()
        return result is not None
    except Exception as e:
        print(f"[ERROR] Login failed: {e}")
        return False
    finally:
        cursor.close()
        connection.close()