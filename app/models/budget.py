
from decimal import Decimal, InvalidOperation

from app.models.category import Category


class Budget:

    def __init__(self, category, amount, month, year):

        # Validate category
        if not isinstance(category, Category):
            raise TypeError("Category must be a Category object")

        if category.category_type != "EXPENSE":
            raise ValueError("Budget requires an EXPENSE category")

        # Validate budget amount
        try:
            amount = Decimal(str(amount))
        except (InvalidOperation, ValueError):
            raise ValueError("Budget amount must be a valid number")

        if not amount.is_finite() or amount <= 0:
            raise ValueError("Budget amount must be greater than zero")

        # Validate month and year
        if not isinstance(month, int) or isinstance(month, bool) or not 1 <= month <= 12:
            raise ValueError("Month must be between 1 and 12")

        if not isinstance(year, int) or isinstance(year, bool) or year < 1:
            raise ValueError("Invalid year")

        self.category = category
        self.amount = amount
        self.month = month
        self.year = year
