"""
record_module.py
CRUD operations for the 'records' table.
Each record is linked to a candidate through the candidate_id
foreign key - one candidate can have many records.
"""

from db_connection import get_connection


def add_record():
    candidate_id = input("Enter candidate ID this record belongs to: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT name FROM candidates WHERE candidate_id = %s", (candidate_id,))
        candidate = cursor.fetchone()
        if candidate is None:
            print("No candidate found with that ID. Add the candidate first.")
            return

        title = input("Enter record title: ")
        print("Categories: Academic / Sports / Technical / Co-curricular / Other")
        category = input("Enter category: ")
        description = input("Enter description: ")
        date_achieved = input("Enter date achieved (YYYY-MM-DD): ")
        issued_by = input("Enter issuing authority/organization: ")
        points = input("Enter points/score (numeric, default 0): ") or 0

        query = """
            INSERT INTO records
            (candidate_id, title, category, description, date_achieved, issued_by, points)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (candidate_id, title, category, description,
                                date_achieved, issued_by, points))
        connection.commit()
        print(f"Record '{title}' added for {candidate[0]}.")
    except Exception as e:
        print(f"[ERROR] Could not add record: {e}")
    finally:
        cursor.close()
        connection.close()


def view_records_by_candidate():
    candidate_id = input("Enter candidate ID: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM records WHERE candidate_id = %s", (candidate_id,))
        rows = cursor.fetchall()

        if not rows:
            print("No records found for this candidate.")
            return

        print("\n{:<5}{:<12}{:<25}{:<15}{:<12}{:<20}{:<8}".format(
            "ID", "CandidateID", "Title", "Category", "Date", "Issued By", "Points"))
        print("-" * 100)
        for row in rows:
            print("{:<5}{:<12}{:<25}{:<15}{:<12}{:<20}{:<8}".format(
                row[0], row[1], row[2], row[3], str(row[5]), row[6], row[7]))
    except Exception as e:
        print(f"[ERROR] Could not fetch records: {e}")
    finally:
        cursor.close()
        connection.close()


def view_all_records():
    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM records")
        rows = cursor.fetchall()

        if not rows:
            print("No records found.")
            return

        for row in rows:
            print(row)
    except Exception as e:
        print(f"[ERROR] Could not fetch records: {e}")
    finally:
        cursor.close()
        connection.close()


def update_record():
    record_id = input("Enter record ID to update: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM records WHERE record_id = %s", (record_id,))
        if cursor.fetchone() is None:
            print("No record found with that ID.")
            return

        print("Leave field blank to keep the current value.")
        title = input("New title: ")
        category = input("New category: ")
        description = input("New description: ")
        points = input("New points: ")

        updates = []
        values = []
        if title:
            updates.append("title = %s"); values.append(title)
        if category:
            updates.append("category = %s"); values.append(category)
        if description:
            updates.append("description = %s"); values.append(description)
        if points:
            updates.append("points = %s"); values.append(points)

        if not updates:
            print("Nothing to update.")
            return

        values.append(record_id)
        query = f"UPDATE records SET {', '.join(updates)} WHERE record_id = %s"
        cursor.execute(query, values)
        connection.commit()
        print("Record updated successfully.")
    except Exception as e:
        print(f"[ERROR] Could not update record: {e}")
    finally:
        cursor.close()
        connection.close()


def delete_record():
    record_id = input("Enter record ID to delete: ")
    confirm = input(f"Are you sure you want to delete record {record_id}? (y/n): ")
    if confirm.lower() != "y":
        print("Deletion cancelled.")
        return

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM records WHERE record_id = %s", (record_id,))
        connection.commit()
        if cursor.rowcount == 0:
            print("No record found with that ID.")
        else:
            print("Record deleted successfully.")
    except Exception as e:
        print(f"[ERROR] Could not delete record: {e}")
    finally:
        cursor.close()
        connection.close()