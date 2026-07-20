"""

Problem Title: Count Lines, Words, and Characters in a File
"""

import os


def create_sample_file(filename):
    """Creates a sample file with multiple words and lines."""
    content = "Hello World!\nPython File Handling.\nAssignment seven."
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(content)


def analyze_file(filename):
    """Counts lines, words, and characters of a file and prints the results."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            
        line_count = len(lines)
        word_count = 0
        char_count_with_spaces = 0
        char_count_no_spaces = 0
        
        for line in lines:
            # Word count: Split by whitespace
            words = line.split()
            word_count += len(words)
            
            # Character count including spaces and newlines
            char_count_with_spaces += len(line)
            
            # Character count excluding spaces and newlines
            char_count_no_spaces += sum(len(word) for word in words)
            
        print(f"Analyzing file '{filename}'...")
        print(f"Total Lines: {line_count}")
        print(f"Total Words: {word_count}")
        print(f"Total Characters (including spaces/newlines): {char_count_with_spaces}")
        print(f"Total Characters (excluding whitespace): {char_count_no_spaces}")
        
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except IOError as e:
        print(f"Error reading file: {e}")


def main():
    filename = "count_test.txt"
    create_sample_file(filename)
    
    analyze_file(filename)
    
    # Cleanup demo file
    if os.path.exists(filename):
        os.remove(filename)


if __name__ == "__main__":
    main()
