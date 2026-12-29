              
from decimal import Decimal,InvalidOperation
from datetime import datetime


from app.models.category import Category

# Parent Class
class Transaction:

       def __init__(self,amount,description,transaction_date=None):

              # Validate amount

              try:
                     amount = Decimal(str(amount))
              except(InvalidOperation,ValueError):
                     raise ValueError("Amount must be a valid number") 

              if not amount.is_finite() or amount <=0:
                     raise ValueError("Amount must be greater than zero")


              # validate description
              if not isinstance(description,str) or not description.strip():
                     raise ValueError("Description cannot be empty")


              # store transaction date
              if transaction_date is None:
                     transaction_date = datetime.now()


              if not isinstance(transaction_date,datetime):
                     raise TypeError("Transaction date must be a datetime object")

              self.amount =amount
              self.description = description.strip()
              self.transaction_date = transaction_date


              def get_details(self):
                     return (
                            f"{self.description}: RS.{self.amount:.2f}"
                            f"Date: {self.transaction_date.strftime('%d-%m-%Y')}"
                     )              



# child class

class Income(Transaction):

       def __init__(self,amount,description,source,transaction_date=None):

              super().__init__(amount,description,transaction_date)
              self.source = source


       # Method Overriding
       def get_details(self): 

              return (
                     f"Income | {self.source}"
                     f"{self.description} | Rs.{self.amount:.2f}"
                     f"| Date: {self.transaction_date.strftime('%d-%m-%Y')}"
              )


# child class
class Expense(Transaction):


       def __init__(self, amount, description,category, transaction_date=None):
              super().__init__(amount, description, transaction_date)

              if not isinstance(category,Category):
                     raise TypeError("Category must be a Category object")


              if category.category_type !="EXPENSE":
                     raise ValueError("Expense requires an EXPENSE category")


              self.category = category


       #Method overriding
       def get_details(self):
                
                return (
                f"Expense | {self.category.name} | "
                f"{self.description} | Rs. {self.amount:.2f} "
                f"| Date: {self.transaction_date.strftime('%d-%m-%Y')}"
                )             
