"""
Assignment 2: Operators in Python
Question 7: Operator-Based Calculator


"""

def calculate(num1: float, num2: float, operator: str) -> None:
    """
    Performs the operation based on the given operator.
    """
    if operator == '+':
        result = num1 + num2
        print(f"Result: {num1} + {num2} = {result}")
    elif operator == '-':
        result = num1 - num2
        print(f"Result: {num1} - {num2} = {result}")
    elif operator == '*':
        result = num1 * num2
        print(f"Result: {num1} * {num2} = {result}")
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero is undefined.")
        else:
            result = num1 / num2
            print(f"Result: {num1} / {num2} = {result}")
    else:
        print(f"Error: Invalid operator '{operator}'. Please use +, -, *, or /.")


def main():
    print("--- Operator-Based Calculator ---")
    try:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))
        op = input("Enter operator (+, -, *, /): ").strip()
    except ValueError:
        print("\nInvalid or empty number input. Using sample values: num1 = 20.0, num2 = 4.0, operator = '*'")
        n1, n2, op = 20.0, 4.0, '*'

    calculate(n1, n2, op)


if __name__ == "__main__":
    main()
