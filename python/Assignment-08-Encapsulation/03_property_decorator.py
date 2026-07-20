"""

Problem Title: Properties using Property Decorators
"""


class Student:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value or not isinstance(value, str):
            raise ValueError("Name must be a non-empty string.")
        self._name = value

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Age must be a positive integer.")
        self._age = value


if __name__ == "__main__":
    student = Student("Charlie", 19)
    print(f"Initial Student: {student.name}, Age: {student.age}")

    print("Setting valid name and age...")
    student.name = "Charles"
    student.age = 20
    print(f"Updated Student: {student.name}, Age: {student.age}")

    print("Setting invalid age...")
    try:
        student.age = 0
    except ValueError as e:
        print(f"Caught expected error: {type(e).__name__}: {e}")
