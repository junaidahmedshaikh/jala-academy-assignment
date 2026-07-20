"""

Problem Title: Class Hierarchy A -> B -> C
"""


class A:
    def method_a(self):
        print("Method in Class A called.")


class B(A):
    def method_b(self):
        print("Method in Class B called.")


class C(B):
    def method_c(self):
        print("Method in Class C called.")


if __name__ == "__main__":
    # Instantiate the most derived class C
    obj_c = C()
    
    # Access methods from all levels of the hierarchy
    obj_c.method_a()
    obj_c.method_b()
    obj_c.method_c()
