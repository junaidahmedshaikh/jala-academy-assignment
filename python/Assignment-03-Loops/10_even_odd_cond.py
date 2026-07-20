
def check_even_odd():
    """Checks if a number is even or odd using if-else conditions."""
    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    if num % 2 == 0:
        print(f"{num} is an even number.")
    else:
        print(f"{num} is an odd number.")


if __name__ == "__main__":
    check_even_odd()
