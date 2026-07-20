"""

Problem Title: Check File Read and Write Permissions
"""

import os


def create_test_file(filename):
    """Creates a temporary file to test permissions."""
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("Temp data for permissions check.")


def check_file_permissions(filename):
    """Checks and prints the read and write permissions of the file."""
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' does not exist.")
        return

    # Check read permission
    is_readable = os.access(filename, os.R_OK)
    # Check write permission
    is_writable = os.access(filename, os.W_OK)

    print(f"Checking permissions for '{filename}':")
    print(f"- Read permission: {'Readable' if is_readable else 'Not Readable'}")
    print(f"- Write permission: {'Writable' if is_writable else 'Not Writable'}")


def main():
    filename = "permission_test.txt"
    create_test_file(filename)
    
    check_file_permissions(filename)
    
    # Cleanup file
    if os.path.exists(filename):
        os.remove(filename)


if __name__ == "__main__":
    main()
