"""
setup_admin.py
Run this file ONCE before using the main program to create
the first admin account.
"""

from auth import register_admin

print("=== Create Admin Account ===")
username = input("Choose admin username: ")
password = input("Choose admin password: ")

register_admin(username, password)