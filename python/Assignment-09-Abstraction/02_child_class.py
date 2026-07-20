"""

Problem Title: Subclass Implementing Abstract Methods
Short Description: This program demonstrates the implementation of abstract methods
of an abstract class in a subclass, showing method overriding.
"""

from abc import ABC, abstractmethod


class Pet(ABC):
    """Abstract base class representing a Pet."""

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def get_sound(self) -> str:
        """Abstract method to get the pet's sound."""


class Cat(Pet):
    """Concrete subclass implementing the Pet abstract class."""

    def get_sound(self) -> str:
        """Implements the abstract get_sound method from Pet."""
        return "Meow!"


def main() -> None:
    cat = Cat("Whiskers")
    print(f"Cat name: {cat.name}")
    print(f"Cat sound: {cat.get_sound()}")


if __name__ == "__main__":
    main()
