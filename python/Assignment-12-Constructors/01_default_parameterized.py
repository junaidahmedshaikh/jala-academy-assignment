"""

Problem Title: Simulate Default, One-Argument, and Two-Argument Constructors
"""


class Student:
    """Class representing a Student that simulates multiple constructors."""

    def __init__(self, name=None, age=None):
        """
        Initializer simulating multiple constructors.
        - If no arguments are provided, it acts as a default constructor.
        - If name is provided, it acts as a 1-argument constructor.
        - If both name and age are provided, it acts as a 2-argument constructor.
        """
        print("Creating Student object...")
        if name is None and age is None:
            self.name = "Unknown"
            self.age = 0
        elif age is None:
            self.name = name
            self.age = 0
        else:
            self.name = name
            self.age = age

    def display(self):
        """Displays student details."""
        print(f"Name: {self.name}, Age: {self.age}\n")


def main():
    # 1. Default constructor simulation
    print("Default constructor simulation:")
    s1 = Student()
    s1.display()

    # 2. One-argument constructor simulation
    print("One-argument constructor simulation:")
    s2 = Student("Alice")
    s2.display()

    # 3. Two-argument constructor simulation
    print("Two-argument constructor simulation:")
    s3 = Student("Bob", 22)
    s3.display()


if __name__ == "__main__":
    main()
"""
Note: In Python, you can also use classmethods (alternative constructors)
or variable-length arguments (*args, **kwargs) to simulate multiple constructors.
"""
