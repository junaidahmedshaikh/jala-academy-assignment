"""

Assignment-14-Exceptions: Question 11
Problem Title: Handle IndexError
"""

from typing import List


def access_index(lst: List[int], index: int) -> None:
    """
    Attempts to access an element of a list at the specified index, handling IndexError.

    Parameters:
    lst (List[int]): The list to access.
    index (int): The index to retrieve.
    """
    try:
        value = lst[index]
        print(f"Value at index {index}: {value}")
    except IndexError as e:
        print(f"Error: Index {index} is out of range for the list of size {len(lst)}. Details: {e}")


# Example usage
if __name__ == "__main__":
    access_index([10, 20, 30], 5)
