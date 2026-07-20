"""

Problem Title: Swap Keys and Values (Reverse Dictionary)
"""


def reverse_dictionary(original_dict):
    """
    Returns a new dictionary with keys and values swapped.
    Note: If the original dictionary contains duplicate values,
    the last key encountered will overwrite the others.
    """
    return {value: key for key, value in original_dict.items()}


def main():
    # Original dictionary of student ID to Name
    students = {
        101: "Alice",
        102: "Bob",
        103: "Charlie",
        104: "David",
        105: "Eva"
    }
    
    print("Original Dictionary (ID -> Name):")
    print(students)
    print()
    
    reversed_students = reverse_dictionary(students)
    print("Reversed Dictionary (Name -> ID):")
    print(reversed_students)


if __name__ == "__main__":
    main()
