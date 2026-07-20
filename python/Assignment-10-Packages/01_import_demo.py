"""

Problem Title: Demonstrate Package Imports
Short Description: Shows different ways to import packages and modules in Python.
"""

import os
import sys

# Ensure the script can locate mypackage regardless of current working directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    # 1. Importing the entire package
    import mypackage
    print("Successfully imported mypackage.")

    # 2. Importing specific classes directly from the package
    from mypackage import ClassOne
    print("Successfully imported ClassOne from mypackage.")

    # 3. Importing a specific module from the package
    from mypackage import class_two
    print("Successfully imported class_two module.")


if __name__ == "__main__":
    main()
