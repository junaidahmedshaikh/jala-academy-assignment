"""

Problem Title: Copy File Content
"""

import os
import shutil


def create_source_file(filename):
    """Creates a sample source file with some test content."""
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("This is the original content to be copied.")


def copy_file_manual(src, dest):
    """Copies content from src to dest using standard file stream read/write."""
    try:
        with open(src, 'r', encoding='utf-8') as source_file:
            content = source_file.read()
        with open(dest, 'w', encoding='utf-8') as dest_file:
            dest_file.write(content)
        print("Copy operation successful using standard file stream.")
    except IOError as e:
        print(f"Error copying files manually: {e}")


def copy_file_shutil(src, dest):
    """Copies file from src to dest using shutil module."""
    try:
        shutil.copy(src, dest)
        print("Copy operation successful using shutil.copy().")
    except IOError as e:
        print(f"Error copying files with shutil: {e}")


def verify_file_content(filename):
    """Reads and displays the file content for verification."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            print("--- Destination File Content ---")
            print(file.read())
            print("---------------------------------")
    except FileNotFoundError:
        print(f"File '{filename}' does not exist.")


def main():
    source = "source.txt"
    destination_manual = "destination.txt"
    destination_shutil = "destination_shutil.txt"
    
    create_source_file(source)
    
    print(f"Copying content from '{source}' to '{destination_manual}'...")
    copy_file_manual(source, destination_manual)
    verify_file_content(destination_manual)
    
    print(f"\nCopying content from '{source}' to '{destination_shutil}' using shutil...")
    copy_file_shutil(source, destination_shutil)
    verify_file_content(destination_shutil)
    
    # Cleanup temporary files
    for filename in [source, destination_manual, destination_shutil]:
        if os.path.exists(filename):
            os.remove(filename)


if __name__ == "__main__":
    main()
