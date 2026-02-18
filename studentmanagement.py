import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Akhila@123",
    database="student_db"
)

cursor = conn.cursor()

# Add student
def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = int(input("Enter Marks: "))

    query = "INSERT INTO students (name, age, course, marks) VALUES (%s, %s, %s, %s)"
    values = (name, age, course, marks)

    cursor.execute(query, values)
    conn.commit()

    print("Student Added Successfully")


# Show students
def show_students():
    cursor.execute("SELECT * FROM students")

    for row in cursor.fetchall():
        print(row)


# Update student
def update_student():
    id = int(input("Enter ID: "))
    marks = int(input("Enter New Marks: "))

    cursor.execute("UPDATE students SET marks=%s WHERE id=%s", (marks, id))
    conn.commit()

    print("Student Updated Successfully")


# Delete student
def delete_student():
    id = int(input("Enter ID: "))

    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()

    print("Student Deleted Successfully")


# Menu
while True:
    print("\n---- Student Management System ----")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        break

    else:
        print("Invalid Choice")
