"""

Title: Pattern Matching using Regular Expressions
"""

import re


def is_valid_email(email):
    # Regex pattern for a standard email
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None


def is_only_digits(text):
    # Regex pattern to match only digits
    pattern = r"^\d+$"
    return re.match(pattern, text) is not None


def main():
    # Email tests
    emails = ["user@example.com", "invalid-email.com", "name.surname@domain.co.in"]
    print("Email Validation Results:")
    for email in emails:
        status = "VALID" if is_valid_email(email) else "INVALID"
        print(f"- '{email}' is a {status} email.")

    print()

    # Digit tests
    digit_tests = ["12345", "123a45", "9876543210"]
    print("Digit Match Results:")
    for test in digit_tests:
        status = "ONLY digits" if is_only_digits(test) else "NOT contain only digits"
        print(f"- '{test}' contains {status}.")


if __name__ == "__main__":
    main()
