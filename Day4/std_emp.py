# Tasks 
# • Store and process student or employee records. 
# • Search for a record by ID or name. 
# • Sort records by name or marks. 
# • Handle invalid input using exception handling. 
# • Practice working with lists and dictionaries. 
# • Read and write data using files. 


FILE_NAME = "std_data.txt"

students = []


# 1. Add Student
def add_student():
    try:
        student_id = int(input("Enter student ID: "))

        for student in students:
            if student["id"] == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter student name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        marks = float(input("Enter student marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        student = {
            "id": student_id,
            "name": name,
            "marks": marks
        }

        students.append(student)

        save_students()

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter valid numbers.")


# 2. Display Students
def display_students():
    if not students:
        print("No student records found.")
        return

    print("\nStudent Records")

    for student in students:
        print(
            "ID:", student["id"],
            "Name:", student["name"],
            "Marks:", student["marks"]
        )


# 3. Search Student by ID
def search_by_id():
    try:
        student_id = int(input("Enter student ID: "))

        for student in students:
            if student["id"] == student_id:
                print("Student found:", student)
                return

        print("Student not found!")

    except ValueError:
        print("Invalid ID! Enter a number.")


# 4. Search Student by Name
def search_by_name():
    name = input("Enter student name: ").strip().lower()

    found = False

    for student in students:
        if student["name"].lower() == name:
            print("Student found:", student)
            found = True

    if not found:
        print("Student not found!")


# 5. Sort Students by Name
def sort_by_name():
    students.sort(key=lambda student: student["name"].lower())

    print("Students sorted by name!")
    display_students()


# 6. Sort Students by Marks
def sort_by_marks():
    students.sort(
        key=lambda student: student["marks"],
        reverse=True
    )

    print("Students sorted by marks!")
    display_students()


# 7. Update Student
def update_student():
    try:
        student_id = int(input("Enter student ID to update: "))

        for student in students:
            if student["id"] == student_id:

                name = input("Enter new name: ").strip()

                if not name:
                    print("Name cannot be empty!")
                    return

                marks = float(input("Enter new marks: "))

                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100!")
                    return

                student["name"] = name
                student["marks"] = marks

                save_students()

                print("Student updated successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid input!")


# 8. Delete Student
def delete_student():
    try:
        student_id = int(input("Enter student ID to delete: "))

        for student in students:
            if student["id"] == student_id:

                students.remove(student)

                save_students()

                print("Student deleted successfully!")
                return

        print("Student not found!")

    except ValueError:
        print("Invalid ID!")


# 9. Save Students to TXT File
def save_students():
    try:
        with open(FILE_NAME, "w") as file:

            for student in students:
                file.write(
                    f'{student["id"]},'
                    f'{student["name"]},'
                    f'{student["marks"]}\n'
                )

        print("Records saved to file!")

    except OSError:
        print("Error while saving file!")


# 10. Load Students from TXT File
def load_students():
    try:
        with open(FILE_NAME, "r") as file:

            for line in file:
                line = line.strip()

                if line:
                    student_id, name, marks = line.split(",")

                    student = {
                        "id": int(student_id),
                        "name": name,
                        "marks": float(marks)
                    }

                    students.append(student)

    except FileNotFoundError:
        print("File not found. Starting with empty records.")

    except (ValueError, OSError):
        print("Error while reading student records!")


# 11. Main Menu
load_students()

while True:

    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Display Students")
    print("3. Search by ID")
    print("4. Search by Name")
    print("5. Sort by Name")
    print("6. Sort by Marks")
    print("7. Update Student")
    print("8. Delete Student")
    print("9. Save Records")
    print("10. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            search_by_id()

        elif choice == 4:
            search_by_name()

        elif choice == 5:
            sort_by_name()

        elif choice == 6:
            sort_by_marks()

        elif choice == 7:
            update_student()

        elif choice == 8:
            delete_student()

        elif choice == 9:
            save_students()

        elif choice == 10:
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Enter between 1 and 10.")

    except ValueError:
        print("Please enter a valid menu number.")
