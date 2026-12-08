"""
=========================================
Task 8 - Save Expenses to File
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Save all expenses into the following file:

data/expenses.txt

One expense per line.

Example file content:

Food and Beverage,50000
Transportation,20000
Entertainment,100000

After saving the data, display:

Expenses successfully saved.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

def write_item():
    items = []
    x = 1
    while x!=0:
        print("Nama Barang :")
        item_name = input()
        print("Harga Barang :")
        price = int(input())
        print("Qty Barang :")
        qty = int(input())
        total = price * qty
        items.append(f"{item_name},{qty},{total}")

        print("enter 0 to exit :")
        x = input()
        if x == "0":
            break

    file = open("invoice.txt", "w")
    for item in items:
        file.write(item + "\n")
    file.close()
    return

def read_item(discoun_rate:float):
    file = open("invoice.txt", "r")      
    for line in file:                    
        line = line.strip()              
        data = line.split(",")          
        total = int(data[2])
        name = data[0]
        discount_amount= (total * discoun_rate) / 100
        final_total = total - discount_amount           
        print(f"name:{name}\n total:{total}\n discount: {discount_amount}\n final : {final_total}")
    file.close()   
    return  


write_item()
read_item(10)