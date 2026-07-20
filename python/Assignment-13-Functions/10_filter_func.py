"""

Assignment-13-Functions: Question 10
Problem Title: Filter Function
"""

from typing import List


def filter_even_numbers(numbers: List[int]) -> List[int]:
    """
    Filters out all odd numbers from a list using the filter function.

    Parameters:
    numbers (List[int]): The list of integers to filter.

    Returns:
    List[int]: A new list containing only even numbers.
    """
    # Use filter with a lambda function checking for even numbers
    even_filter = filter(lambda x: x % 2 == 0, numbers)
    return list(even_filter)


# Example usage
if __name__ == "__main__":
    original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even_list = filter_even_numbers(original_list)
    print(f"Original list: {original_list}")
    print(f"Filtered even list: {even_list}")
