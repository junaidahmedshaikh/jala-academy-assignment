"""

Problem Title: Password Complexity Validation
"""


class User:
    def __init__(self, username: str):
        self.username = username
        self._password = None

    @property
    def password(self) -> str:
        # We can raise an error to prevent reading the password in plaintext
        raise AttributeError("Password is write-only for security reasons.")

    @password.setter
    def password(self, new_password: str) -> None:
        if not isinstance(new_password, str):
            raise TypeError("Password must be a string.")
        if len(new_password) < 8:
            raise ValueError("Password must be at least 8 characters long.")
        if not any(char.isdigit() for char in new_password):
            raise ValueError("Password must contain at least one digit.")
        # Store password (in a real app, you would hash it here)
        self._password = new_password


if __name__ == "__main__":
    user = User("admin")
    print(f"Username: {user.username}\n")

    print("Testing 'short':")
    try:
        user.password = "short"
    except ValueError as e:
        print(f"Caught expected error: {e}\n")

    print("Testing 'no_numbers':")
    try:
        user.password = "no_numbers"
    except ValueError as e:
        print(f"Caught expected error: {e}\n")

    print("Testing 'validPass123':")
    try:
        user.password = "validPass123"
        print("Password updated successfully.")
    except ValueError as e:
        print(f"Unexpected error: {e}")
