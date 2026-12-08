"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below
data = []
counter = 1
categories = ["Food and Beverage", "Transportation", "Payment and Installation", "Entertainment", "Others"]

while counter <= 5:


    try:
        category = int(input("category : "))
        amount = float(input("amount : "))
    except ValueError:
        print("Amount harus angka, coba lagi.")
        continue  # ulangi tanpa menambah counter
    if 1 <= category <= 5:
     data.append({"category": categories[category-1], "amount": amount})
    else:
       print("category tidak sesuai.")
       continue
    counter += 1

print(data)