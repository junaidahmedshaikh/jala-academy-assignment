
def check_palindrome():
    """Checks if a given integer is a palindrome."""
    try:
        user_input = input("Enter a number: ")
        num = int(user_input)
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    # Convert to string and compare with its reverse
    num_str = str(num)
    if num_str == num_str[::-1]:
        print(f"{num} is a palindrome.")
    else:
        print(f"{num} is not a palindrome.")


if __name__ == "__main__":
    check_palindrome()
