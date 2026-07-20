"""

Assignment-13-Functions: Question 6
Problem Title: Flexible Input Handling
"""

from typing import Union


def process_input(data: Union[int, float, str]) -> Union[int, float, str]:
    """
    Squares numeric values or converts string values to uppercase.

    Parameters:
    data (int, float, or str): The value to process.

    Returns:
    int, float, or str: The squared number or the uppercased string.

    Raises:
    TypeError: If the input is not a number or a string.
    """
    if isinstance(data, (int, float)):
        return data ** 2
    elif isinstance(data, str):
        return data.upper()
    else:
        raise TypeError("Input must be an int, float, or str")


# Example usage
if __name__ == "__main__":
    result_num = process_input(4)
    result_str = process_input("hello")

    print(f"Processed 4: {result_num}")
    print(f"Processed 'hello': {result_str}")
