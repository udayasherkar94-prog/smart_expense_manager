
from datetime import datetime

from app.models.category import Category
from app.core.validators import validate_string, validate_decimal


class Transaction:
    def __init__(self, amount, description, transaction_date=None):

        # Validate transaction amount
        self.amount = validate_decimal(amount, "Amount")

        # Validate transaction description
        self.description = validate_string(description, "Description")

        # Set the transaction date
        if transaction_date is None:
            transaction_date = datetime.now()

        if not isinstance(transaction_date, datetime):
            raise TypeError("Transaction date must be a datetime object")

        self.transaction_date = transaction_date

    def get_details(self):
        return (
            f"{self.description}: Rs. {self.amount:.2f} "
            f"| Date: {self.transaction_date.strftime('%d-%m-%Y')}"
        )


class Income(Transaction):
    def __init__(self, amount, description, source, transaction_date=None):

        super().__init__(amount, description, transaction_date)

        self.source = validate_string(source, "Income source")

    def get_details(self):
        return (
            f"Income | {self.source} | "
            f"{self.description} | Rs. {self.amount:.2f} "
            f"| Date: {self.transaction_date.strftime('%d-%m-%Y')}"
        )


class Expense(Transaction):
    def __init__(self, amount, description, category, transaction_date=None):

        super().__init__(amount, description, transaction_date)

        if not isinstance(category, Category):
            raise TypeError("Category must be a Category object")

        if category.category_type != "EXPENSE":
            raise ValueError("Expense requires an EXPENSE category")

        self.category = category

    def get_details(self):
        return (
            f"Expense | {self.category.name} | "
            f"{self.description} | Rs. {self.amount:.2f} "
            f"| Date: {self.transaction_date.strftime('%d-%m-%Y')}"
        )
