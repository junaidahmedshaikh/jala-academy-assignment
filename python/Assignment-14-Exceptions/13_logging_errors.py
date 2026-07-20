"""

Assignment-14-Exceptions: Question 13
Problem Title: Logging Errors
"""

import logging

# Set up logging configuration to output to console
logging.basicConfig(
    level=logging.ERROR,
    format="%(levelname)s - %(message)s"
)


def calculate_reciprocal(num: float) -> None:
    """
    Calculates the reciprocal of a number. Logs ZeroDivisionError or TypeError if they occur.

    Parameters:
    num (float): The number to calculate the reciprocal for.
    """
    try:
        result = 1 / num
        print(f"Reciprocal of {num} is {result}")
    except ZeroDivisionError as e:
        logging.error("ZeroDivisionError occurred: %s", e)
    except TypeError as e:
        logging.error("TypeError occurred: %s", e)


# Example usage
if __name__ == "__main__":
    print("Testing with division by zero:")
    calculate_reciprocal(0)

    print("\nTesting with incorrect type:")
    calculate_reciprocal("five")  # type: ignore
