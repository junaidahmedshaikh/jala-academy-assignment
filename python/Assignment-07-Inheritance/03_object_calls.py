"""

Problem Title: Method Calls via Object References
"""


class A:
    def specific_a1(self):
        print("A - Specific Method 1")

    def specific_a2(self):
        print("A - Specific Method 2")

    def common_method(self):
        print("A - Common Method")


class B(A):
    def specific_b1(self):
        print("B - Specific Method 1")

    def specific_b2(self):
        print("B - Specific Method 2")

    def common_method(self):
        print("B - Common Method")


class C(B):
    def specific_c1(self):
        print("C - Specific Method 1")

    def specific_c2(self):
        print("C - Specific Method 2")

    def common_method(self):
        print("C - Common Method")


if __name__ == "__main__":
    # Create objects
    obj_a = A()
    obj_b = B()
    obj_c = C()

    # Call methods using Class A object
    print("=== Calling methods using A's object ===")
    obj_a.specific_a1()
    obj_a.specific_a2()
    obj_a.common_method()

    # Call methods using Class B object
    print("\n=== Calling methods using B's object ===")
    obj_b.specific_a1()  # Inherited from A
    obj_b.specific_a2()  # Inherited from A
    obj_b.specific_b1()
    obj_b.specific_b2()
    obj_b.common_method()  # Overridden in B

    # Call methods using Class C object
    print("\n=== Calling methods using C's object ===")
    obj_c.specific_a1()  # Inherited from A (via B)
    obj_c.specific_a2()  # Inherited from A (via B)
    obj_c.specific_b1()  # Inherited from B
    obj_c.specific_b2()  # Inherited from B
    obj_c.specific_c1()
    obj_c.specific_c2()
    obj_c.common_method()  # Overridden in C
