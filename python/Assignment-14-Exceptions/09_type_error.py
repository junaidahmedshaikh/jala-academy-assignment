"""

Assignment-14-Exceptions: Question 9
Problem Title: Handle TypeError
"""


def combine_values(val1, val2) -> None:
    """
    Attempts to concatenate or add two values, handling TypeError if they are incompatible.

    Parameters:
    val1: The first value.
    val2: The second value.
    """
    try:
        # If val1 is a string, and val2 is an int, this will raise a TypeError
        result = val1 + val2
        print(f"Result: {result}")
    except TypeError as e:
        print(f"Error: Cannot combine elements of incompatible types. Details: {e}")


# Example usage
if __name__ == "__main__":
    combine_values("Version ", 3)
