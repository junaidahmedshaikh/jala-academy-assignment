"""

Problem Title: Instance Attributes Initialization and Printing
"""


class Product:
    """Class representing a Product with multiple instance attributes."""

    def __init__(self, prod_id, name, price):
        """Constructor to initialize instance attributes."""
        print("Initializing Product instance attributes...")
        self.prod_id = prod_id
        self.name = name
        self.price = price

    def print_details(self):
        """Prints attributes using direct reference."""
        print("--- Direct Reference Printing ---")
        print(f"Product ID: {self.prod_id}")
        print(f"Product Name: {self.name}")
        print(f"Product Price: {self.price}")


def main():
    # Instantiate object and initialize attributes
    laptop = Product(101, "Laptop", 899.99)
    
    # 1. Print details using direct reference in a method
    laptop.print_details()
    
    # 2. Print attributes dynamically using __dict__
    print("\n--- Inspection using __dict__ ---")
    print(laptop.__dict__)


if __name__ == "__main__":
    main()
