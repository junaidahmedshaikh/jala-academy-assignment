"""
Assignment 2: Operators in Python
Question 2: Simulating Increment and Decrement
"""

def simulate_increment_decrement(number: float) -> None:
    """
    Demonstrates increment and decrement simulation on the given number
    using Python's assignment operators.
    """
    print(f"Initial Value: {number}\n")

    # Python simulation of increment (number++)
    print("Performing Increment (+= 1):")
    # We reassign using += operator
    number += 1
    print(f"Value after increment: {number}\n")

    # Python simulation of decrement (number--)
    print("Performing Decrement (-= 1) on the incremented value:")
    # We reassign using -= operator
    number -= 1
    print(f"Value after decrement: {number}")


def main():
    print("--- Simulating Increment and Decrement ---")
    try:
        user_input = input("Enter a number: ")
        val = float(user_input)
    except ValueError:
        print("\nInvalid or empty input. Using sample value: 10.0\n")
        val = 10.0

    simulate_increment_decrement(val)


if __name__ == "__main__":
    main()
