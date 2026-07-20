"""

Title: Modify Class Variable via Instance
"""


class Academy:
    # Class variable
    name = "JALA Academy"


def main():
    # Create an instance of the class
    academy_instance = Academy()

    print("Initial values:")
    print(f"Access via Class: {Academy.name}")
    print(f"Access via Instance: {academy_instance.name}")
    print()

    # Attempt to modify class variable using the instance
    academy_instance.name = "JALA Bangalore"

    print("After modifying class variable via instance:")
    print(f"Access via Instance (modified): {academy_instance.name}")
    print(f"Access via Class (original): {Academy.name}")


if __name__ == "__main__":
    main()
