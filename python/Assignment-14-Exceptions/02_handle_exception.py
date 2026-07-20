"""

Assignment-14-Exceptions: Question 2
Problem Title: Handle ZeroDivisionError
"""

from typing import Optional


def divide_safely(numerator: float, denominator: float) -> Optional[float]:
    """
    Divides the numerator by the denominator safely using try-except.

    Parameters:
    numerator (float): The numerator.
    denominator (float): The denominator.

    Returns:
    Optional[float]: The quotient of the division, or None if division by zero occurs.
    """
    try:
        return numerator / denominator
    except ZeroDivisionError as e:
        print(f"Error: Division by zero is not allowed! Details: {e}")
        return None


# Example usage
if __name__ == "__main__":
    result = divide_safely(10, 0)
    print(f"Result: {result}")
