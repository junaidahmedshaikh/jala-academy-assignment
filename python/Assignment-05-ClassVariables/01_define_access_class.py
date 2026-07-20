"""

Title: Class Variable Definition and Access via Class Name
"""


class Academy:
    # Class variable shared by all instances
    name = "JALA Academy"


def main():
    # Access class variable using the class name
    print(f"Class variable accessed via Class: {Academy.name}")


if __name__ == "__main__":
    main()
