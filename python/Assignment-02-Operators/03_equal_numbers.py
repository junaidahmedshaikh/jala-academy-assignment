"""

Assignment 2: Operators in Python
Question 3: Check if Two Numbers are Equal
"""

def check_equality(num1: float, num2: float) -> None:
    """
    Checks if two numbers are equal and prints an appropriate message.
    """
    # The '==' comparison operator evaluates to True if operands are equal
    if num1 == num2:
        print(f"The numbers {num1} and {num2} are equal.")
    else:
        print(f"The numbers {num1} and {num2} are NOT equal.")


def main():
    print("--- Equality Check Demonstration ---")
    try:
        num1_input = input("Enter first number: ")
        num2_input = input("Enter second number: ")
        num1 = float(num1_input)
        num2 = float(num2_input)
    except ValueError:
        print("\nInvalid or empty input. Using sample values: num1 = 25.0, num2 = 25.0\n")
        num1, num2 = 25.0, 25.0

    check_equality(num1, num2)


if __name__ == "__main__":
    main()
