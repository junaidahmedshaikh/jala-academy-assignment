"""

Problem Title: Relative Imports Demo Module
Short Description: Demonstrates how to use relative imports to import peer modules within a package.
"""

from .class_one import ClassOne
from .class_two import ClassTwo


def run_relative_demo() -> None:
    """Uses relative imports to instantiate ClassOne and ClassTwo."""
    print("Inside relative_demo module using relative imports:")
    one = ClassOne()
    one.method_one()

    two = ClassTwo()
    two.method_two()
