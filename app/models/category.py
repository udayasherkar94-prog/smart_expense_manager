
from app.core.validators import validate_string


class Category:

    VALID_TYPES = ("INCOME", "EXPENSE")

    def __init__(self, name, category_type):

        # Validate category name
        name = validate_string(name, "Category name")

        # Validate and normalize category type
        category_type = validate_string(
            category_type,
            "Category type"
        ).upper()

        if category_type not in self.VALID_TYPES:
            raise ValueError(
                "Category type must be INCOME or EXPENSE"
            )

        self.name = name.title()
        self.category_type = category_type

    def __str__(self):
        return f"{self.name} ({self.category_type})"
