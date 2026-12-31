
from decimal import Decimal

from app.core.validators import validate_string, validate_decimal

class SavingsGoal:

    def __init__(self, name, target_amount, saved_amount=0):

        # Validate savings goal name
        self.name = validate_string(name, "Goal name").title()

        # Validate target amount
        self.target_amount = validate_decimal(
            target_amount,
            "Target amount"
        )

        # Validate saved amount (zero is allowed)
        self.saved_amount = validate_decimal(
            saved_amount,
            "Saved amount",
            allow_zero=True
        )

    def add_savings(self, amount):

        amount = validate_decimal(amount, "Savings amount")

        self.saved_amount += amount

        return f"Added Rs. {amount:.2f} to {self.name}"

    @property
    def remaining_amount(self):
        remaining = self.target_amount - self.saved_amount
        return max(Decimal("0.00"), remaining)

    @property
    def progress(self):
        return (self.saved_amount / self.target_amount) * Decimal("100")

    @property
    def is_completed(self):
        return self.saved_amount >= self.target_amount

    def get_details(self):

        status = "COMPLETED" if self.is_completed else "IN PROGRESS"

        return (
            f"\nGoal: {self.name}"
            f"\nTarget Amount: Rs. {self.target_amount:.2f}"
            f"\nSaved Amount: Rs. {self.saved_amount:.2f}"
            f"\nRemaining Amount: Rs. {self.remaining_amount:.2f}"
            f"\nProgress: {self.progress:.2f}%"
            f"\nStatus: {status}"
        )
