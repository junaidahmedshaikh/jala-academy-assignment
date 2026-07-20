"""

Problem Title: Data Validation in Setters
"""


class Student:
    def __init__(self, name: str, age: int):
        self._name = name
        # Use setter for initialization to trigger validation
        self.set_age(age)

    def get_name(self) -> str:
        return self._name

    def set_name(self, name: str) -> None:
        self._name = name

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Age must be a positive integer.")
        self._age = age


if __name__ == "__main__":
    student = Student("Bob", 20)
    print(f"Initial Age: {student.get_age()}")

    print("Setting valid age: 22")
    student.set_age(22)
    print(f"New Age: {student.get_age()}")

    print("Setting invalid age: -5")
    try:
        student.set_age(-5)
    except ValueError as e:
        print(f"Caught error: {type(e).__name__}: {e}")

    print(f"Age is still: {student.get_age()}")
