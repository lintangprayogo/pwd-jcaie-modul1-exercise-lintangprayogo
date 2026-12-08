"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

# Write your solution below
import os

CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

FILE_PATH = "data/expenses.txt"


def add_expense(expenses):
    # Ulangi input kategori sampai valid
    while True:
        category = input("Category: ").strip()

        matched = None
        for c in CATEGORIES:
            if category.lower() == c.lower():
                matched = c
                break

        if matched is not None:
            break

        print("Kategori tidak valid. Pilihan:")
        for c in CATEGORIES:
            print(f"- {c}")

    # Ulangi input amount saja sampai valid
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                break
            print("Amount harus lebih dari 0.")
        except ValueError:
            print("Amount harus angka, coba lagi.")

    expenses.append({"category": matched, "amount": amount})
    print("Expense added successfully!")


def show_expenses(expenses):
    if not expenses:
        print("Belum ada expense.")
        return

    print(f"{'No':<4}{'Category':<28}{'Amount':>14}")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i:<4}{expense['category']:<28}{'Rp' + format(expense['amount'], ',.0f'):>14}")


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print(f"Total Expense: Rp{total:,.0f}")
    return total


def search_expense(expenses):
    keyword = input("Search category: ").strip().lower()
    found = False

    for i, expense in enumerate(expenses, start=1):
        if keyword in expense["category"].lower():
            print(f"{i}. {expense['category']} - Rp{expense['amount']:,.0f}")
            found = True

    if not found:
        print("Expense tidak ditemukan.")


def save_expenses(expenses):
    os.makedirs("data", exist_ok=True)  # buat folder data jika belum ada
    with open(FILE_PATH, "w") as file:
        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']}\n")
    print("Expenses successfully saved.")


def main():
    expenses = []

    while True:
        print("\n========== Expense Tracker ==========\n")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expense")
        print("4. Search Expense")
        print("5. Save Expenses")
        print("6. Exit")

        choice = input("\nChoose: ").strip()
        print()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            calculate_total(expenses)
        elif choice == "4":
            search_expense(expenses)
        elif choice == "5":
            save_expenses(expenses)
        elif choice == "6":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid, pilih 1-6.")


if __name__ == "__main__":
    main()