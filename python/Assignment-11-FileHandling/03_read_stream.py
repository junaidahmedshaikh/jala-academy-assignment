"""

Problem Title: Compare read(), readline(), and readlines()
"""

import os


def prepare_demo_file(filename):
    """Creates a sample file with multiple lines to read."""
    lines = [
        "Python is fun.\n",
        "File handling is powerful.\n",
        "Keep learning every day.\n"
    ]
    with open(filename, 'w', encoding='utf-8') as file:
        file.writelines(lines)


def demonstrate_read(filename):
    """Reads the entire file contents at once using read()."""
    print("\n--- Using read() ---")
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
        print(content, end="")


def demonstrate_readline(filename):
    """Reads lines individually using readline()."""
    print("\n--- Using readline() ---")
    with open(filename, 'r', encoding='utf-8') as file:
        line1 = file.readline()
        line2 = file.readline()
        print(f"Line 1: {line1}", end="")
        print(f"Line 2: {line2}", end="")


def demonstrate_readlines(filename):
    """Reads all lines into a list of strings using readlines()."""
    print("\n\n--- Using readlines() ---")
    with open(filename, 'r', encoding='utf-8') as file:
        lines_list = file.readlines()
        print(lines_list)


def main():
    filename = "stream_demo.txt"
    prepare_demo_file(filename)
    
    demonstrate_read(filename)
    demonstrate_readline(filename)
    demonstrate_readlines(filename)
    
    # Cleanup demo file
    if os.path.exists(filename):
        os.remove(filename)


if __name__ == "__main__":
    main()
