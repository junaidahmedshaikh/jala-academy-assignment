
def calculate_average(numbers: list) -> float:
    """
    Calculates the average of elements in a list.

    :param numbers: List of numbers (int or float)
    :return: The average of the list elements, or 0.0 if the list is empty
    """
    if not numbers:
        return 0.0

    total = 0.0
    for num in numbers:
        total += num

    return total / len(numbers)


if __name__ == "__main__":
    sample_list = [10, 20, 30, 40, 50]
    result = calculate_average(sample_list)
    print(f"List: {sample_list}")
    print(f"Average of elements: {result}")
