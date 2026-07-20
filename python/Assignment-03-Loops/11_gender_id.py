
def identify_gender():
    """Takes 'M' or 'F' as input and identifies gender."""
    gender = input("Enter gender (M/F): ").strip().upper()

    if gender == 'M':
        print("Male")
    elif gender == 'F':
        print("Female")
    else:
        print("Invalid Input")


if __name__ == "__main__":
    identify_gender()
