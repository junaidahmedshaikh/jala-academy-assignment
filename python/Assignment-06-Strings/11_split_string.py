"""

Title: Split Strings
"""


def main():
    csv_str = "Python,Java,C++,JavaScript"
    space_str = "Python is fun"

    # Split by comma
    split_all = csv_str.split(",")

    # Split by comma with maxsplit parameter
    split_max_1 = csv_str.split(",", 1)

    # Split by spaces (default behavior when no delimiter is passed)
    split_spaces = space_str.split()

    print(f"Original string: {csv_str}")
    print(f"Split by comma (default/all): {split_all}")
    print(f"Split by comma (max split = 1): {split_max_1}")
    print(f"Split by spaces: {split_spaces}")


if __name__ == "__main__":
    main()
