"""

Problem Title: Specific and Overridden Methods in Hierarchy
"""


class A:
    def specific_a1(self):
        print("Specific Method 1 in Class A")

    def specific_a2(self):
        print("Specific Method 2 in Class A")

    def common_method(self):
        print("Common Method in Class A")


class B(A):
    def specific_b1(self):
        print("Specific Method 1 in Class B")

    def specific_b2(self):
        print("Specific Method 2 in Class B")

    def common_method(self):
        print("Common Method in Class B")


class C(B):
    def specific_c1(self):
        print("Specific Method 1 in Class C")

    def specific_c2(self):
        print("Specific Method 2 in Class C")

    def common_method(self):
        print("Common Method in Class C")


if __name__ == "__main__":
    a = A()
    b = B()
    c = C()

    print("--- Class A Specific ---")
    a.specific_a1()
    a.specific_a2()
    a.common_method()

    print("\n--- Class B Specific ---")
    b.specific_b1()
    b.specific_b2()
    b.common_method()

    print("\n--- Class C Specific ---")
    c.specific_c1()
    c.specific_c2()
    c.common_method()
