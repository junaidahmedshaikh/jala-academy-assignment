
def check_prime():
    """Checks if a given integer is a prime number."""
    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    if num <= 1:
        print(f"{num} is not a prime number.")
        return

    # Check for factors from 2 up to the square root of num
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")


if __name__ == "__main__":
    check_prime()
