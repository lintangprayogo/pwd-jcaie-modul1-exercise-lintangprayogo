"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below
CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

print("\nPlease choose a category:")
for number, name in enumerate(CATEGORIES, start=1):
    print(f"{number}. {name}")

while True:
    try:
        category = int(input("Input: "))
    except ValueError:
        print("Invalid category! Please enter a number.")
        continue

    if 1 <= category <= len(CATEGORIES):
        print("Category accepted.")
        print(f"You chose: {CATEGORIES[category - 1]}")
        break

    print("Invalid category!")
