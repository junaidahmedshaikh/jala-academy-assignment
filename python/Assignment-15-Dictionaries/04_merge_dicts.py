"""

Problem Title: Merge Two Dictionaries
"""


def merge_with_update(dict1, dict2):
    """
    Merges two dictionaries by copying the first and calling update() with the second.
    """
    merged = dict1.copy()
    merged.update(dict2)
    return merged


def merge_with_operator(dict1, dict2):
    """
    Merges two dictionaries using the union operator (|).
    """
    return dict1 | dict2


def main():
    class_a = {101: "Alice", 102: "Bob"}
    class_b = {103: "Charlie", 104: "David"}
    
    print("Dictionary 1 (Class A):", class_a)
    print("Dictionary 2 (Class B):", class_b)
    print()
    
    merged_update = merge_with_update(class_a, class_b)
    print("Merged dictionary using update():")
    print(merged_update)
    print()
    
    merged_op = merge_with_operator(class_a, class_b)
    print("Merged dictionary using union operator (|):")
    print(merged_op)


if __name__ == "__main__":
    main()
