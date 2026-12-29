
from datetime import datetime

from app.models.account import Account
from app.models.transaction import Income, Expense
from app.models.category import Category
from app.services.transaction_manager import TransactionManager


# Create account and manager
account = Account("Ajit")
manager = TransactionManager(account)


# Create categories
food_category = Category("Food", "EXPENSE")
travel_category = Category("Travel", "EXPENSE")


# Create income transactions
salary_dec = Income(
    30000,
    "December Salary",
    "Company Salary",
    datetime(2026, 12, 1)
)

salary_jan = Income(
    35000,
    "January Salary",
    "Company Salary",
    datetime(2027, 1, 1)
)


# Create expense transactions
food_dec = Expense(
    3000,
    "December Food",
    food_category,
    datetime(2026, 12, 5)
)

travel_dec = Expense(
    2000,
    "December Travel",
    travel_category,
    datetime(2026, 12, 10)
)

food_jan = Expense(
    4000,
    "January Food",
    food_category,
    datetime(2027, 1, 5)
)


# Add transactions
manager.add_transaction(salary_dec)
manager.add_transaction(salary_jan)

manager.add_transaction(food_dec)
manager.add_transaction(travel_dec)
manager.add_transaction(food_jan)


# Display December report
month = 1
year = 2027

print("\n========== DECEMBER FINANCIAL REPORT ==========")

transactions = manager.filter_transactions_by_month(month, year)

for transaction in transactions:
    print(transaction.get_details())


print("\nMonthly Income:",
      manager.calculate_monthly_income(month, year))

print("Monthly Expenses:",
      manager.calculate_monthly_expenses(month, year))

print(
    "Net Cash Flow:",
    manager.calculate_monthly_income(month, year)
    - manager.calculate_monthly_expenses(month, year)
)
