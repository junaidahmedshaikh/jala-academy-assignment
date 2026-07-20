"""

Assignment-13-Functions: Question 4
Problem Title: Arbitrary Positional Arguments (*args)
"""


def sum_all(*args: float) -> float:
    """
    Calculates the sum of all positional arguments passed.

    Parameters:
    *args (float): A variable number of numerical elements.

    Returns:
    float: The sum of all elements.
    """
    total = 0.0
    for num in args:
        total += num
    return total


# Example usage
if __name__ == "__main__":
    result1 = sum_all(1, 2, 3)
    result2 = sum_all(10, 20, 30, 40, 50)

    print(f"Sum of 1, 2, 3: {result1}")
    print(f"Sum of 10, 20, 30, 40, 50: {result2}")
