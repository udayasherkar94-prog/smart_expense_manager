
from app.models.category import Category
from app.core.validators import validate_decimal


class Budget:

    def __init__(self, category, amount, month, year):

        # Validate category object
        if not isinstance(category, Category):
            raise TypeError("Category must be a Category object")

        if category.category_type != "EXPENSE":
            raise ValueError("Budget requires an EXPENSE category")

        # Validate budget amount
        self.amount = validate_decimal(
            amount,
            "Budget amount"
        )

        # Validate month
        if not isinstance(month, int) or isinstance(month, bool):
            raise TypeError("Month must be an integer")

        if not 1 <= month <= 12:
            raise ValueError("Month must be between 1 and 12")

        # Validate year
        if not isinstance(year, int) or isinstance(year, bool):
            raise TypeError("Year must be an integer")

        if year < 1:
            raise ValueError("Invalid year")

        self.category = category
        self.month = month
        self.year = year
