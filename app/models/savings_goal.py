from decimal import Decimal,InvalidOperation


class SavingsGoal:

    def __init__(self,name,target_amount,saved_amount=0):


        # validate goal name

        if not isinstance(name,str) or not name.strip():
            raise ValueError("Goal name cannot be emepty")


        #Convert amount into Decimal

        try:

            target_amount = Decimal(str(target_amount))
            saved_amount = Decimal(str(saved_amount))
        except (InvalidOperation,ValueError):
            raise ValueError("Amount must be valid numbers")


        #Validate target amount
        if not target_amount.is_finite() or target_amount <=0:
            raise ValueError("Target amount must be greater than zero")


        # Validate saved amount

        if not saved_amount.is_finite() or saved_amount < 0:
            raise ValueError ("Saved amount cannot be negative")

        self.name = name.strip().title()
        self.target_amount = target_amount
        self.saved_amount = saved_amount


    def add_savings(self,amount):

        try:
            amount = Decimal(str(amount))

        except (InvalidOperation,ValueError):
            raise ValueError("Savings amount must be a valid number")

        if not amount.is_finite() or amount <=0:
            raise ValueError("Saving amount must be greater than zero")

        self.saved_amount +=amount

        return f"Added Rs.{amount:.2f} to {self.name}"

    @property
    def remaining_amount(self):
        remaining = self.target_amount - self.saved_amount
        return max(Decimal("0.00"), remaining)
    
    @property
    def is_completed(self):
        return self.saved_amount >=self.target_amount


    @property
    def progress(self):
        return (self.saved_amount / self.target_amount) * Decimal("100")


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
