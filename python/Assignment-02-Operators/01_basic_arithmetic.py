"""
Assignment 2: Operators in Python
Question 1: Basic Arithmetic Operations

"""

def perform_arithmetic_operations(num1: float, num2: float) -> None:
    """
    Performs addition, subtraction, multiplication, and division on two numbers
    and prints the formatted results.
    """
    # Addition
    addition = num1 + num2
    print(f"Addition: {num1} + {num2} = {addition}")

    # Subtraction
    subtraction = num1 - num2
    print(f"Subtraction: {num1} - {num2} = {subtraction}")

    # Multiplication
    multiplication = num1 * num2
    print(f"Multiplication: {num1} * {num2} = {multiplication}")

    # Division (with zero-division prevention)
    if num2 == 0:
        print(f"Division: {num1} / {num2} = Undefined (Division by Zero)")
    else:
        division = num1 / num2
        print(f"Division: {num1} / {num2} = {division}")


def main():
    print("--- Basic Arithmetic Operations Demonstration ---")
    try:
        # Prompting user input
        num1_input = input("Enter first number: ")
        num2_input = input("Enter second number: ")
        
        # Parse inputs to float
        num1 = float(num1_input)
        num2 = float(num2_input)
    except ValueError:
        # Fallback to sample values if inputs are invalid or empty
        print("\nInvalid or empty input. Using sample values: num1 = 15.0, num2 = 3.0")
        num1, num2 = 15.0, 3.0

    print("\nResults:")
    perform_arithmetic_operations(num1, num2)


if __name__ == "__main__":
    main()
