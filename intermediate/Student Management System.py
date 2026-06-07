students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = float(input("Enter marks: "))

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students available.")
        return

    print("\n===== Student Records =====")

    for i, student in enumerate(students, start=1):
        print(f"""
Student {i}
Name  : {student['name']}
Roll  : {student['roll']}
Marks : {student['marks']}
Grade : {student['grade']}
""")

def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name :", student["name"])
            print("Marks:", student["marks"])
            print("Grade:", student["grade"])
            return

    print("Student not found!")

def delete_student():
    roll = input("Enter roll number to delete: ")

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")

def main():
    while True:
        print("""
===== Student Management System =====
1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")

main()