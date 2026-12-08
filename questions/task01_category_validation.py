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
print(f"\nplease input category")
print(f"1.Food and Beverage\n2.Transportation\n3.Payment and Installation\n4.Entertainment\n5.Others")
print("input:")
try:
    category = int(input())
    if 1 <= category <= 5:
        print("Category accepted")
    else:
        print("Invalid category")
except ValueError:
    print("Invalid category")