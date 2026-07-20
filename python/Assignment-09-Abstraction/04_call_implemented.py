"""

Problem Title: Call Implemented Abstract Method
Short Description: This program demonstrates how a subclass implements an abstract method
and then calls it using a child class object.
"""

from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    """Abstract base class for payment processing."""

    @abstractmethod
    def process_payment(self, amount: float) -> None:
        """Abstract method for processing payment."""


class CreditCardPayment(PaymentProcessor):
    """Subclass implementing the payment processing via Credit Card."""

    def process_payment(self, amount: float) -> None:
        """Concrete implementation of the process_payment method."""
        print(f"Processing payment of ${amount} via Credit Card.")
        print("Payment processed successfully.")


def main() -> None:
    processor = CreditCardPayment()
    # Calling the implemented abstract method
    processor.process_payment(150.0)


if __name__ == "__main__":
    main()
