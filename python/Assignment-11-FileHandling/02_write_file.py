"""

Problem Title: Write User Input to File (w and a modes)
"""


def write_to_file(filename, text):
    """Writes the given text to the file in 'w' (write/overwrite) mode."""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(text + "\n")
        print(f"Successfully wrote to '{filename}' (w mode).")
    except IOError as e:
        print(f"Error writing to file: {e}")


def append_to_file(filename, text):
    """Appends the given text to the file in 'a' (append) mode."""
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(text + "\n")
        print(f"Successfully appended to '{filename}' (a mode).")
    except IOError as e:
        print(f"Error appending to file: {e}")


def display_file_content(filename):
    """Reads and displays the file contents to verify changes."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            print(f"\n--- Current Contents of '{filename}' ---")
            print(file.read(), end="")
            print("---------------------------------------")
    except FileNotFoundError:
        print(f"File '{filename}' does not exist.")


def main():
    filename = "output_write_append.txt"
    
    print("--- Demonstrating 'w' (write) mode ---")
    user_write_input = input("Enter text to write (will overwrite the file): ") if False else "Hello from Write Mode!"
    print(f"Simulating input: '{user_write_input}'")
    write_to_file(filename, user_write_input)
    display_file_content(filename)
    
    print("\n--- Demonstrating 'a' (append) mode ---")
    user_append_input = input("Enter text to append: ") if False else "Hello from Append Mode!"
    print(f"Simulating input: '{user_append_input}'")
    append_to_file(filename, user_append_input)
    display_file_content(filename)


if __name__ == "__main__":
    main()
