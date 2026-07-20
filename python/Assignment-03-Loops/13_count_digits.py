
def count_digits():
    """Counts the number of digits in an integer using a while loop."""
    try:
        user_input = input("Enter a number: ")
        # Convert to int to validate it's an integer
        num = int(user_input)
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    # Handle negative numbers and zero
    temp = abs(num)

    # If the number is 0, it has 1 digit
    if temp == 0:
        digit_count = 1
    else:
        digit_count = 0
        while temp > 0:
            digit_count += 1
            temp = temp // 10

    print(f"The number of digits in {num} is {digit_count}.")


if __name__ == "__main__":
    count_digits()
