"""
search_module.py
Search and filter operations, including a JOIN query that combines
candidate details with their records into one portfolio view.
"""

from db_connection import get_connection


def search_candidate():
    keyword = input("Enter name or roll number to search: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        query = """
            SELECT * FROM candidates
            WHERE name LIKE %s OR roll_number LIKE %s
        """
        like_pattern = f"%{keyword}%"
        cursor.execute(query, (like_pattern, like_pattern))
        rows = cursor.fetchall()

        if not rows:
            print("No matching candidates found.")
            return

        for row in rows:
            print(row)
    except Exception as e:
        print(f"[ERROR] Search failed: {e}")
    finally:
        cursor.close()
        connection.close()


def filter_records_by_category():
    category = input("Enter category to filter by (Academic/Sports/Technical/etc.): ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        query = "SELECT * FROM records WHERE category LIKE %s"
        cursor.execute(query, (f"%{category}%",))
        rows = cursor.fetchall()

        if not rows:
            print("No records found in that category.")
            return

        for row in rows:
            print(row)
    except Exception as e:
        print(f"[ERROR] Filter failed: {e}")
    finally:
        cursor.close()
        connection.close()


def view_full_portfolio():
    candidate_id = input("Enter candidate ID to view full portfolio: ")

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        query = """
            SELECT c.name, c.roll_number, c.branch, c.year,
                   r.title, r.category, r.date_achieved, r.points
            FROM candidates c
            LEFT JOIN records r ON c.candidate_id = r.candidate_id
            WHERE c.candidate_id = %s
        """
        cursor.execute(query, (candidate_id,))
        rows = cursor.fetchall()

        if not rows:
            print("No candidate found with that ID.")
            return

        name, roll, branch, year = rows[0][0], rows[0][1], rows[0][2], rows[0][3]
        print(f"\nPortfolio for {name} ({roll}) - {branch}, Year {year}")
        print("-" * 70)

        if rows[0][4] is None:
            print("No records found yet.")
        else:
            total_points = 0
            for row in rows:
                print(f"  {row[4]} | {row[5]} | {row[6]} | {row[7]} pts")
                total_points += row[7] or 0
            print("-" * 70)
            print(f"Total Points: {total_points}")
    except Exception as e:
        print(f"[ERROR] Could not fetch portfolio: {e}")
    finally:
        cursor.close()
        connection.close()