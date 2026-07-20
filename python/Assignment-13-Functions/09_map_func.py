"""

Assignment-13-Functions: Question 9
Problem Title: Map Function
"""

from typing import List


def square_list_elements(numbers: List[int]) -> List[int]:
    """
    Squares all numbers in a list using the map function.

    Parameters:
    numbers (List[int]): The list of integers to square.

    Returns:
    List[int]: A new list containing the squared values.
    """
    # Use map with a lambda function to square each element
    squared_map = map(lambda x: x ** 2, numbers)
    return list(squared_map)


# Example usage
if __name__ == "__main__":
    original_list = [1, 2, 3, 4, 5]
    squared_list = square_list_elements(original_list)
    print(f"Original list: {original_list}")
    print(f"Squared list: {squared_list}")
