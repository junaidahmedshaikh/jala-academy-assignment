"""

Problem Title: Dictionary Comprehension
"""


def generate_square_dictionary(start, end):
    """
    Generates a dictionary where the keys are numbers in the range [start, end]
    and values are the squares of those numbers.
    """
    return {num: num ** 2 for num in range(start, end + 1)}


def main():
    start_num = 1
    end_num = 10
    square_dict = generate_square_dictionary(start_num, end_num)
    print(f"Dictionary mapping numbers {start_num} to {end_num} to their squares:")
    print(square_dict)


if __name__ == "__main__":
    main()
