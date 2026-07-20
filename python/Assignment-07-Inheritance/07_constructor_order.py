"""

Problem Title: Constructor Execution Order
"""


class A:
    def __init__(self):
        print("Constructor of Class A called.")


class B(A):
    def __init__(self):
        super().__init__()
        print("Constructor of Class B called.")


class C(B):
    def __init__(self):
        super().__init__()
        print("Constructor of Class C called.")


if __name__ == "__main__":
    print("--- Instantiating Class C ---")
    obj_c = C()
