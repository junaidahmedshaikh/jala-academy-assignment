"""

Problem Title: Instance Variables in Inheritance
"""


class A:
    def __init__(self):
        self.public_var = "Value in Class A"
        self.__private_var = "Value in Class A"

    def show_private_a(self):
        print(f"Reading A's private var from Class A method: {self.__private_var}")


class B(A):
    def __init__(self):
        super().__init__()
        self.public_var = "Value in Class B"
        self.__private_var = "Value in Class B"

    def show_private_b(self):
        print(f"Reading B's private var from Class B method: {self.__private_var}")


class C(B):
    def __init__(self):
        super().__init__()
        self.public_var = "Value in Class C"
        self.__private_var = "Value in Class C"

    def show_private_c(self):
        print(f"Reading C's private var from Class C method: {self.__private_var}")


if __name__ == "__main__":
    obj_c = C()

    print("=== Case 1: Public Instance Variables (Overriding) ===")
    # The subclass assignment overwrote the base class assignment because they share the same namespace
    print(f"Accessing public var on C's instance: {obj_c.public_var}")

    print("\n=== Case 2: Private Instance Variables (Name Mangling) ===")
    # Due to name mangling, each class retains its own separate private variable
    obj_c.show_private_a()
    obj_c.show_private_b()
    obj_c.show_private_c()

    print("\n=== Inspecting the Object Dictionary (__dict__) ===")
    print(obj_c.__dict__)
