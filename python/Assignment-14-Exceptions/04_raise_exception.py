"""

Assignment-14-Exceptions: Question 4
Problem Title: Raise Exception
"""


def check_voting_eligibility(age: int) -> None:
    """
    Checks if a person is eligible to vote.

    Parameters:
    age (int): The age of the person.

    Raises:
    ValueError: If age is less than 18 or negative.
    """
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age < 18:
        raise ValueError("Age must be 18 or older to vote.")
    print("Eligibility check passed! You are allowed to vote.")


# Example usage
if __name__ == "__main__":
    check_voting_eligibility(15)
