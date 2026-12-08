"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
def show_expense():
    print("No\tCategory\tAmount")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}\t{expense['category']}\t\t{expense['amount']}")
    return

def caluculate_total(): 
    total = 0 
    for expense in expenses:
        total += expense['amount']
        print(f"Total Expense: Rp{total}")      
    return

def highest():
    max = -99999999999 
    index = -1
    for i, expense in enumerate(expenses, start=0):
        if(max<expense['amount']):
            index = i

    if(index>0):
        expense=expenses[index]
        print(f"Highest Expense\nCategory : {expense['category']}\nAmount" )

show_expense()
caluculate_total()
highest()        