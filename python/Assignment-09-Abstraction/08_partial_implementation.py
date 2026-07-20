"""

Problem Title: Subclass Not Implementing All Abstract Methods (Partial Implementation)
Short Description: Shows that a subclass that does not implement all abstract methods
of its base class remains abstract and cannot be instantiated.
"""

from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract class representing a person with multiple responsibilities."""

    @abstractmethod
    def breathe(self) -> None:
        """Abstract method to breathe."""

    @abstractmethod
    def do_work(self) -> None:
        """Abstract method to do work."""


class Worker(Person):
    """
    Subclass that implements only one of the abstract methods.
    Since it does not implement 'do_work', Worker is also an abstract class.
    """

    def breathe(self) -> None:
        print("Worker is breathing.")


def main() -> None:
    try:
        # Worker is abstract and cannot be instantiated
        worker = Worker()
    except TypeError as e:
        print(f"Caught expected TypeError when instantiating partially implemented subclass: {e}")


if __name__ == "__main__":
    main()
