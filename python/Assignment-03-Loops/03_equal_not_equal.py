


def compare_numbers():
    """Takes two numbers as input and checks if they are equal or not."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return

    # Check for equality
    if num1 == num2:
        print(f"{num1} and {num2} are equal.")
    else:
        print(f"{num1} and {num2} are not equal.")

    # Check for inequality
    if num1 != num2:
        print(f"It is True that {num1} and {num2} are not equal.")
    else:
        print(f"It is False that {num1} and {num2} are not equal.")


if __name__ == "__main__":
    compare_numbers()
