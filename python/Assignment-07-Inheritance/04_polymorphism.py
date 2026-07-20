"""

Problem Title: Polymorphism in Inheritance Hierarchy
"""


class A:
    def common_method(self):
        print("Common Method in Class A")


class B(A):
    def common_method(self):
        print("Common Method in Class B")


class C(B):
    def common_method(self):
        print("Common Method in Class C")


if __name__ == "__main__":
    # In Python, variables are dynamically typed. 
    # An 'A' reference can refer to any instance of A or its subclasses.
    ref: A = A()
    print("Calling common_method on reference:")
    ref.common_method()

    # Assigning subclass B object to the same reference
    ref = B()
    print("\nAssigning reference to B object:")
    ref.common_method()

    # Assigning subclass C object to the same reference
    ref = C()
    print("\nAssigning reference to C object:")
    ref.common_method()
