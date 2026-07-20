"""

Problem Title: Count Entries in Dictionary
"""


def count_dictionary_entries(dictionary):
    """
    Returns the total number of entries in the given dictionary.
    """
    return len(dictionary)


def main():
    # Pre-defined dictionary representing students
    students = {
        101: "Alice",
        102: "Bob",
        103: "Charlie",
        104: "David",
        105: "Eva"
    }
    
    print("Student Dictionary:", students)
    total_students = count_dictionary_entries(students)
    print(f"Total number of students in dictionary: {total_students}")


if __name__ == "__main__":
    main()
