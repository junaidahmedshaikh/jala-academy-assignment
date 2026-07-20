"""

Title: Replace Characters/Substrings in a String
"""


def main():
    original_str = "Java is a programming language. Java is popular."

    # Replace all occurrences of "Java" with "Python"
    replaced_all = original_str.replace("Java", "Python")

    # Replace only the first occurrence of "Java" with "Python"
    replaced_first = original_str.replace("Java", "Python", 1)

    print(f"Original string: {original_str}")
    print(f"After replacing 'Java' with 'Python': {replaced_all}")
    print(f"After replacing only the first occurrence of 'Java' with 'Python': {replaced_first}")


if __name__ == "__main__":
    main()
