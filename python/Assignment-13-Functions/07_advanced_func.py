"""

Assignment-13-Functions: Question 7
Problem Title: Advanced Function Parameter Combination
"""


def combined_function(topic: str, category: str = "General", *args, **kwargs) -> None:
    """
    Demonstrates standard parameters, default parameters, *args, and **kwargs.

    Parameters:
    topic (str): The main topic.
    category (str): The category of the topic. Defaults to "General".
    *args: Arbitrary positional arguments representing versions or related values.
    **kwargs: Arbitrary keyword arguments representing additional metadata.
    """
    print(f"Topic: {topic}")
    print(f"Category: {category}")
    print(f"Version Arguments (*args): {args}")
    print(f"Metadata (**kwargs): {kwargs}")


# Example usage
if __name__ == "__main__":
    combined_function(
        "Python",
        "Programming",
        3.10,
        3.11,
        author="Guido",
        release_year=1991
    )
