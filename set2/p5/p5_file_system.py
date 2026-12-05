# Full Name: Cyven John J. Pastrana
# Section: IV-BSIT A
# Activity: P5 - Student Information File System
# Date: November 24, 2026

from pathlib import Path

STUDENT_FILE = Path(__file__).with_name("students.txt")
students = []


def load_students():
    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as file:
            for line in file:
                record = line.strip().split("|")

                if len(record) == 4:
                    students.append(record)

    except FileNotFoundError:
        print("No saved file yet. Starting with an empty list.")


def save_students():
    # Rewrite the file with the current records.
    with open(STUDENT_FILE, "w", encoding="utf-8") as file:
        for student in students:
            file.write("|".join(student) + "\n")


def get_text(message):
    while True:
        text = input(message).strip()

        if text == "":
            print("This field cannot be blank.")
        elif "|" in text:
            print("Please do not use the | symbol.")
        else:
            return text


def get_average():
    while True:
        try:
            average = float(input("Enter general average: "))

            if 0 <= average <= 100:
                return str(average)

            print("Average must be from 0 to 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def add_student():
    student_id = get_text("Enter student ID: ")

    for student in students:
        if student[0].lower() == student_id.lower():
            print("Student ID already exists.")
            return

    name = get_text("Enter full name: ")
    section = get_text("Enter course/section: ")
    average = get_average()

    record = [student_id, name, section, average]

    # Append the new record without deleting existing records.
    with open(STUDENT_FILE, "a", encoding="utf-8") as file:
        file.write("|".join(record) + "\n")

    students.append(record)
    print("Student added and saved!")


def show_student(student):
    print("Student ID:", student[0])
    print("Full name:", student[1])
    print("Course/Section:", student[2])
    print("General average:", student[3])
    print()


def display_students():
    if len(students) == 0:
        print("No student records yet.")
        return

    print("\nALL STUDENT RECORDS")

    for student in students:
        show_student(student)

    print("Total students:", len(students))


def search_student():
    student_id = get_text("Enter student ID to search: ")

    for student in students:
        if student[0].lower() == student_id.lower():
            print("\nSTUDENT FOUND")
            show_student(student)
            return

    print("Student not found.")


def update_student():
    student_id = get_text("Enter student ID to update: ")

    for student in students:
        if student[0].lower() == student_id.lower():
            print("\nCURRENT INFORMATION")
            show_student(student)

            name = get_text("Enter updated full name: ")
            section = get_text("Enter updated course/section: ")
            average = get_average()

            old_record = student.copy()

            # Keep the ID and change the other information.
            student[1] = name
            student[2] = section
            student[3] = average

            try:
                save_students()
            except OSError:
                # Restore the record in memory if saving fails.
                student[:] = old_record
                raise

            print("Student information updated and saved!")
            return

    print("Student not found.")


def main():
    print("STUDENT INFORMATION FILE SYSTEM")

    try:
        load_students()
    except (OSError, UnicodeError):
        print("Cannot read students.txt. Check the file before continuing.")
        return

    while True:
        print("\nMENU")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                add_student()

            elif choice == "2":
                display_students()

            elif choice == "3":
                search_student()

            elif choice == "4":
                update_student()

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Enter 1 to 5.")

        except OSError:
            print("File operation failed. Check file permissions and storage.")


if __name__ == "__main__":
    main()
