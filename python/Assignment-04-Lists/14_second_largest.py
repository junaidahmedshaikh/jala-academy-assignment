"""

Problem Title: Find Second Largest Element in a List
"""


def find_second_largest(numbers: list) -> float:
    """
    Finds the second largest unique element in a list in a single pass.

    :param numbers: List of numbers (int or float)
    :return: The second largest number, or None if it doesn't exist
    """
    if len(numbers) < 2:
        return None

    first = float('-inf')
    second = float('-inf')

    for num in numbers:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num

    return second if second != float('-inf') else None


if __name__ == "__main__":
    sample_list = [12, 35, 1, 10, 34, 1]
    result = find_second_largest(sample_list)
    print(f"List: {sample_list}")
    print(f"Second largest element: {result}")

    # Test edge case with duplicate elements
    edge_list = [10, 10, 10]
    result_edge = find_second_largest(edge_list)
    print(f"List: {edge_list} -> Second largest element: {result_edge}")
