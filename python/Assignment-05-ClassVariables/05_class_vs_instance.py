"""

Title: Class vs Instance Variables
"""


class Student:
    # Class variable (shared by all students)
    shared_domain = "jalaacademy.com"

    def __init__(self, name):
        # Instance variable (unique to each student)
        self.name = name

    def get_email(self):
        return f"{self.name.lower()}@{self.shared_domain}"


def main():
    # Instantiate two Student objects
    student_1 = Student("Alice")
    student_2 = Student("Bob")

    print(f"Class Variable (shared_domain): {Student.shared_domain}")
    print(f"Instance 1 (student_1) -> Name: {student_1.name}, Email: {student_1.get_email()}")
    print(f"Instance 2 (student_2) -> Name: {student_2.name}, Email: {student_2.get_email()}")
    print()

    # Modify the class variable
    Student.shared_domain = "jala.edu"

    print("Modifying Class Variable:")
    print(f"Class Variable (shared_domain) updated to: {Student.shared_domain}")
    print(f"Instance 1 (student_1) -> Name: {student_1.name}, Email: {student_1.get_email()}")
    print(f"Instance 2 (student_2) -> Name: {student_2.name}, Email: {student_2.get_email()}")


if __name__ == "__main__":
    main()
