
from app.models.savings_goal import SavingsGoal

# Create a savings goal
laptop_goal = SavingsGoal(
    "New Laptop",
    50000,
    20000
)

# Display initial progress
print(laptop_goal.get_details())

# Add more savings
print("\n", laptop_goal.add_savings(10000))

# Display updated progress
print(laptop_goal.get_details())
