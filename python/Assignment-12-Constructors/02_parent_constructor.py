"""

Problem Title: Call Parent Constructor using super()
"""


class Parent:
    """Parent class representing a generic mechanical component."""

    def __init__(self, component_type):
        """Parent constructor initializing the component type."""
        self.component_type = component_type
        print(f"Parent constructor called. Component: {self.component_type}")


class Child(Parent):
    """Child class representing a specific Vehicle using a component."""

    def __init__(self, component_type, model_name):
        """Child constructor invoking the parent class constructor and initializing model_name."""
        # Call Parent class constructor using super()
        super().__init__(component_type)
        self.model_name = model_name
        print(f"Child constructor called. Model Name: {self.model_name}")

    def display(self):
        """Displays all attributes from both parent and child classes."""
        print("--- Object Details ---")
        print(f"Component Type: {self.component_type}")
        print(f"Model Name: {self.model_name}")


def main():
    vehicle = Child("Electric Motor", "Tesla Model S")
    vehicle.display()


if __name__ == "__main__":
    main()
