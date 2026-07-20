"""

Problem Title: Package Initialization
Short Description: The __init__.py file defines initialization code and package-level imports.
"""

print("Initializing mypackage...")

# Expose classes and methods at the package level
from .class_one import ClassOne
from .class_two import ClassTwo
from .relative_demo import run_relative_demo

__all__ = ["ClassOne", "ClassTwo", "run_relative_demo"]
