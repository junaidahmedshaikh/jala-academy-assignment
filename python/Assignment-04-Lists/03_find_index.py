
def find_element_index(elements: list, target) -> int:
    """
    Finds the index of a target element in a list.

    :param elements: The list to search in
    :param target: The value to search for
    :return: The index of the target if found, or -1 if not found
    """
    for index, element in enumerate(elements):
        if element == target:
            return index
    return -1


if __name__ == "__main__":
    sample_list = [10, 20, 30, 40, 50]

    # Search for an existing element
    search_val_1 = 30
    index_1 = find_element_index(sample_list, search_val_1)
    if index_1 != -1:
        print(f"Element {search_val_1} found at index: {index_1}")
    else:
        print(f"Element {search_val_1} was not found in the list.")

    # Search for a non-existing element
    search_val_2 = 99
    index_2 = find_element_index(sample_list, search_val_2)
    if index_2 != -1:
        print(f"Element {search_val_2} found at index: {index_2}")
    else:
        print(f"Element {search_val_2} was not found in the list.")
