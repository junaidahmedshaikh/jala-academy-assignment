"""

Assignment-14-Exceptions: Question 10
Problem Title: Handle AttributeError
"""


def call_invalid_method(obj) -> None:
    """
    Attempts to call the .upper() method on a given object and handles AttributeError.

    Parameters:
    obj: Any python object.
    """
    try:
        # Integers do not have an 'upper' method, calling this will raise AttributeError
        result = obj.upper()
        print(f"Uppercased result: {result}")
    except AttributeError as e:
        print(f"Error: The object lacks the requested attribute/method. Details: {e}")


# Example usage
if __name__ == "__main__":
    call_invalid_method(42)
