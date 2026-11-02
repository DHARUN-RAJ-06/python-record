
import csv
import os

# Student Record Management System

students = [
    {"RollNo": "101", "Name": "Anitha", "Department": "CSE", "Mark": 86},
    {"RollNo": "102", "Name": "Bala", "Department": "CSE", "Mark": 91},
    {"RollNo": "103", "Name": "Chitra", "Department": "ECE", "Mark": 78}
]

# Tuple example: Fixed course details
course = ("Python", 4)
print("Course Tuple:", course)


# Function to add a student
def add_student():
    roll = input("Enter Roll No: ")

    for student in students:
        if student["RollNo"] == roll:
            print("Roll Number already exists!")
            return

    name = input("Enter Name: ").strip()
    dept = input("Enter Department: ").strip()

    if not name or not dept:
        print("Name and Department cannot be empty!")
        return

    try:
        mark = float(input("Enter Mark: "))

        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100!")
            return

    except ValueError:
        print("Please enter a valid mark!")
        return

    students.append({
        "RollNo": roll,
        "Name": name,
        "Department": dept,
        "Mark": mark
    })

    print("Student added successfully!")


# Function to display students
def view_students():
    if not students:
        print("No student records found!")
        return

    print("\n--- Student Records ---")

    for student in students:
        print(student)

    print("Total Students:", len(students))


# Function to search student
def search_student():
    roll = input("Enter Roll No to search: ")

    for student in students:
        if student["RollNo"] == roll:
            print("Student Found:", student)
            return

    print("Student not found!")


# Function to save records in CSV
def save_csv():
    try:
        with open("students.csv", "w", newline="") as file:
            fields = ["RollNo", "Name", "Department", "Mark"]

            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(students)

        print("Records saved successfully!")

    except OSError:
        print("Error while saving the file!")


# Function to read CSV file
def read_csv():
    try:
        with open("students.csv", "r") as file:
            reader = csv.DictReader(file)

            print("\n--- Records from CSV ---")

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("CSV file not found! Save records first.")


# Department-wise student count
def department_count():
    count = {}

    for student in students:
        dept = student["Department"]
        count[dept] = count.get(dept, 0) + 1

    print("\n--- Department-wise Count ---")

    for dept, total in count.items():
        print(dept, ":", total)


# Write records to text file
def save_text():
    try:
        with open("students.txt", "w") as file:
            for student in students:
                file.write(str(student) + "\n")

        print("Text file saved successfully!")

    except OSError:
        print("Error while saving text file!")


# Menu-driven program
while True:
    print("\n--- Student Record Management ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Save CSV")
    print("5. Read CSV")
    print("6. Department-wise Count")
    print("7. Save Text File")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        save_csv()

    elif choice == "5":
        read_csv()

    elif choice == "6":
        department_count()

    elif choice == "7":
        save_text()

    elif choice == "8":
        print("Exiting Student Record System...")
        break

    else:
        print("Invalid choice! Please try again.")
