"""

Problem Title: Seek to Position and Read
"""

import os


def prepare_demo_file(filename):
    """Creates a sample file for the seek demonstration."""
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("ABCDEFGHIJ")


def demonstrate_seek(filename):
    """Demonstrates seek and read operations on a file stream."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            print(f"Current pointer position before seek: {file.tell()}")
            
            # Move file pointer to the 4th index (5th character, 'E')
            print("Moving pointer to position 4...")
            file.seek(4)
            
            print(f"Current pointer position after seek: {file.tell()}")
            
            # Read 3 characters from the current position
            content = file.read(3)
            print(f"Reading 3 characters from position 4: {content}")
            
            print(f"Current pointer position after read: {file.tell()}")
            
    except IOError as e:
        print(f"File operations failed: {e}")


def main():
    filename = "seek_demo.txt"
    prepare_demo_file(filename)
    
    demonstrate_seek(filename)
    
    # Cleanup demo file
    if os.path.exists(filename):
        os.remove(filename)


if __name__ == "__main__":
    main()
