"""

Problem Title: Read and Print File Contents
"""

import os


def create_sample_file(filename):
    """Creates a sample file for demonstration purposes if it doesn't exist."""
    content = "Welcome to JALA Academy.\nPython File Handling Assignment."
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(content)
    print(f"Sample file '{filename}' created successfully.\n")


def read_and_print_file(filename):
    """Reads the contents of the file and prints it to the console."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print("--- File Contents ---")
            print(content)
            print("---------------------")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except IOError as e:
        print(f"Error: An I/O error occurred: {e}")


def main():
    filename = "sample_input.txt"
    
    # Ensuring the sample file exists for the test run
    if not os.path.exists(filename):
        create_sample_file(filename)
        
    print(f"Reading contents from '{filename}':")
    read_and_print_file(filename)


if __name__ == "__main__":
    main()
