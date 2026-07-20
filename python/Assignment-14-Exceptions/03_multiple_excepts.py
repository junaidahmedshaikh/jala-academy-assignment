"""

Assignment-14-Exceptions: Question 3
Problem Title: Handle Multiple Exceptions
"""


def process_inputs(num1_str: str, num2_str: str) -> None:
    """
    Converts two string inputs to floats and divides them, handling conversion
    errors (ValueError) and division by zero errors (ZeroDivisionError).

    Parameters:
    num1_str (str): Numerator as a string.
    num2_str (str): Denominator as a string.
    """
    try:
        val1 = float(num1_str)
        val2 = float(num2_str)
        result = val1 / val2
        print(f"Result of division: {result}")
    except ValueError as val_err:
        print(f"Error: Invalid literal for conversion to float. Details: {val_err}")
    except ZeroDivisionError as zero_err:
        print(f"Error: Division by zero is not allowed. Details: {zero_err}")


# Example usage
if __name__ == "__main__":
    print("Test Case 1: Division by zero")
    process_inputs("10", "0")

    print("\nTest Case 2: Value Error (non-numeric string)")
    process_inputs("ten", "5")

    print("\nTest Case 3: Success")
    process_inputs("10", "2")
