from decimal import Decimal
from datetime import datetime
from app.models.account import Account
from app.models.transaction import Income,Expense
from app.models.budget import Budget



class  TransactionManager:

        def __init__(self,account):

                # edge case
                if not isinstance(account,Account):
                        raise TypeError("TransactionManager requires an Account object")

                self.account = account


        def add_transaction(self,transaction):

                # Polymorphism
                # edge case
                if isinstance(transaction,Income):
                        return self.account.add_income(transaction)

                elif isinstance(transaction,Expense):
                        return self.account.add_expense(transaction)
                else:
                        raise TypeError("Unsupported transaction type")


        def get_all_transactions(self):
                return self.account.transactions


        def calculate_total_income(self):

                total_income = Decimal("0.00")


                for transaction in self.get_all_transactions():
                        if isinstance(transaction,Income):
                                total_income += transaction.amount

                return total_income


        def calculate_total_expenses(self):

                total_expenses = Decimal("0.00")

                for transaction in self.get_all_transactions():
                    if isinstance(transaction,Expense):    
                        total_expenses += transaction.amount 

                return total_expenses


        def calculate_net_cash_flow(self):

               return (self.calculate_total_income() - self.calculate_total_expenses())




        
        def filter_expenses_by_category(self, category_name):

                matching_expenses = []

                for transaction in self.get_all_transactions():

                        if isinstance(transaction, Expense):

                                if transaction.category.name.lower() == category_name.lower():
                                        matching_expenses.append(transaction)

                return matching_expenses

        def calculate_category_expense(self, category_name):

                total = Decimal("0.00")

                expenses = self.filter_expenses_by_category(category_name)

                for expense in expenses:
                        total += expense.amount

                return total
                


        def filter_transactions_by_month(self,month,year):

                if not 1<=month <=12:
                        raise ValueError("Month must be between 1 and 12")

                if year < 1:
                        raise ValueError("Ivalid Year")

                matching_transactions = []


                for transaction in self.get_all_transactions():
                        transaction_date = transaction.transaction_date


                        if (transaction_date.month == month and transaction_date.year == year):
                                matching_transactions.append(transaction)

                return matching_transactions
        

        def calculate_monthly_income(self,month,year):
                total_income = Decimal("0.00")


                transactions = self.filter_transactions_by_month(month,year)

                for transaction in transactions:

                        if isinstance(transaction,Income):
                                total_income +=transaction.amount

                return total_income


        def calculate_monthly_expenses(self,month,year):

                total_expenses = Decimal("0.00")

                transactions = self.filter_transactions_by_month(month,year)

                for transaction in transactions:

                        if isinstance(transaction,Expense):
                                total_expenses += transaction.amount

                return total_expenses
                                        


        def calculate_category_expense_for_month(self,category_name,month,year):

                total = Decimal("0.00")

                transactions = self.filter_transactions_by_month(month,year)

                for transaction in transactions:

                        if isinstance in transactions:

                                if isinstance(transaction,Expense):
                                        if transaction.category.name.lower() == category_name.lower():
                                                total +=transaction.amount

                return total



        def get_budget_status(self,budget):

                if not isinstance(budget,Budget):
                        raise TypeError("Expected a Budget object")

                spent = self.calculate_category_expense_for_month(budget.category.name,budget.month,budget.year)

                remaining = budget.amount - spent

                utilization = (spent/budget.amount)*Decimal("100")


                if spent > budget.amount:
                        status = "EXCEEDED"
                elif spent == budget.amount:
                        status = "FULL USED"
                else:
                        status = "WITHIN BUDGET"


                return {
                        "category":budget.category.name,
                        "budget":budget.amount,
                        "spent":spent,
                        "remaining":remaining,
                        "utilization":utilization,
                        "status":status
                }                                                        
        















        def display_summary(self):

               print("\n ======================== FINANCIAL SUMMARY ==============================")

               print(f"Account Owner :{self.account.owner}")
               print(f"Current Balance :Rs.{self.account.balance:.2f}")
               print(f"Total Income :RS{self.calculate_total_income():.2f}")
               print(f"Total Expenses :Rs. {self.calculate_total_expenses():.2f}")
               print(f"Net Cash Flow : Rs. {self.calculate_net_cash_flow():.2f}")

               print("=============================================================================")
