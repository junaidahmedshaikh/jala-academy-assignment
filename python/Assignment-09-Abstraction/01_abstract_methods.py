"""

Problem Title: Abstract Class with Abstract and Non-Abstract Methods
Short Description: This program demonstrates how to define an abstract base class
containing both abstract and non-abstract (concrete) methods in Python.
"""

from abc import ABC, abstractmethod


class Animal(ABC):
    """
    Abstract base class representing an Animal.
    """

    def __init__(self, name: str):
        """Initializes the animal name."""
        self.name = name

    @abstractmethod
    def make_sound(self) -> str:
        """Abstract method that must be implemented by subclasses to define the animal's sound."""

    def sleep(self) -> None:
        """Non-abstract method that provides a common behavior for all animals."""
        print(f"{self.name} is sleeping.")


class Dog(Animal):
    """
    Concrete subclass implementing the abstract make_sound method.
    """

    def make_sound(self) -> str:
        return "Woof!"


def main() -> None:
    # Instantiate the subclass
    dog = Dog("Dog")
    print(f"Dog says: {dog.make_sound()}")
    dog.sleep()


if __name__ == "__main__":
    main()
