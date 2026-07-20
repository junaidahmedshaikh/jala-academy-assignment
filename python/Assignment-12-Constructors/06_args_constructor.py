"""

Problem Title: Constructor Accepting *args (Variable Arguments)
"""


class MultiArgClass:
    """Class showcasing the use of *args in constructor initialization."""

    def __init__(self, *args):
        """Constructor receiving arbitrary positional arguments."""
        print(f"Initializing with *args: {args}")
        
        if len(args) == 0:
            self.language = "Unknown"
            self.version = 0.0
            self.level = "Beginner"
            print("- No arguments provided. Default state.")
        elif len(args) == 1:
            self.language = args[0]
            self.version = 0.0
            self.level = "Beginner"
            print(f"- One argument: Language = {self.language}")
        elif len(args) == 2:
            self.language = args[0]
            self.version = args[1]
            self.level = "Beginner"
            print(f"- Two arguments: Language = {self.language}, Version = {self.version}")
        else:
            self.language = args[0]
            self.version = args[1]
            self.level = args[2]
            print(f"- Three arguments: Language = {self.language}, Version = {self.version}, Level = {self.level}")
        print()


def main():
    # Calling with zero arguments
    MultiArgClass()
    
    # Calling with one argument
    MultiArgClass("Python")
    
    # Calling with two arguments
    MultiArgClass("Python", 3.12)
    
    # Calling with three arguments
    MultiArgClass("Python", 3.12, "Advanced")


if __name__ == "__main__":
    main()
