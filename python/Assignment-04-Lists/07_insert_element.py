
def insert_element(elements: list, target, index: int) -> list:
    """
    Inserts a target element at the specified index in the list.
    Modifies the list in-place and returns it.

    :param elements: The list to modify
    :param target: The element to insert
    :param index: The position index where the element should be inserted
    :return: The modified list
    """
    # Ensure the index is within logical bounds or handled properly by python
    elements.insert(index, target)
    return elements


if __name__ == "__main__":
    sample_list = [1, 2, 3, 4]
    element_to_insert = 99
    target_index = 2

    print(f"Original List: {sample_list}")
    result = insert_element(sample_list.copy(), element_to_insert, target_index)
    print(f"List after inserting {element_to_insert} at index {target_index}: {result}")
