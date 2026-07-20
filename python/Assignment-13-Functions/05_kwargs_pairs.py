"""

Assignment-13-Functions: Question 5
Problem Title: Arbitrary Keyword Arguments (**kwargs)
"""


def print_details(**kwargs) -> None:
    """
    Prints key-value pairs of arbitrary keyword arguments.

    Parameters:
    **kwargs: Arbitrary keyword arguments.
    """
    for key, value in kwargs.items():
        print(f"{key}: {value}")


# Example usage
if __name__ == "__main__":
    print_details(brand="Apple", model="MacBook Pro", year=2023)
