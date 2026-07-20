"""
Assignment 2: Operators in Python
Question 6: Combine Conditions (Largest of Three)


"""

def find_largest(num1: float, num2: float, num3: float) -> float:
    """
    Finds the largest among three numbers using combined logical and relational conditions.
    """
    # Combining conditions with 'and' logical operator
    if num1 >= num2 and num1 >= num3:
        largest = num1
    elif num2 >= num1 and num2 >= num3:
        largest = num2
    else:
        largest = num3
        
    return largest


def main():
    print("--- Largest of Three Numbers ---")
    try:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))
        n3 = float(input("Enter third number: "))
    except ValueError:
        print("\nInvalid or empty input. Using sample values: 12.0, 35.0, 24.0\n")
        n1, n2, n3 = 12.0, 35.0, 24.0

    largest_num = find_largest(n1, n2, n3)
    print(f"The largest number among {n1}, {n2}, and {n3} is {largest_num}")


if __name__ == "__main__":
    main()
