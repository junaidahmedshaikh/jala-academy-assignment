
def remove_first_occurrence(elements: list, target) -> list:
    """
    Removes the first occurrence of the target element from the list.
    Modifies the list in-place and returns it.

    :param elements: The list to modify
    :param target: The element to remove
    :return: The modified list
    """
    try:
        elements.remove(target)
    except ValueError:
        # Target not in list, do nothing
        pass
    return elements


def remove_all_occurrences(elements: list, target) -> list:
    """
    Creates a new list with all occurrences of the target element removed.

    :param elements: The original list
    :param target: The element to remove
    :return: A new list without the target element
    """
    return [item for item in elements if item != target]


if __name__ == "__main__":
    original_list_1 = [10, 20, 30, 20, 40]
    target_val = 20

    print(f"Original List: {original_list_1}")

    # Remove first occurrence
    list_copy = original_list_1.copy()
    result_first = remove_first_occurrence(list_copy, target_val)
    print(f"After removing first occurrence of {target_val}: {result_first}")

    # Remove all occurrences
    result_all = remove_all_occurrences(original_list_1, target_val)
    print(f"After removing all occurrences of {target_val}: {result_all}")
