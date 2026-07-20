"""

Assignment-14-Exceptions: Question 7
Problem Title: Finally Block in File Operations
"""

import os


def read_file_content(filepath: str) -> None:
    """
    Attempts to open and read a file, handling FileNotFoundError, and
    uses the finally block to ensure cleanup/closure notification occurs.

    Parameters:
    filepath (str): The path to the file.
    """
    file = None
    try:
        print("Attempting to open the file...")
        file = open(filepath, "r")
        content = file.read()
        print(f"File content: {content}")
    except FileNotFoundError:
        print(f"Error: File '{filepath}' was not found.")
    finally:
        if file is not None:
            file.close()
            print("File has been closed successfully.")
        print("Cleaning up: File operation block finished execution.")


# Example usage
if __name__ == "__main__":
    # Test case 1: Non-existent file
    read_file_content("nonexistent.txt")

    # Test case 2: Create a temp file and read it
    temp_file = "temp_demo.txt"
    try:
        with open(temp_file, "w") as f:
            f.write("Hello, finally block demonstration!")
        print("\nReading existing file:")
        read_file_content(temp_file)
    finally:
        # Clean up the file from disk if it exists
        if os.path.exists(temp_file):
            os.remove(temp_file)
