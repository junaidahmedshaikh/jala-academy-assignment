"""

Problem Title: Remove Duplicates from a List
"""


def remove_duplicates(elements: list) -> list:
    """
    Removes duplicate elements from a list while preserving the original order.

    :param elements: The input list with potential duplicates
    :return: A new list with duplicates removed in original order
    """
    seen = set()
    unique_list = []

    for item in elements:
        if item not in seen:
            seen.add(item)
            unique_list.append(item)

    return unique_list


if __name__ == "__main__":
    sample_list = [1, 3, 2, 3, 4, 1, 5, 2]
    result = remove_duplicates(sample_list)
    print(f"Original List: {sample_list}")
    print(f"List after removing duplicates: {result}")
