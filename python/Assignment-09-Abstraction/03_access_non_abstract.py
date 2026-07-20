"""

Problem Title: Access Non-Abstract Method from Child Object
Short Description: Demonstrates calling a concrete (non-abstract) method defined in
the abstract parent class using an instance of the child class.
"""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract class representing a vehicle."""

    def start_engine(self) -> None:
        """Non-abstract method to start the engine."""
        print("Starting the vehicle...")

    def stop_engine(self) -> None:
        """Non-abstract method to stop the engine."""
        print("Stopping the vehicle...")

    @abstractmethod
    def drive(self) -> None:
        """Abstract method to be implemented by child classes."""


class Car(Vehicle):
    """Concrete subclass of Vehicle."""

    def drive(self) -> None:
        print("Car is driving.")


def main() -> None:
    my_car = Car()
    # Accessing non-abstract methods from parent class
    my_car.start_engine()
    # Accessing implemented abstract method
    my_car.drive()
    # Accessing non-abstract methods from parent class
    my_car.stop_engine()


if __name__ == "__main__":
    main()
