"""

Assignment 2: Operators in Python
Question 4: Relational Operators Demonstration
"""

def demonstrate_relational_operators(num1: float, num2: float) -> None:
    """
    Compares two numbers using all relational operators and prints results.
    """
    print(f"Comparing {num1} and {num2}:")
    
    # Less than (<)
    print(f"{num1} < {num2}  -> {num1 < num2}")
    
    # Less than or equal to (<=)
    print(f"{num1} <= {num2} -> {num1 <= num2}")
    
    # Greater than (>)
    print(f"{num1} > {num2}  -> {num1 > num2}")
    
    # Greater than or equal to (>=)
    print(f"{num1} >= {num2} -> {num1 >= num2}")


def main():
    print("--- Relational Operators Demonstration ---")
    try:
        num1_input = input("Enter first number: ")
        num2_input = input("Enter second number: ")
        num1 = float(num1_input)
        num2 = float(num2_input)
    except ValueError:
        print("\nInvalid or empty input. Using sample values: num1 = 8.0, num2 = 12.0\n")
        num1, num2 = 8.0, 12.0

    demonstrate_relational_operators(num1, num2)


if __name__ == "__main__":
    main()
