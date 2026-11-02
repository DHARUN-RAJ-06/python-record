
students = {}

def add_student():
    roll = input("Enter Roll No: ")

    if roll in students:
        print("Roll Number already exists!")
        return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")

    if name.strip() == "" or dept.strip() == "":
        print("Fields cannot be empty!")
        return

    students[roll] = {"Name": name, "Department": dept}
    print("Student added successfully.")

def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")

    for roll, data in students.items():
        print("Roll No:", roll,
              "| Name:", data["Name"],
              "| Department:", data["Department"])

    print("Total Students:", len(students))

def search_student():
    roll = input("Enter Roll No to search: ")

    if roll in students:
        print("\nStudent Found!")
        print("Roll No:", roll)
        print("Name:", students[roll]["Name"])
        print("Department:", students[roll]["Department"])
    else:
        print("Student not found.")

def delete_student():
    roll = input("Enter Roll No to delete: ")

    if roll in students:
        del students[roll]
        print("Student deleted successfully.")
    else:
        print("Student not found.")

def update_student():
    roll = input("Enter Roll No to update: ")

    if roll in students:
        name = input("Enter New Name: ")
        dept = input("Enter New Department: ")

        if name.strip() == "" or dept.strip() == "":
            print("Fields cannot be empty!")
            return

        students[roll]["Name"] = name
        students[roll]["Department"] = dept

        print("Student details updated successfully.")
    else:
        print("Student not found.")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_student()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Please try again.")
