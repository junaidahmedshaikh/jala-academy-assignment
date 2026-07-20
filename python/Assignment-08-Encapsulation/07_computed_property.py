"""

Problem Title: Computed Properties
"""


class Rectangle:
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Width must be positive.")
        self._width = value

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Height must be positive.")
        self._height = value

    @property
    def area(self) -> float:
        # Computed property: dynamically calculated
        return self._width * self._height


if __name__ == "__main__":
    rect = Rectangle(5.0, 10.0)
    print(f"Rectangle: {rect.width} x {rect.height}")
    print(f"Computed Area: {rect.area}")

    print("\nUpdating dimensions...")
    rect.width = 8.0
    rect.height = 12.0
    print(f"Rectangle: {rect.width} x {rect.height}")
    print(f"Computed Area: {rect.area}")
