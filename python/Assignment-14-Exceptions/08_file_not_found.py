"""

Assignment-14-Exceptions: Question 8
Problem Title: Handle FileNotFoundError
"""

import json


def load_config(filepath: str) -> dict:
    """
    Attempts to read JSON configuration from filepath.
    If FileNotFoundError occurs, returns default fallback configuration.

    Parameters:
    filepath (str): The configuration file path.

    Returns:
    dict: The configuration options dictionary.
    """
    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Warning: '{filepath}' not found. Loading default fallback configuration.")
        return {"theme": "light", "language": "en"}


# Example usage
if __name__ == "__main__":
    config = load_config("missing_config.json")
    print(f"Current Configuration: {config}")
