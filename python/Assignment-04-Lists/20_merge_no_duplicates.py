"""

Problem Title: Merge Two Lists Without Duplicates
"""


def merge_without_duplicates(list1: list, list2: list) -> list:
    """
    Merges two lists and removes duplicates while keeping the order.

    :param list1: First list
    :param list2: Second list
    :return: A merged list with unique elements in original order of appearance
    """
    seen = set()
    merged_list = []

    # Process first list
    for item in list1:
        if item not in seen:
            seen.add(item)
            merged_list.append(item)

    # Process second list
    for item in list2:
        if item not in seen:
            seen.add(item)
            merged_list.append(item)

    return merged_list


if __name__ == "__main__":
    list_a = [1, 2, 3]
    list_b = [2, 3, 4, 5]

    result = merge_without_duplicates(list_a, list_b)
    print(f"List 1: {list_a}")
    print(f"List 2: {list_b}")
    print(f"Merged List (without duplicates): {result}")
