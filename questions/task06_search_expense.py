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
categories = ["Food and Beverage", "Transportation", "Payment and Installment", "Entertainment", "Others"]


def format_rupiah(amount):
    return f"Rp{amount:,}".replace(",", ".")


def search_expenses(expenses, category):
    """Kembalikan list pengeluaran yang kategorinya sama dengan `category`."""
    return [e for e in expenses if e["category"] == category]


def search_menu():
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")

    try:
        choice = int(input("Cari category: "))
    except ValueError:
        print("Input harus angka.")
        return

    if not 1 <= choice <= len(categories):
        print("Invalid category")
        return

    category = categories[choice - 1]
    results = search_expenses(expenses, category)

    if not results:
        print(f"Tidak ada pengeluaran untuk {category}.")
        return

    print(f"\nHasil pencarian: {category}")
    for i, e in enumerate(results, start=1):
        print(f"{i}. {format_rupiah(e['amount'])}")
    total = sum(e["amount"] for e in results)
    print(f"Total: {format_rupiah(total)}")


search_menu()