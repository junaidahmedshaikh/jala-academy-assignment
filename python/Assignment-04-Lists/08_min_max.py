
def find_min_max(numbers: list) -> tuple:
    """
    Finds the minimum and maximum numbers in a list without using built-ins.

    :param numbers: List of numbers
    :return: A tuple of (minimum, maximum)
    """
    if not numbers:
        return None, None

    min_val = numbers[0]
    max_val = numbers[0]

    for num in numbers[1:]:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num

    return min_val, max_val


if __name__ == "__main__":
    sample_list = [23, 4, 98, 12, 5, 87]
    minimum, maximum = find_min_max(sample_list)
    print(f"List: {sample_list}")
    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
