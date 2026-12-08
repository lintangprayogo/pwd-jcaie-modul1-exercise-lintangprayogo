"""
=========================================
Task 5 - Highest Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Find the expense with the highest amount.

Expected output:

Highest Expense

Category : Entertainment
Amount   : Rp100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
# Write your solution below
max = -99999999999 
index = -1
for i, expense in enumerate(expenses, start=0):
    if(max<expense['amount']):
        index = i

if(index>0):
    expense=expenses[index]
    print(f"Highest Expense\nCategory : {expense['category']}\nAmount   : Rp{expense['amount']}")