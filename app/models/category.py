
class Category:

    VALID_TYPES = ("INCOME", "EXPENSE")

    def __init__(self, name, category_type):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Category name cannot be empty")

        category_type = category_type.upper()

        if category_type not in self.VALID_TYPES:
            raise ValueError("Category type must be INCOME or EXPENSE")

        self.name = name.strip().title()
        self.category_type = category_type

    def __str__(self):
        return f"{self.name} ({self.category_type})"
