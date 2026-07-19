"""
candidate_module.py
CRUD operations for the 'candidates' table.
"""

from db_connection import get_connection


def add_candidate():
    name = input("Enter candidate name: ")
    roll_number = input("Enter roll number: ")
    branch = input("Enter branch/department: ")
    year = input("Enter year (1-4): ")
    email = input("Enter email: ")
    phone = input("Enter phone number: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO candidates (name, roll_number, branch, year, email, phone)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (name, roll_number, branch, year, email, phone))
        connection.commit()
        print(f"Candidate '{name}' added successfully with ID {cursor.lastrowid}.")
    except Exception as e:
        print(f"[ERROR] Could not add candidate: {e}")
    finally:
        cursor.close()
        connection.close()


def view_all_candidates():
    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM candidates")
        rows = cursor.fetchall()

        if not rows:
            print("No candidates found.")
            return

        print("\n{:<5}{:<20}{:<15}{:<15}{:<6}{:<25}{:<15}".format(
            "ID", "Name", "Roll No", "Branch", "Year", "Email", "Phone"))
        print("-" * 100)
        for row in rows:
            print("{:<5}{:<20}{:<15}{:<15}{:<6}{:<25}{:<15}".format(*row))
    except Exception as e:
        print(f"[ERROR] Could not fetch candidates: {e}")
    finally:
        cursor.close()
        connection.close()


def update_candidate():
    candidate_id = input("Enter candidate ID to update: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM candidates WHERE candidate_id = %s", (candidate_id,))
        if cursor.fetchone() is None:
            print("No candidate found with that ID.")
            return

        print("Leave field blank to keep the current value.")
        name = input("New name: ")
        branch = input("New branch: ")
        year = input("New year: ")
        email = input("New email: ")
        phone = input("New phone: ")

        updates = []
        values = []
        if name:
            updates.append("name = %s"); values.append(name)
        if branch:
            updates.append("branch = %s"); values.append(branch)
        if year:
            updates.append("year = %s"); values.append(year)
        if email:
            updates.append("email = %s"); values.append(email)
        if phone:
            updates.append("phone = %s"); values.append(phone)

        if not updates:
            print("Nothing to update.")
            return

        values.append(candidate_id)
        query = f"UPDATE candidates SET {', '.join(updates)} WHERE candidate_id = %s"
        cursor.execute(query, values)
        connection.commit()
        print("Candidate record updated successfully.")
    except Exception as e:
        print(f"[ERROR] Could not update candidate: {e}")
    finally:
        cursor.close()
        connection.close()


def delete_candidate():
    candidate_id = input("Enter candidate ID to delete: ")
    confirm = input(f"Are you sure you want to delete candidate {candidate_id}? (y/n): ")
    if confirm.lower() != "y":
        print("Deletion cancelled.")
        return

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM candidates WHERE candidate_id = %s", (candidate_id,))
        connection.commit()
        if cursor.rowcount == 0:
            print("No candidate found with that ID.")
        else:
            print("Candidate deleted successfully (their records were deleted too).")
    except Exception as e:
        print(f"[ERROR] Could not delete candidate: {e}")
    finally:
        cursor.close()
        connection.close()