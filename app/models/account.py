
from app.models.transaction import Income, Expense
from app.core.validators import validate_string, validate_decimal


class Account:
    def __init__(self, owner, initial_balance=0):

        # Validate account owner
        self.owner = validate_string(owner, "Account owner")

        # Validate initial balance (zero is allowed)
        self.__balance = validate_decimal(
            initial_balance,
            "Initial balance",
            allow_zero=True
        )

        # Store account transactions
        self.__transactions = []

    @property
    def balance(self):
        return self.__balance

    @property
    def transactions(self):
        return tuple(self.__transactions)

    def deposit(self, amount):

        amount = validate_decimal(amount, "Deposit amount")

        self.__balance += amount

        return f"Deposit successful. Balance: Rs. {self.__balance:.2f}"

    def withdraw(self, amount):

        amount = validate_decimal(amount, "Withdrawal amount")

        if amount > self.__balance:
            raise ValueError("Insufficient account balance")

        self.__balance -= amount

        return f"Withdrawal successful. Balance: Rs. {self.__balance:.2f}"

    def add_income(self, income):

        if not isinstance(income, Income):
            raise TypeError("Expected an Income object")

        self.deposit(income.amount)
        self.__transactions.append(income)

        return f"Income added: {income.get_details()}"

    def add_expense(self, expense):

        if not isinstance(expense, Expense):
            raise TypeError("Expected an Expense object")

        self.withdraw(expense.amount)
        self.__transactions.append(expense)

        return f"Expense added: {expense.get_details()}"

    def get_transaction_history(self):

        for transaction in self.__transactions:
            print(transaction.get_details())
