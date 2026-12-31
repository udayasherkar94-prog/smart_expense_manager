
from app.models.savings_goal import SavingsGoal

goal = SavingsGoal("New Laptop", 50000, 20000)

print(goal.get_details())

print("\n", goal.add_savings(10000))

print(goal.get_details())
