"""

Problem Title: Abstract Class with Multiple Abstract Methods
Short Description: Defines an abstract base class containing multiple abstract methods
and implements all of them in a subclass.
"""

from abc import ABC, abstractmethod


class Printer(ABC):
    """Abstract class representing a multi-function printing device."""

    @abstractmethod
    def save(self) -> None:
        """Abstract method to save document."""

    @abstractmethod
    def print_doc(self) -> None:
        """Abstract method to print document."""


class OfficePrinter(Printer):
    """Subclass implementing all abstract methods of Printer."""

    def save(self) -> None:
        print("Document saved.")

    def print_doc(self) -> None:
        print("Document printed.")


def main() -> None:
    printer = OfficePrinter()
    printer.save()
    printer.print_doc()


if __name__ == "__main__":
    main()
