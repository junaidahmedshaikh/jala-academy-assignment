
def check_armstrong():
    """Checks if a given integer is an Armstrong number."""
    try:
        user_input = input("Enter a number: ")
        num = int(user_input)
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    # Calculate number of digits
    num_str = str(num)
    n = len(num_str)

    # Calculate sum of digits raised to the power of n
    total_sum = sum(int(digit) ** n for digit in num_str)

    if total_sum == num:
        print(f"{num} is an Armstrong number.")
    else:
        print(f"{num} is not an Armstrong number.")


if __name__ == "__main__":
    check_armstrong()
