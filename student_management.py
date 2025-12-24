import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

conn.commit()
print("Database connected and table created")
def add_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (sid, name, age, course)
    )
    conn.commit()
    print("Student added successfully")
def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if len(records) == 0:
        print("No students found")
    else:
        print("\nID | Name | Age | Course")
        print("-" * 30)
        for row in records:
            print(row[0], "|", row[1], "|", row[2], "|", row[3])
def search_student():
    sid = input("Enter Student ID to search: ")
    cursor.execute("SELECT * FROM students WHERE id = ?", (sid,))
    record = cursor.fetchone()

    if record:
        print("\nID | Name | Age | Course")
        print(record[0], "|", record[1], "|", record[2], "|", record[3])
    else:
        print("Student not found")
def update_student():
    sid = input("Enter Student ID to update: ")
    cursor.execute("SELECT * FROM students WHERE id = ?", (sid,))
    record = cursor.fetchone()

    if record:
        name = input("Enter new name: ")
        age = input("Enter new age: ")
        course = input("Enter new course: ")

        cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?
        WHERE id = ?
        """, (name, age, course, sid))

        conn.commit()
        print("Student updated successfully")
    else:
        print("Student not found")
def delete_student():
    sid = input("Enter Student ID to delete: ")
    cursor.execute("SELECT * FROM students WHERE id = ?", (sid,))
    record = cursor.fetchone()

    if record:
        cursor.execute("DELETE FROM students WHERE id = ?", (sid,))
        conn.commit()
        print("Student deleted successfully")
    else:
        print("Student not found")
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")
