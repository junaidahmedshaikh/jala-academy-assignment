"""

Problem Title: Shape Class Hierarchy (Abstract Class in Real World)
Short Description: Implements a Shape abstract class with Circle and Rectangle
subclasses implementing the area and perimeter calculations.
"""

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Abstract base class representing a generic geometric Shape."""

    @abstractmethod
    def get_area(self) -> float:
        """Calculate and return the area of the shape."""

    @abstractmethod
    def get_perimeter(self) -> float:
        """Calculate and return the perimeter of the shape."""


class Circle(Shape):
    """Circle subclass representing a circle shape."""

    def __init__(self, radius: float):
        self.radius = radius

    def get_area(self) -> float:
        return math.pi * (self.radius ** 2)

    def get_perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Rectangle subclass representing a rectangle shape."""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def get_area(self) -> float:
        return self.width * self.height

    def get_perimeter(self) -> float:
        return 2 * (self.width + self.height)


def main() -> None:
    circle = Circle(5.0)
    rectangle = Rectangle(5.0, 10.0)

    print(f"Circle Area: {circle.get_area():.2f}")
    print(f"Circle Perimeter: {circle.get_perimeter():.2f}")
    print(f"Rectangle Area: {rectangle.get_area():.2f}")
    print(f"Rectangle Perimeter: {rectangle.get_perimeter():.2f}")


if __name__ == "__main__":
    main()
