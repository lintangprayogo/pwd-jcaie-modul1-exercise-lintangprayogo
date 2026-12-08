"""
=========================================
Task 6 - Search Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

Ask the user to enter a category.

Display all matching expenses.

Example:

Input:
Food and Beverage

Output:

Food and Beverage : Rp50000
Food and Beverage : Rp30000

If no expense is found, display:

Expense not found.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

# Write your solution below
categories = ["Food and Beverage", "Transportation", "Payment and Installation", "Entertainment", "Others"]

for i, cat in enumerate(categories, start=1):
    print(f"{i}. {cat}")

try:
    choice = int(input("Pilih category: "))
    amount = int(input("Amount: "))
except ValueError:
    print("Input harus angka.")
else:
    if 1 <= choice <= len(categories):
        category = categories[choice - 1]
        expenses.append({"category": category, "amount": amount})
        print(f"Ditambahkan: {category} : Rp{amount}")
    else:
        print("Invalid category")