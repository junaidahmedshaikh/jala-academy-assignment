"""

Assignment-14-Exceptions: Question 12
Problem Title: Try-Except-Else Block Demo
"""


def divide_with_else(a: float, b: float) -> None:
    """
    Performs division. Prints the result in the else block if successful,
    or handles ZeroDivisionError in the except block if it occurs.

    Parameters:
    a (float): The numerator.
    b (float): The denominator.
    """
    try:
        print("Attempting division...")
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed!")
    else:
        print(f"Division successful! Result: {result}")


# Example usage
if __name__ == "__main__":
    divide_with_else(10, 2)
    print()
    divide_with_else(10, 0)
