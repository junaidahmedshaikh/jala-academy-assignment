"""

Title: Trim Whitespaces from Strings
"""


def main():
    sample_str = "   Hello JALA!   "

    print(f"Original string: '{sample_str}'")
    print(f"Length: {len(sample_str)}")
    print()

    # Using strip() to remove both leading and trailing spaces
    trimmed_both = sample_str.strip()
    print(f"After strip() (both ends): '{trimmed_both}'")
    print(f"Length: {len(trimmed_both)}")
    print()

    # Using lstrip() to remove leading spaces
    trimmed_left = sample_str.lstrip()
    print(f"After lstrip() (leading only): '{trimmed_left}'")
    print(f"Length: {len(trimmed_left)}")
    print()

    # Using rstrip() to remove trailing spaces
    trimmed_right = sample_str.rstrip()
    print(f"After rstrip() (trailing only): '{trimmed_right}'")
    print(f"Length: {len(trimmed_right)}")


if __name__ == "__main__":
    main()
