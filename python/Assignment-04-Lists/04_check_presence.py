
def contains_value(elements: list, target) -> bool:
    """
    Checks if a list contains a specific value.

    :param elements: The list to check
    :param target: The value to search for
    :return: True if the target value is in the list, False otherwise
    """
    # We can use the 'in' operator to check presence
    return target in elements


if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]

    # Test presence of 3
    val_1 = 3
    present_1 = contains_value(sample_list, val_1)
    print(f"List: {sample_list}")
    print(f"Does the list contain {val_1}? {present_1}")

    # Test presence of 10
    val_2 = 10
    present_2 = contains_value(sample_list, val_2)
    print(f"Does the list contain {val_2}? {present_2}")
