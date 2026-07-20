"""

Problem Title: Unique Elements Only
"""


def get_non_repeated_elements(elements: list) -> list:
    """
    Returns a list of elements that appear exactly once in the input list.

    :param elements: The input list
    :return: A list of elements with frequency count equal to 1
    """
    frequency = {}
    for item in elements:
        frequency[item] = frequency.get(item, 0) + 1

    # Keep elements whose count is exactly 1
    return [item for item in elements if frequency[item] == 1]


def get_distinct_elements(elements: list) -> list:
    """
    Returns unique elements (duplicates removed) preserving insertion order.

    :param elements: The input list
    :return: A list of unique elements
    """
    seen = set()
    distinct = []
    for item in elements:
        if item not in seen:
            seen.add(item)
            distinct.append(item)
    return distinct


if __name__ == "__main__":
    sample_list = [1, 2, 3, 2, 4, 1, 5]
    print(f"Original List: {sample_list}")

    # Non-repeated elements (count = 1)
    non_repeated = get_non_repeated_elements(sample_list)
    print(f"Elements that appear exactly once: {non_repeated}")

    # Distinct elements (each value represented once)
    distinct_vals = get_distinct_elements(sample_list)
    print(f"Distinct elements (duplicates removed): {distinct_vals}")
