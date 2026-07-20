"""

Problem Title: Simple Encapsulation with Getters and Setters
"""


class Student:
    def __init__(self, name: str, age: int):
        self._name = name
        self._age = age

    def get_name(self) -> str:
        return self._name

    def set_name(self, name: str) -> None:
        self._name = name

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        self._age = age


if __name__ == "__main__":
    # Create an instance of Student
    student = Student("Alice", 20)
    
    print("Initial Student Info:")
    print(f"Name: {student.get_name()}")
    print(f"Age: {student.get_age()}")
    
    # Modify attributes using setters
    student.set_name("Alice Cooper")
    student.set_age(21)
    
    print("\nModified Student Info:")
    print(f"Name: {student.get_name()}")
    print(f"Age: {student.get_age()}")
