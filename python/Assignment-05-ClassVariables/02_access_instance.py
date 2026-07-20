"""

Title: Access Class Variable via Instance
"""


class Academy:
    # Class variable shared by all instances
    name = "JALA Academy"


def main():
    # Create an instance of the class
    academy_instance = Academy()

    # Access class variable using the instance
    print(f"Class variable accessed via Instance: {academy_instance.name}")


if __name__ == "__main__":
    main()
