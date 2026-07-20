"""

Title: Compare Strings in Python
"""


def main():
    str1 = "Python"
    str2 = "Python"
    str3 = "python"

    print(f"Comparing '{str1}' and '{str2}':")
    print(f"- Using == : {str1 == str2}")
    print(f"- Using != : {str1 != str2}")
    print()

    print(f"Comparing '{str1}' and '{str3}':")
    print(f"- Using == : {str1 == str3}")
    print(f"- Using != : {str1 != str3}")


if __name__ == "__main__":
    main()
