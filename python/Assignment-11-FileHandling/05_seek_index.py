"""

Problem Title: Seek to Index and Read N Characters
"""

import os


def prepare_demo_file(filename):
    """Creates a sample file for testing seek and read functionality."""
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("Python File Handling Seek Assignment.")


def read_at_index(filename, index, num_chars):
    """Seeks to the specified index and reads num_chars characters from the file."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            # Seek to target index
            file.seek(index)
            # Read N characters
            result = file.read(num_chars)
            return result
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None
    except IOError as e:
        print(f"Error during file seek/read: {e}")
        return None


def main():
    filename = "index_demo.txt"
    prepare_demo_file(filename)
    
    index = 12
    num_chars = 8
    
    print(f"Reading from file '{filename}'...")
    content = read_at_index(filename, index, num_chars)
    
    if content is not None:
        print(f"Successfully read {num_chars} characters from index {index}: '{content}'")
        
    # Cleanup demo file
    if os.path.exists(filename):
        os.remove(filename)


if __name__ == "__main__":
    main()
