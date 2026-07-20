"""

Problem Title: Append Data with Timestamp
"""

import datetime
import os


def append_log_with_timestamp(filename, message):
    """Appends the given message to the file with a current timestamp prefix."""
    # Get current timestamp formatted as YYYY-MM-DD HH:MM:SS
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_entry = f"[{timestamp}] {message}\n"
    
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(formatted_entry)
        print(f"Appended log message with timestamp to '{filename}'...")
    except IOError as e:
        print(f"Error writing log: {e}")


def display_log_contents(filename):
    """Reads and prints all the entries in the log file."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            print(f"\n--- '{filename}' Content ---")
            print(file.read(), end="")
            print("------------------------------")
    except FileNotFoundError:
        print(f"File '{filename}' does not exist.")


def main():
    filename = "log_file.txt"
    message = "Log entry: Application started successfully."
    
    append_log_with_timestamp(filename, message)
    display_log_contents(filename)
    
    # Clean up file
    if os.path.exists(filename):
        os.remove(filename)


if __name__ == "__main__":
    main()
