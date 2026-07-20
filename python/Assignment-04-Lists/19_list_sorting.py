"""

Problem Title: Sort List Without sort() or sorted()
"""


def bubble_sort(elements: list) -> list:
    """
    Sorts a list of elements in ascending order using Bubble Sort.
    Modifies the list in-place and returns it.

    :param elements: The list to sort
    :return: The sorted list
    """
    n = len(elements)
    # Traverse through all list elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Traverse the list from 0 to n-i-1
            # Swap if the element found is greater than the next element
            if elements[j] > elements[j + 1]:
                elements[j], elements[j + 1] = elements[j + 1], elements[j]
    return elements


if __name__ == "__main__":
    sample_list = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original List: {sample_list}")

    sorted_list = bubble_sort(sample_list.copy())
    print(f"Sorted List: {sorted_list}")
