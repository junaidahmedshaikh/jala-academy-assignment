

def find_largest():
    """Takes three numbers as input and prints the largest one."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        num3 = float(input("Enter third number: "))
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return

    # Compare to find the largest
    if (num1 >= num2) and (num1 >= num3):
        largest = num1
    elif (num2 >= num1) and (num2 >= num3):
        largest = num2
    else:
        largest = num3

    print(f"The largest number is {largest}")


if __name__ == "__main__":
    find_largest()
