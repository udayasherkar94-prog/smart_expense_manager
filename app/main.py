
from datetime import datetime

from app.models.account import Account
from app.models.transaction import Income, Expense
from app.models.category import Category
from app.models.budget import Budget
from app.services.transaction_manager import TransactionManager


# Create account and transaction manager
account = Account("Ajit")
manager = TransactionManager(account)


# Create expense categories
food_category = Category("Food", "EXPENSE")
travel_category = Category("Travel", "EXPENSE")
shopping_category = Category("Shopping", "EXPENSE")


# Create income
salary = Income(
    30000,
    "Monthly Salary",
    "Company Salary",
    datetime(2026, 12, 1)
)


# Create expenses
food = Expense(
    3000,
    "Monthly Food",
    food_category,
    datetime(2026, 12, 5)
)

food_extra = Expense(
    500,
    "Snacks",
    food_category,
    datetime(2026, 12, 10)
)

travel = Expense(
    2000,
    "Travel Expenses",
    travel_category,
    datetime(2026, 12, 12)
)

shopping = Expense(
    2500,
    "Shopping",
    shopping_category,
    datetime(2026, 12, 15)
)


# Add transactions
manager.add_transaction(salary)
manager.add_transaction(food)
manager.add_transaction(food_extra)
manager.add_transaction(travel)
manager.add_transaction(shopping)


# Create monthly budgets
food_budget = Budget(food_category, 5000, 12, 2026)
travel_budget = Budget(travel_category, 3000, 12, 2026)
shopping_budget = Budget(shopping_category, 2000, 12, 2026)


# Store budgets in a list
budgets = [food_budget, travel_budget, shopping_budget]


# Display budget report
print("\n========== MONTHLY BUDGET REPORT ==========")

for budget in budgets:

    report = manager.get_budget_status(budget)

    print(f"\nCategory: {report['category']}")
    print(f"Budget: Rs. {report['budget']:.2f}")
    print(f"Spent: Rs. {report['spent']:.2f}")
    print(f"Remaining: Rs. {report['remaining']:.2f}")
    print(f"Utilization: {report['utilization']:.2f}%")
    print(f"Status: {report['status']}")
