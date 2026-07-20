"""

Assignment-14-Exceptions: Question 14
Problem Title: Input Validation Loop
"""


def get_valid_integer() -> int:
    """
    Prompts the user repeatedly for a valid integer and handles input validation.

    Returns:
    int: The valid integer inputted by the user.
    """
    while True:
        user_input = input("Enter an integer: ")
        try:
            val = int(user_input)
            return val
        except ValueError:
            print(f"Error: '{user_input}' is not a valid integer. Please try again.")


# Example usage
if __name__ == "__main__":
    # We simulate input behavior by checking if standard input is available,
    # or using a custom mock version in non-interactive tests.
    print("Starting validation loop (press Ctrl+C to abort)...")
    try:
        valid_val = get_valid_integer()
        print(f"Thank you! You entered a valid integer: {valid_val}")
    except KeyboardInterrupt:
        print("\nInput operation cancelled by user.")
