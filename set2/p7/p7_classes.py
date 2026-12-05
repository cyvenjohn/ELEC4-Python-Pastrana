# Full Name: Cyven John J. Pastrana
# Section: IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date: November 24, 2026

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = None
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    # Reject invalid grades without changing the current grade.
    def set_grade(self, grade):
        try:
            grade = float(grade)

            if 0 <= grade <= 100:
                self.__grade = grade
                return True

            print("Grade must be from 0 to 100.")

        except (ValueError, TypeError):
            print("Please enter a valid number.")

        return False

    def update_info(self, name):
        self.name = name

    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Grade:", self.get_grade())
        print()


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display_info(self):
        print("Subject:", self.code, "-", self.title)


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id.lower() == student_id.lower():
                return student

        return None

    def display_students(self):
        print("\nSection:", self.name)
        self.subject.display_info()
        print("\nSTUDENT RECORDS")

        for student in self.students:
            student.display_info()

        print("Total students:", len(self.students))


def get_text(message):
    while True:
        text = input(message).strip()

        if text != "":
            return text

        print("This field cannot be blank.")


def main():
    print("STUDENT MANAGEMENT SYSTEM")

    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV - BSIT A", subject)

    # Create three student objects.
    student1 = Student("2026-001", "Cyven John Pastrana", 95)
    student2 = Student("2026-002", "Henesty De Guzman", 93)
    student3 = Student("2026-003", "Jecelle Pastrana", 90)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("Subject code:", subject.code)
    print("Subject title:", subject.title)
    print("Section:", section.name)
    
    while True:
        print("\nMENU")
        print("1. Add student")
        print("2. Update student")
        print("3. Display all students")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = get_text("Enter student ID: ")

            if section.find_student(student_id) is not None:
                print("Student ID already exists.")
                continue

            name = get_text("Enter full name: ")
            grade = input("Enter grade: ")

            student = Student(student_id, name, grade)

            # Ask again if the starting grade was invalid.
            while student.get_grade() is None:
                grade = input("Enter grade again: ")
                student.set_grade(grade)

            section.add_student(student)
            print("Student added successfully!")

        elif choice == "2":
            student_id = get_text("Enter student ID to update: ")
            student = section.find_student(student_id)

            if student is None:
                print("Student not found.")
                continue

            print("\nBEFORE UPDATE")
            student.display_info()

            name = get_text("Enter updated full name: ")

            while True:
                grade = input("Enter updated grade: ")

                if student.set_grade(grade):
                    break

            student.update_info(name)

            print("\nAFTER UPDATE")
            student.display_info()
            print("Student updated successfully!")

        elif choice == "3":
            section.display_students()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1 to 4.")


if __name__ == "__main__":
    main()
