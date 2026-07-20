"""

Problem Title: Alias Imports Demo
Short Description: Demonstrates how to import modules or classes using aliases to avoid naming conflicts.
"""

import os
import sys

# Ensure the script can locate mypackage regardless of current working directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importing classes with aliases
from mypackage import ClassOne as FirstClass
from mypackage import ClassTwo as SecondClass


def main() -> None:
    # Instantiating using the aliases
    first = FirstClass()
    first.method_one()
    print("Executing method_one of ClassOne via alias.")

    second = SecondClass()
    second.method_two()
    print("Executing method_two of ClassTwo via alias.")


if __name__ == "__main__":
    main()
