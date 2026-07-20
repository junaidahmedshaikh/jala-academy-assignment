
def print_even_odd_1_to_50():
    """Prints even and odd numbers between 1 and 50, clearly labeled."""
    evens = []
    odds = []
    for i in range(1, 51):
        if i % 2 == 0:
            evens.append(str(i))
        else:
            odds.append(str(i))

    print("Even numbers:")
    print(" ".join(evens))
    print("\nOdd numbers:")
    print(" ".join(odds))


if __name__ == "__main__":
    print_even_odd_1_to_50()
