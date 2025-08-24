from db import get_connection
from menu import menu

def take_order():
    order = []
    while True:
        item = input("Enter item name (or 'done' to finish): ").title()
        if item.lower() == "done":
            break
        if item not in menu:
            print("Item not in menu, please choose again.")
            continue
        qty = int(input(f"Enter quantity for {item}: "))
        price = menu[item]
        total = price * qty
        order.append((item, qty, price, total))
    return order

def save_order(order):
    conn = get_connection()
    cursor = conn.cursor()
    for item, qty, price, total in order:
        cursor.execute("INSERT INTO sales (item, qty, price, total) VALUES (?, ?, ?, ?)", 
                       (item, qty, price, total))
    conn.commit()
    conn.close()

def print_bill(order):
    print("\n--- BILL ---")
    total_amount = 0
    for item, qty, price, total in order:
        print(f"{item} x{qty} = ₹{total}")
        total_amount += total
    print(f"\nTotal Bill = ₹{total_amount}")
    return total_amount
