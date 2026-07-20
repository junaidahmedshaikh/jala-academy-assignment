
def copy_using_method(original: list) -> list:
    """Copies list using list.copy()."""
    return original.copy()


def copy_using_slicing(original: list) -> list:
    """Copies list using slicing [:]."""
    return original[:]


def copy_using_constructor(original: list) -> list:
    """Copies list using the list() constructor."""
    return list(original)


if __name__ == "__main__":
    source_list = [1, 2, 3, 4, 5]
    print(f"Source List: {source_list}")

    # Method 1
    copied_1 = copy_using_method(source_list)
    print(f"Using copy method: {copied_1} (Is same object: {copied_1 is source_list})")

    # Method 2
    copied_2 = copy_using_slicing(source_list)
    print(f"Using slicing: {copied_2} (Is same object: {copied_2 is source_list})")

    # Method 3
    copied_3 = copy_using_constructor(source_list)
    print(f"Using list() constructor: {copied_3} (Is same object: {copied_3 is source_list})")
