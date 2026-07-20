"""

Title: String Concatenation
"""


def main():
    string1 = "Hello"
    string2 = "World"

    # Concatenate using '+' operator
    concat_plus = string1 + " " + string2
    print(f"Using '+' operator: {concat_plus}")

    # Concatenate using join()
    concat_join = " ".join([string1, string2])
    print(f"Using join(): {concat_join}")

    # Concatenate using f-strings
    concat_fstring = f"{string1} {string2}"
    print(f"Using f-strings: {concat_fstring}")


if __name__ == "__main__":
    main()
