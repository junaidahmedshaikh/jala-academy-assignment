"""

Title: Check StartsWith and EndsWith
"""


def main():
    main_str = "JALA Academy Python Assignment"

    prefix_1 = "JALA"
    prefix_2 = "Python"
    suffix_1 = "Assignment"
    suffix_2 = "Academy"

    print(f'Main String: "{main_str}"\n')

    print("Checking Prefixes:")
    print(f"- Starts with '{prefix_1}'? {main_str.startswith(prefix_1)}")
    print(f"- Starts with '{prefix_2}'? {main_str.startswith(prefix_2)}")
    print()

    print("Checking Suffixes:")
    print(f"- Ends with '{suffix_1}'? {main_str.endswith(suffix_1)}")
    print(f"- Ends with '{suffix_2}'? {main_str.endswith(suffix_2)}")


if __name__ == "__main__":
    main()
