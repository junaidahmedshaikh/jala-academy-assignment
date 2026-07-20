"""

Assignment-14-Exceptions: Question 1
Problem Title: ZeroDivisionError Without Handling
"""


def divide_by_zero(num: float) -> float:
    """
    Attempts to divide a number by zero.
    This function has no exception handling.

    Parameters:
    num (float): The numerator.

    Returns:
    float: Result of division.
    """
    return num / 0


# Example usage
if __name__ == "__main__":
    divide_by_zero(10)
