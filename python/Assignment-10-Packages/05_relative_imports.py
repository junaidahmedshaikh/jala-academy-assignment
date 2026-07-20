"""

Problem Title: Relative Imports Demo
Short Description: Executes a demo that showcases relative imports within the mypackage package.
"""

import os
import sys

# Ensure the script can locate mypackage regardless of current working directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mypackage import run_relative_demo


def main() -> None:
    # Run the demo function which performs relative imports internally
    run_relative_demo()


if __name__ == "__main__":
    main()
