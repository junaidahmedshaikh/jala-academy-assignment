"""

Problem Title: Calling Parent Method using super()
"""


class A:
    def common_method(self):
        print("Common Method in Class A")


class B(A):
    def common_method(self):
        super().common_method()
        print("Common Method in Class B")


class C(B):
    def common_method(self):
        super().common_method()
        print("Common Method in Class C")


if __name__ == "__main__":
    print("Executing overridden method in C:")
    obj_c = C()
    obj_c.common_method()
