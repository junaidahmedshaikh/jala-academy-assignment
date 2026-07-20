"""

Problem Title: Check Key in Dictionary
"""


def check_student_id_exists(student_dict, student_id):
    """
    Checks if a student_id exists in student_dict.
    """
    if student_id in student_dict:
        return True
    return False


def main():
    # Pre-defined dictionary of students
    students = {
        101: "Alice",
        102: "Bob",
        103: "Charlie",
        104: "David",
        105: "Eva"
    }
    
    print("Available Student IDs:", list(students.keys()))
    try:
        search_id = int(input("Enter student ID to search: "))
        if check_student_id_exists(students, search_id):
            print(f"Student ID {search_id} exists in the dictionary. Student name is {students[search_id]}.")
        else:
            print(f"Student ID {search_id} does not exist in the dictionary.")
    except ValueError:
        print("Please enter a valid numeric Student ID.")


if __name__ == "__main__":
    main()
