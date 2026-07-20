"""

Title: Modify Class Variable via Class Name
"""


class Academy:
    # Class variable
    name = "JALA Academy"


def main():
    # Create instances of the class
    instance_1 = Academy()
    instance_2 = Academy()

    print("Initial values:")
    print(f"Access via Class: {Academy.name}")
    print(f"Access via Instance 1: {instance_1.name}")
    print(f"Access via Instance 2: {instance_2.name}")
    print()

    # Modify class variable using the class name
    Academy.name = "JALA Tech"

    print("After modifying class variable via Class Name:")
    print(f"Access via Class (modified): {Academy.name}")
    print(f"Access via Instance 1 (modified): {instance_1.name}")
    print(f"Access via Instance 2 (modified): {instance_2.name}")


if __name__ == "__main__":
    main()
