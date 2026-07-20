"""

Assignment-14-Exceptions: Question 6
Problem Title: Custom Exception (Bank Balance Demo)
"""


class InsufficientBalanceError(Exception):
    """
    Custom exception raised when an account balance is insufficient for a withdrawal.
    """

    def __init__(self, balance: float, amount: float) -> None:
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Insufficient funds! Available balance: ${self.balance}, "
            f"Attempted withdrawal: ${self.amount}"
        )


class BankAccount:
    """
    A simple bank account simulation that tracks balance and supports withdrawals.
    """

    def __init__(self, initial_balance: float) -> None:
        self.balance = initial_balance

    def withdraw(self, amount: float) -> None:
        """
        Withdraws money from the bank account.

        Parameters:
        amount (float): The amount to withdraw.

        Raises:
        InsufficientBalanceError: If amount exceeds balance.
        """
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance -= amount
        print(f"Withdrawal of ${amount} successful. Remaining balance: ${self.balance}")


# Example usage
if __name__ == "__main__":
    account = BankAccount(100.0)
    try:
        account.withdraw(50.0)
        account.withdraw(150.0)  # Should trigger the custom exception
    except InsufficientBalanceError as e:
        print(f"Transaction Failed: {e}")
