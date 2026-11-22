from app.models.account import Account
from app.models.transaction import Income,Expense
from app.services.transaction_manager import TransactionManager


# current account
account = Account("Ajit")

# Create transaction manager
manager = TransactionManager(account)

# Create income transactions

salary = Income(30000,"Monthly Salary","Company Salary")

freelance = Income(5000,"Freelance Project","Freelancing")

# Create expense transactions

food = Expense(3000,"Monthly Expenses","Food")
travel = Expense(2000,"Travel Expenses","Transportation")
shopping = Expense(1500,"Shopping","Personal")


# Add all transactions through the manager
manager.add_transaction(salary)
manager.add_transaction(freelance)


manager.add_transaction(food)
manager.add_transaction(travel)
manager.add_transaction(shopping)

# Display transaction history
print("\n========== TRANSACTION HISTORY ==========")

for transaction in manager.get_all_transactions():
    print(transaction.get_details())


# Display financial summary
manager.display_summary()


