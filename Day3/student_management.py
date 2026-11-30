# Tasks
# •	Create Student and Employee classes.
# •	Add properties and methods. 
# •	Demonstrate constructors, inheritance, and encapsulation. 
# •	Build a simple Student Management Console Application using OOP concepts.

class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"name : {self.name}")
        print(f"Age : {self.age}")

class Student(Person):
    def __init__(self, name, age, rollno, department):
        super().__init__(name, age)

        self.__rollno = rollno
        self.__department = department

    #Encapsulation

    @property
    def rollno(self):
        return self.__rollno

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, new_department):
        self.__department = new_department

    def display_info(self):
        print(f"\n--------STUDENTS DETAILS---------")
        super().display_info()
        print(f"Student Roll_No : {self.__rollno}")
        print(f"Department : {self.__department}")

#Inheritance

class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)

        self.__employee_id = employee_id
        self.__salary = salary

    @property

    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
        else:
            print(f"Salary must be positive.")

    
    def display_details(self):

        print("\n----- Employee Details -----")

        super().display_info()

        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: {self.salary}")



#Student Management Console System


class StudentManagement:

    def __init__(self):
        self.students = []

    def add_student(self):

        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        rollno = int(input("Enter Roll Number: "))
        department = input("Enter department: ")

        student = Student(name, age, rollno, department)

        self.students.append(student)

        print("Student added successfully!")

    def view_students(self):

        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()

    def search_student(self):

        rollno = int(input("Enter Roll Number to search: "))

        for student in self.students:

            if student.rollno == rollno:
                student.display_info()
                return

        print("Student not found.")

    def update_student(self):

        rollno = int(input("Enter Roll Number: "))

        for student in self.students:

            if student.rollno == rollno:

                new_department = input("Enter new department: ")
                student.department = new_department

                print("Student updated successfully!")
                return

        print("Student not found.")

    def delete_student(self):

        rollno = int(input("Enter Roll Number: "))

        for student in self.students:

            if student.rollno == rollno:

                self.students.remove(student)

                print("Student deleted successfully!")
                return

        print("Student not found.")

    
def main():

    management = StudentManagement()

    while True:

        print("\n----------- STUDENT MANAGEMENT SYSTEM -----------")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            management.add_student()

        elif choice == "2":
            management.view_students()

        elif choice == "3":
            management.search_student()

        elif choice == "4":
            management.update_student()

        elif choice == "5":
            management.delete_student()

        elif choice == "6":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

