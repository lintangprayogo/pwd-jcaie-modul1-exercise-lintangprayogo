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

while counter <= 5:
    category = input("category : ")

    try:
        amount = float(input("amount : "))
    except ValueError:
        print("Amount harus angka, coba lagi.")
        continue  # ulangi tanpa menambah counter

    data.append({"category": category, "amount": amount})
    counter += 1

print(data)