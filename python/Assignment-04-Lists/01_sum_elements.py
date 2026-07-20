
def calculate_sum(numbers: list) -> float:
    """
    Calculates the sum of elements in a list.

    :param numbers: List of numbers (int or float)
    :return: The sum of the list elements
    """
    total = 0.0
    for num in numbers:
        total += num
    # Return as int if it has no decimal part, otherwise float
    return int(total) if total.is_integer() else total


if __name__ == "__main__":
    sample_list = [10, 20, 30, 40, 50]
    result = calculate_sum(sample_list)
    print(f"List: {sample_list}")
    print(f"Sum of elements: {result}")
