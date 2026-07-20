"""

Problem Title: Count Even and Odd Numbers in a List
"""


def count_even_odd(numbers: list) -> tuple:
    """
    Counts even and odd numbers in a list.

    :param numbers: List of integers
    :return: A tuple of (even_count, odd_count)
    """
    even_count = 0
    odd_count = 0

    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return even_count, odd_count


if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    evens, odds = count_even_odd(sample_list)
    print(f"List: {sample_list}")
    print(f"Even count: {evens}")
    print(f"Odd count: {odds}")
