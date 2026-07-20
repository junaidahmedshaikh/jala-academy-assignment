"""

Title: Count Vowels and Consonants
"""


def count_vowels_and_consonants(text):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in text:
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


def main():
    sample_text = "Hello, JALA Academy 123!"

    v_count, c_count = count_vowels_and_consonants(sample_text)

    print(f'Original string: "{sample_text}"')
    print(f"Vowels: {v_count}")
    print(f"Consonants: {c_count}")


if __name__ == "__main__":
    main()
