"""

Title: Student Counter using Class Variable
"""


class Student:
    # Class variable acting as a counter
    student_count = 0

    def __init__(self, name):
        self.name = name
        # Increment class variable whenever a new instance is created
        Student.student_count += 1


def main():
    print(f"Total students created: {Student.student_count}")

    print("Creating student: Alice")
    _ = Student("Alice")
    print(f"Total students created: {Student.student_count}")

    print("Creating student: Bob")
    _ = Student("Bob")
    print(f"Total students created: {Student.student_count}")

    print("Creating student: Charlie")
    _ = Student("Charlie")
    print(f"Total students created: {Student.student_count}")


if __name__ == "__main__":
    main()
