"""

Assignment-14-Exceptions: Question 5
Problem Title: Raise and Handle Exception Demo
"""


def validate_username(username: str) -> None:
    """
    Validates a username's length. Raises ValueError if validation fails.

    Parameters:
    username (str): Username to validate.
    """
    if len(username) < 4:
        raise ValueError("Username must be at least 4 characters long.")
    print(f"Username '{username}' is valid!")


# Example usage
if __name__ == "__main__":
    try:
        # This will raise a ValueError
        validate_username("ab")
    except ValueError as e:
        print(f"Invalid input: {e}")

    try:
        # This will succeed
        validate_username("alice_smith")
    except ValueError as e:
        print(f"Invalid input: {e}")
