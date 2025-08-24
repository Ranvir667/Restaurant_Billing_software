# main.py
# Restaurant Billing System - Phase 2

from database import init_db, save_order, fetch_sales
from menu import MENU

def show_menu():
    print("\n--- Menu ---")
    for item, price in MENU.items():
        print(f"{item}: ₹{price}")
    print("-------------")

def take_order():
    show_menu()
    item = input("\nEnter item name: ").title()  # makes "pizza" → "Pizza"
    
    if item not in MENU:
        print("❌ Item not available!")
        return
    
    try:
        qty = int(input("Enter quantity: "))
        if qty <= 0:
            print("❌ Quantity must be positive!")
            return
    except ValueError:
        print("❌ Invalid quantity!")
        return

    price = MENU[item]
    total = price * qty
    save_order(item, qty, price, total)
    print(f"✅ {qty} x {item} added! Total = ₹{total}")

def generate_sales_report():
    sales = fetch_sales()
    if not sales:
        print("\n📊 No sales yet.")
        return

    print("\n--- Sales Report ---")
    for sale in sales:
        print(f"ID: {sale[0]}, Item: {sale[1]}, Qty: {sale[2]}, Price: ₹{sale[3]}, Total: ₹{sale[4]}")
    print("--------------------")

def main():
    init_db()
    while True:
        print("\n--- Restaurant Billing System ---")
        print("1. Show Menu")
        print("2. Take Order")
        print("3. Generate Sales Report")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_menu()
        elif choice == "2":
            take_order()
        elif choice == "3":
            generate_sales_report()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()



