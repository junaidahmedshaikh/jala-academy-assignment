"""

Assignment-13-Functions: Question 2
Problem Title: Default Parameters
"""


def greet(name: str, message: str = "Hello") -> None:
    """
    Greets a user with a specific name and message.

    Parameters:
    name (str): The name of the user to greet.
    message (str): The greeting message. Defaults to "Hello".
    """
    print(f"{message}, {name}!")


# Example usage
if __name__ == "__main__":
    greet("John")
    greet("Alice", "Welcome")
