"""

Problem Title: Internal and Private Variables Convention
"""


class DataStore:
    def __init__(self):
        # Single underscore: convention for internal use (protected)
        self._internal = "Internal Value"
        # Double underscore: triggers name mangling (private)
        self.__private = "Private Value"

    def get_private(self) -> str:
        return self.__private


if __name__ == "__main__":
    store = DataStore()

    # Single underscore access
    print(f"Internal variable _internal: {store._internal}")
    print("Accessing _internal directly (not recommended but allowed in Python)\n")

    # Double underscore direct access fails
    print("Attempting to access __private directly...")
    try:
        print(store.__private)
    except AttributeError as e:
        print(f"Caught expected error: {type(e).__name__}: {e}\n")

    # Double underscore access via name mangling
    print(f"Accessing __private via name mangling: {store._DataStore__private}")

    # Double underscore access via getter
    print(f"Accessing __private via getter: {store.get_private()}")
