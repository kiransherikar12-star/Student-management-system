import csv
import os

FILE_NAME = "students.csv"


# Create CSV file if it doesn't exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Course", "Marks"])


# Add Student (CREATE)
def add_student():
    try:
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        students = view_students_data()

        for student in students:
            if student["ID"] == student_id:
                print("Student ID already exists!")
                return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([student_id, name, course, marks])

        print("Student added successfully!")

    except ValueError:
        print("Invalid marks! Enter a number.")


# Read Student Records (READ)
def view_students_data():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


def view_students():
    students = view_students_data()

    if not students:
        print("No student records found.")
        return

    print("\n--- STUDENT RECORDS ---")

    for student in students:
        print(student)


# Update Student (UPDATE)
def update_student():
    students = view_students_data()
    student_id = input("Enter Student ID to update: ")

    found = False

    for student in students:
        if student["ID"] == student_id:
            print("Enter new details:")

            student["Name"] = input("New Name: ")
            student["Course"] = input("New Course: ")

            try:
                marks = float(input("New Marks: "))

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return

                student["Marks"] = str(marks)
                found = True

            except ValueError:
                print("Invalid marks!")
                return

            break

    if found:
        save_students(students)
        print("Student updated successfully!")
    else:
        print("Student not found!")


# Delete Student (DELETE)
def delete_student():
    students = view_students_data()
    student_id = input("Enter Student ID to delete: ")

    new_students = [
        student for student in students
        if student["ID"] != student_id
    ]

    if len(new_students) == len(students):
        print("Student not found!")
    else:
        save_students(new_students)
        print("Student deleted successfully!")


# Save records into CSV file
def save_students(students):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["ID", "Name", "Course", "Marks"]

        writer = csv.DictWriter(
            file, fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(students)


# Main Menu
def main():
    create_file()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            update_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()