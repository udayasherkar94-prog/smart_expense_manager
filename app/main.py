
from app.models.account import Account
from app.models.transaction import Income, Expense
from app.models.category import Category
from app.services.transaction_manager import TransactionManager


# Create account and manager
account = Account("Ajit")
manager = TransactionManager(account)


# Create income
salary = Income(
    30000,
    "Monthly Salary",
    "Company Salary"
)


# Create expense categories
food_category = Category("Food", "EXPENSE")
travel_category = Category("Travel", "EXPENSE")
shopping_category = Category("Shopping", "EXPENSE")


# Create expenses
food = Expense(3000, "Monthly Food", food_category)

food_extra = Expense(1000, "Snacks", food_category)

travel = Expense(2000, "Bus and Train", travel_category)

shopping = Expense(1500, "Clothes", shopping_category)


# Add transactions
manager.add_transaction(salary)

manager.add_transaction(food)
manager.add_transaction(food_extra)
manager.add_transaction(travel)
manager.add_transaction(shopping)


# Display transaction history
print("\n========== TRANSACTION HISTORY ==========")

for transaction in manager.get_all_transactions():
    print(transaction.get_details())


# Display category-wise expenses
print("\n========== CATEGORY-WISE EXPENSES ==========")

categories = ["Food", "Travel", "Shopping"]

for category_name in categories:

    total = manager.calculate_category_expense(category_name)

    print(f"{category_name}: Rs. {total:.2f}")


# Display financial summary
manager.display_summary()
