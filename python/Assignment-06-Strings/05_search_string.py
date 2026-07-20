"""

Title: Search Substring in String
"""


def main():
    main_str = "Welcome to JALA Academy Python Program"
    search_found = "JALA"
    search_not_found = "Java"

    print(f'Main String: "{main_str}"\n')

    # Using find()
    print("Using find():")
    idx_find_found = main_str.find(search_found)
    idx_find_not_found = main_str.find(search_not_found)
    print(f"- Index of '{search_found}': {idx_find_found}")
    print(f"- Index of '{search_not_found}': {idx_find_not_found} (Not found)")
    print()

    # Using index()
    print("Using index():")
    try:
        idx_index_found = main_str.index(search_found)
        print(f"- Index of '{search_found}': {idx_index_found}")
    except ValueError as e:
        print(f"- Index of '{search_found}': Raised ValueError: {e}")

    try:
        idx_index_not_found = main_str.index(search_not_found)
        print(f"- Index of '{search_not_found}': {idx_index_not_found}")
    except ValueError as e:
        print(f"- Index of '{search_not_found}': Raised ValueError: {e}")


if __name__ == "__main__":
    main()
