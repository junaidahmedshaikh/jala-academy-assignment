"""

Problem Title: Difference Between Maximum and Minimum Elements in a List
"""


def calculate_max_min_difference(numbers: list) -> float:
    """
    Calculates the difference between the maximum and minimum values in a list.

    :param numbers: List of numbers
    :return: The difference (max_val - min_val), or 0 if list is empty
    """
    if not numbers:
        return 0

    max_val = numbers[0]
    min_val = numbers[0]

    for num in numbers[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val - min_val


if __name__ == "__main__":
    sample_list = [10, 20, 2, 98, 50]
    difference = calculate_max_min_difference(sample_list)
    print(f"List: {sample_list}")
    print(f"Difference between Max and Min: {difference}")
