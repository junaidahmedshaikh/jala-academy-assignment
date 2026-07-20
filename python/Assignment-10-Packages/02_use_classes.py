"""

Problem Title: Instantiate and Call Package Classes
Short Description: Instantiates ClassOne and ClassTwo from mypackage and calls their methods.
"""

import os
import sys

# Ensure the script can locate mypackage regardless of current working directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mypackage import ClassOne, ClassTwo


def main() -> None:
    # Instantiate ClassOne and call its method
    one = ClassOne()
    one.method_one()

    # Instantiate ClassTwo and call its method
    two = ClassTwo()
    two.method_two()


if __name__ == "__main__":
    main()
