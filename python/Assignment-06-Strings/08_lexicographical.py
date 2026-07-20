"""

Title: Lexicographical Comparison of Strings
"""


def main():
    str1 = "apple"
    str2 = "banana"
    str3 = "Apple"

    print(f"Comparing '{str1}' and '{str2}':")
    print(f"- '{str1}' < '{str2}': {str1 < str2}")
    print(f"- '{str1}' > '{str2}': {str1 > str2}")
    print()

    print(f"Comparing '{str1}' and '{str3}' (Case-sensitive):")
    print(f"- '{str1}' < '{str3}': {str1 < str3}")
    print(f"- '{str1}' > '{str3}': {str1 > str3}")


if __name__ == "__main__":
    main()
