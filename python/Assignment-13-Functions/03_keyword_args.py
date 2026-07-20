"""

Assignment-13-Functions: Question 3
Problem Title: Keyword Arguments
"""


def print_student_details(name: str, age: int, grade: str) -> None:
    """
    Prints the details of a student.

    Parameters:
    name (str): The name of the student.
    age (int): The age of the student.
    grade (str): The letter grade of the student.
    """
    print(f"Student: {name}, Age: {age}, Grade: {grade}")


# Example usage
if __name__ == "__main__":
    # Calling using standard order of keyword args
    print_student_details(name="Bob", age=22, grade="A")

    # Calling with different order of keyword args
    print_student_details(grade="B", name="Charlie", age=20)
