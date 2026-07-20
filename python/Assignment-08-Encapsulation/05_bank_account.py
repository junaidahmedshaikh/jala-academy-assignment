"""

Problem Title: Encapsulation in a Bank Account Class
"""


class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self._balance = float(initial_balance)

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0 or amount > self._balance:
            raise ValueError("Insufficient funds or invalid amount.")
        self._balance -= amount


if __name__ == "__main__":
    account = BankAccount("John Doe", 1000.0)
    print(f"Initial Balance: ${account.balance:.2f}")

    print("Depositing $500.00...")
    account.deposit(500.0)
    print(f"New Balance: ${account.balance:.2f}")

    print("Depositing -$50.00...")
    try:
        account.deposit(-50.0)
    except ValueError as e:
        print(f"Caught error: {e}")

    print("Withdrawing $300.00...")
    account.withdraw(300.0)
    print(f"New Balance: ${account.balance:.2f}")

    print("Withdrawing $2000.00...")
    try:
        account.withdraw(2000.0)
    except ValueError as e:
        print(f"Caught error: {e}")

    print(f"Final Balance: ${account.balance:.2f}")
