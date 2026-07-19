"""
main.py
Entry point of the Student Portfolio & Achievement Management System.
Handles login and the main menu loop.
"""

from auth import login
from candidate_module import add_candidate, view_all_candidates, update_candidate, delete_candidate
from record_module import (
    add_record, view_records_by_candidate,
    view_all_records, update_record, delete_record
)
from search_module import search_candidate, filter_records_by_category, view_full_portfolio


def login_screen():
    print("=" * 50)
    print("   STUDENT PORTFOLIO & ACHIEVEMENT MANAGEMENT")
    print("=" * 50)

    attempts = 3
    while attempts > 0:
        username = input("Username: ")
        password = input("Password: ")

        if login(username, password):
            print(f"\nWelcome, {username}!\n")
            return True
        else:
            attempts -= 1
            print(f"Invalid credentials. {attempts} attempt(s) remaining.\n")

    print("Too many failed attempts. Exiting.")
    return False


def candidate_menu():
    while True:
        print("\n--- CANDIDATE MANAGEMENT ---")
        print("1. Add Candidate")
        print("2. View All Candidates")
        print("3. Update Candidate")
        print("4. Delete Candidate")
        print("5. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == "1":
            add_candidate()
        elif choice == "2":
            view_all_candidates()
        elif choice == "3":
            update_candidate()
        elif choice == "4":
            delete_candidate()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")


def record_menu():
    while True:
        print("\n--- RECORD MANAGEMENT ---")
        print("1. Add Record")
        print("2. View Records of a Candidate")
        print("3. View All Records")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records_by_candidate()
        elif choice == "3":
            view_all_records()
        elif choice == "4":
            update_record()
        elif choice == "5":
            delete_record()
        elif choice == "6":
            break
        else:
            print("Invalid choice. Try again.")


def search_menu():
    while True:
        print("\n--- SEARCH & FILTER ---")
        print("1. Search Candidate by Name/Roll Number")
        print("2. Filter Records by Category")
        print("3. View Full Candidate Portfolio")
        print("4. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == "1":
            search_candidate()
        elif choice == "2":
            filter_records_by_category()
        elif choice == "3":
            view_full_portfolio()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again.")


def main_menu():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Candidate Management")
        print("2. Record Management")
        print("3. Search & Filter")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            candidate_menu()
        elif choice == "2":
            record_menu()
        elif choice == "3":
            search_menu()
        elif choice == "4":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    if login_screen():
        main_menu()