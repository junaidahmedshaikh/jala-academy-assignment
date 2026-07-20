"""

Problem Title: Dictionary Operations
"""


def demonstrate_dict_operations():
    # 1. Creating a dictionary with 5 students (ID: Name)
    students = {
        101: "Alice",
        102: "Bob",
        103: "Charlie",
        104: "David",
        105: "Eva"
    }
    print("Initial Student Dictionary:")
    print(students)
    print()

    # 2. Adding entries
    students[106] = "Frank"
    print("After adding new student:")
    print(students)
    print()

    # 3. Updating entries
    students[102] = "Bobby"
    print("After updating student 102:")
    print(students)
    print()

    # 4. Accessing student names
    student_104 = students[104]
    print(f"Accessing Student 104: {student_104}")
    print()

    # 5. Printing all keys and values
    print("All keys and values (items):")
    for student_id, name in students.items():
        print(f"Student ID: {student_id}, Name: {name}")
    print()

    # 6. Printing only keys
    print("All Keys:", students.keys())
    print()

    # 7. Printing only values
    print("All Values:", students.values())
    print()

    # 8. Nested dictionary (name, age) access
    nested_students = {
        101: {"name": "Alice", "age": 20},
        102: {"name": "Bob", "age": 21},
        103: {"name": "Charlie", "age": 22}
    }
    print("Nested Dictionary:")
    print(nested_students)
    print()

    print("Accessing nested values:")
    print("Student 101 Name:", nested_students[101]["name"])
    print("Student 101 Age:", nested_students[101]["age"])
    print()

    # 9. Deleting elements (del, popitem, pop)
    # Deleting using del
    print("Deleting student 101 using del:")
    del nested_students[101]
    print(nested_students)
    print()

    # Deleting using pop
    popped_val = nested_students.pop(103)
    print(f"Popped student 103 using pop(): {popped_val}")
    print("Dictionary after pop():")
    print(nested_students)
    print()

    # Deleting using popitem (removes the last inserted key-value pair)
    popped_item = nested_students.popitem()
    print(f"Popped last item using popitem(): {popped_item}")
    print("Dictionary after popitem():")
    print(nested_students)


if __name__ == "__main__":
    demonstrate_dict_operations()
