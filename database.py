
import sqlite3

def create_database():
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL,
            joining_date TEXT,
            location TEXT
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM employees")

    if cursor.fetchone()[0] == 0:
        employees = [
            (1, "Rahul", "IT", 65000, "2024-01-15", "Nagpur"),
            (2, "Priya", "HR", 45000, "2023-06-10", "Pune"),
            (3, "Amit", "Finance", 75000, "2022-03-20", "Mumbai"),
            (4, "Sneha", "IT", 80000, "2021-11-05", "Nagpur"),
            (5, "Rohan", "Marketing", 40000, "2024-08-12", "Pune"),
            (6, "Neha", "Finance", 55000, "2023-09-18", "Mumbai"),
            (7, "Karan", "IT", 90000, "2020-02-25", "Bangalore"),
            (8, "Pooja", "HR", 50000, "2022-07-14", "Nagpur")
        ]

        cursor.executemany(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?)",
            employees
        )

    conn.commit()
    conn.close()


def execute_query(sql, parameters=()):
    conn = sqlite3.connect("file:company.db?mode=ro", uri=True)

    try:
        cursor = conn.cursor()
        cursor.execute(sql, parameters)

        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()

        return columns, rows

    finally:
        conn.close()


if __name__ == "__main__":
    create_database()
    print("Database ready!")
