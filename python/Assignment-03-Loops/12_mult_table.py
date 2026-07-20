

def print_multiplication_table():
    """Takes a number and prints its multiplication table up to 10."""
    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    print(f"Multiplication table of {num}:")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")


if __name__ == "__main__":
    print_multiplication_table()
