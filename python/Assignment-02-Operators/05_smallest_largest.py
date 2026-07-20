"""
Assignment 2: Operators in Python
Question 5: Find Smaller and Larger Numbers

"""

def find_smaller_larger(num1: float, num2: float) -> None:
    """
    Determines and prints the smaller and larger of two numbers using
    conditional comparison logic.
    """
    # If the numbers are equal
    if num1 == num2:
        print(f"Both numbers are equal to {num1}")
        return

    # Comparison to identify smaller and larger
    if num1 < num2:
        smaller = num1
        larger = num2
    else:
        smaller = num2
        larger = num1

    print(f"Smaller number: {smaller}")
    print(f"Larger number: {larger}")


def main():
    print("--- Smaller and Larger Number Finder ---")
    try:
        num1_input = input("Enter first number: ")
        num2_input = input("Enter second number: ")
        num1 = float(num1_input)
        num2 = float(num2_input)
    except ValueError:
        print("\nInvalid or empty input. Using sample values: num1 = 45.0, num2 = 18.0\n")
        num1, num2 = 45.0, 18.0

    find_smaller_larger(num1, num2)


if __name__ == "__main__":
    main()
