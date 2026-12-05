# Full Name: Cyven John J. Pastrana
# Section: IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date: November 24, 2026

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}. I am {self.age} years old.")


# Student inherits from Person.
class Student(Person):
    def __init__(self, name, age, section):
        super().__init__(name, age)
        self.section = section

    # Override the parent's introduce() method.
    def introduce(self):
        print(
            f"I am {self.name}, a student aged {self.age}. "
            f"My section is {self.section}."
        )


# Teacher inherits from Person.
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the parent's introduce() method.
    def introduce(self):
        print(
            f"I am {self.name}, a teacher aged {self.age}. "
            f"I teach {self.subject}."
        )


def get_text(message):
    while True:
        text = input(message).strip()

        if text != "":
            return text

        print("This field cannot be blank.")


def get_age():
    while True:
        try:
            age = int(input("Enter age: "))

            if age > 0:
                return age

            print("Age must be greater than 0.")

        except ValueError:
            print("Please enter a whole number.")


def main():
    print("INHERITANCE AND POLYMORPHISM")

    print("\nSTUDENT INFORMATION")
    name = get_text("Enter student name: ")
    age = get_age()
    section = get_text("Enter section: ")

    student = Student(name, age, section)

    print("\nTEACHER INFORMATION")
    name = get_text("Enter teacher name: ")
    age = get_age()
    subject = get_text("Enter subject: ")

    teacher = Teacher(name, age, subject)

    # Different types of objects in one list.
    people = [student, teacher]

    print("\nINTRODUCTIONS")

    # Same method call, different behavior for each object.
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Student and Teacher inherit the common attributes from Person.
# Both child classes use super().__init__() to set their name and age.
# Each child overrides introduce() to display its own information.
# The people list contains both a Student object and a Teacher object.
# Calling introduce() in one loop shows polymorphism through different outputs.
