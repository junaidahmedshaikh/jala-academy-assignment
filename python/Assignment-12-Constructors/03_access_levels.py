"""

Problem Title: Public, Protected, and Private Constructors and Attributes
"""


class AccessLevelDemo:
    """Class showcasing Public, Protected, and Private attributes."""

    def __init__(self):
        self.public_attr = "Public Value"
        self._protected_attr = "Protected Value"
        self.__private_attr = "Private Value"

    def get_private_attr(self):
        """Getter method to access the private attribute from outside."""
        return self.__private_attr


class PrivateConstructorDemo:
    """Class showcasing simulated Private constructor using a secret key verification."""

    _secret_key = object()

    def __init__(self, key, value):
        if key is not PrivateConstructorDemo._secret_key:
            raise ValueError("Direct instantiation is not allowed. Use get_instance() factory method.")
        self.value = value

    @classmethod
    def get_instance(cls, value):
        """Factory method to instantiate the class (simulating a private constructor)."""
        return cls(cls._secret_key, value)


def main():
    print("--- 1. Testing Attribute Access Levels ---")
    demo = AccessLevelDemo()
    
    # Public attributes can be accessed freely
    print(f"Accessing public attribute: {demo.public_attr}")
    
    # Protected attributes can be accessed (by convention we shouldn't, but python allows it)
    print(f"Accessing protected attribute: {demo._protected_attr}")
    
    # Private attributes cannot be accessed directly (Python performs name mangling)
    try:
        print(f"Accessing private attribute directly: {demo.__private_attr}")
    except AttributeError:
        print("Failed to access private attribute directly!")
        
    # Access private attribute using getter
    print(f"Accessing private attribute via getter: {demo.get_private_attr()}")
    
    print("\n--- 2. Testing Simulated Private Constructor ---")
    
    # Direct instantiation attempt
    print("Direct initialization of PrivateConstructorClass:")
    try:
        obj = PrivateConstructorDemo(None, "Direct Attempt")
    except ValueError as e:
        print(f"Caught expected exception: {e}")
        
    # Standard factory instantiation
    print("\nCreating instance via factory method:")
    obj_ok = PrivateConstructorDemo.get_instance("Secret Data")
    print(f"Successfully created object using factory method. Value: {obj_ok.value}")


if __name__ == "__main__":
    main()
