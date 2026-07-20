"""

Problem Title: Verify if List Contains Specific Elements (12 and 23)
"""


def contains_12_and_23(elements: list) -> bool:
    """
    Checks if both 12 and 23 are present in the list.

    :param elements: The list to check
    :return: True if both 12 and 23 are elements in the list, False otherwise
    """
    return (12 in elements) and (23 in elements)


if __name__ == "__main__":
    # Test case 1: Contains both
    list_1 = [10, 12, 15, 23, 40]
    print(f"List 1: {list_1}")
    print(f"Contains both 12 and 23? {contains_12_and_23(list_1)}")

    # Test case 2: Contains only one
    list_2 = [10, 12, 15, 30, 40]
    print(f"List 2: {list_2}")
    print(f"Contains both 12 and 23? {contains_12_and_23(list_2)}")
