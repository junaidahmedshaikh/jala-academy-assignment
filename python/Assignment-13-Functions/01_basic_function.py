"""

Assignment-13-Functions: Question 1
Problem Title: Basic Function (Sum of Two Numbers)
"""


def add_numbers(num1: float, num2: float) -> float:
    """
    Adds two numbers and returns their sum.

    Parameters:
    num1 (float): The first number.
    num2 (float): The second number.

    Returns:
    float: The sum of num1 and num2.
    """
    return num1 + num2


# Example usage
if __name__ == "__main__":
    result = add_numbers(5, 7)
    print(f"The sum of 5 and 7 is: {result}")
