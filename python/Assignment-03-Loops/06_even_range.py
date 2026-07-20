

def print_even_range():
    """Prints even numbers from 10 to 20 inclusive using a while loop."""
    num = 10
    while num <= 20:
        if num % 2 == 0:
            print(num)
        num += 1


if __name__ == "__main__":
    print_even_range()
