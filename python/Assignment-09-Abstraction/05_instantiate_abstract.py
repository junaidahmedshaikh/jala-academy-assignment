"""

Problem Title: Try to Instantiate Abstract Class (Handle Error)
Short Description: Attempts to instantiate an abstract base class directly and
catches the resulting TypeError to show it cannot be instantiated.
"""

from abc import ABC, abstractmethod


class Appliance(ABC):
    """Abstract class representing an appliance."""

    @abstractmethod
    def turn_on(self) -> None:
        """Abstract method to turn on the appliance."""


def main() -> None:
    try:
        # Attempting to instantiate the abstract class directly
        appliance = Appliance()
    except TypeError as e:
        print(f"Successfully caught instantiation error: {e}")


if __name__ == "__main__":
    main()
