"""

Problem Title: Find Duplicate Values in a List
"""


def find_duplicates(elements: list) -> list:
    """
    Finds duplicate values in a list.

    :param elements: The list to search for duplicates
    :return: A list of duplicate values found in the input list
    """
    seen = set()
    duplicates = set()

    for item in elements:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return sorted(list(duplicates))


if __name__ == "__main__":
    sample_list = [1, 2, 3, 2, 4, 5, 3, 6, 1]
    duplicates_list = find_duplicates(sample_list)
    print(f"List: {sample_list}")
    print(f"Duplicate values: {duplicates_list}")
