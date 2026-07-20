"""

Title: Substring Extraction via Slicing
"""


def main():
    sample_str = "JALA Academy Python"

    # Slicing from index 0 to 4 (exclusive)
    slice_1 = sample_str[0:4]

    # Slicing from index 5 to 12 (exclusive)
    slice_2 = sample_str[5:12]

    # Slicing the last 6 characters
    slice_3 = sample_str[-6:]

    # Slicing with a step of 2
    slice_4 = sample_str[::2]

    print(f"Original string: {sample_str}")
    print(f"Sliced (index 0 to 4): {slice_1}")
    print(f"Sliced (index 5 to 12): {slice_2}")
    print(f"Sliced (last 6 characters): {slice_3}")
    print(f"Sliced (every second character): {slice_4}")


if __name__ == "__main__":
    main()
