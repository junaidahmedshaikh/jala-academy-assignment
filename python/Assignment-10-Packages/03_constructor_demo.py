"""

Problem Title: Constructor Execution Trace
Short Description: Illustrates the trace of constructor execution when package classes are instantiated.
"""

import os
import sys

# Ensure the script can locate mypackage regardless of current working directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mypackage import ClassOne, ClassTwo


def main() -> None:
    print("--- Instantiating ClassOne ---")
    one = ClassOne()

    print("--- Instantiating ClassTwo ---")
    two = ClassTwo()


if __name__ == "__main__":
    main()
