"""

Problem Title: Common Elements Between Two Lists
"""


def find_common_elements(list1: list, list2: list) -> list:
    """
    Finds common elements between two lists.

    :param list1: First list
    :param list2: Second list
    :return: A list of common elements (unique and sorted)
    """
    # Using set intersection to get common elements efficiently
    set1 = set(list1)
    set2 = set(list2)
    common = set1.intersection(set2)
    return sorted(list(common))


if __name__ == "__main__":
    list_a = [1, 2, 3, 4, 5]
    list_b = [4, 5, 6, 7, 8]

    result = find_common_elements(list_a, list_b)
    print(f"List 1: {list_a}")
    print(f"List 2: {list_b}")
    print(f"Common elements: {result}")
