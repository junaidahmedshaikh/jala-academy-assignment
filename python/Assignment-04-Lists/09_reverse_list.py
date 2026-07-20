
def reverse_using_slicing(elements: list) -> list:
    """Returns a new list with elements in reverse order using slicing."""
    return elements[::-1]


def reverse_in_place_custom(elements: list) -> list:
    """
    Reverses the list in-place using a two-pointer technique.

    :param elements: The list to reverse in-place
    :return: The reversed list
    """
    left = 0
    right = len(elements) - 1
    while left < right:
        # Swap elements at left and right indices
        elements[left], elements[right] = elements[right], elements[left]
        left += 1
        right -= 1
    return elements


if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5]
    print(f"Original List: {sample_list}")

    # Reverse using slicing (creates a new list)
    reversed_slice = reverse_using_slicing(sample_list)
    print(f"Reversed list (using slicing): {reversed_slice}")

    # Reverse in-place using custom two-pointer function
    list_to_reverse = sample_list.copy()
    reversed_custom = reverse_in_place_custom(list_to_reverse)
    print(f"Reversed list (using custom two-pointer): {reversed_custom}")
