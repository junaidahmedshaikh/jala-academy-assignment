"""

Problem Title: Frequency Count of Each Element in a List
"""


def count_frequencies(elements: list) -> dict:
    """
    Counts the frequency of each element in a list.

    :param elements: The list of elements to count
    :return: A dictionary where keys are elements and values are their frequencies
    """
    frequency = {}
    for item in elements:
        frequency[item] = frequency.get(item, 0) + 1
    return frequency


if __name__ == "__main__":
    sample_list = [1, 2, 8, 3, 2, 2, 2, 5, 1]
    freq_dict = count_frequencies(sample_list)

    print(f"List: {sample_list}")
    print("Frequency of each element:")
    for element, count in freq_dict.items():
        print(f"  Element {element}: {count} times")
