# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System

import datetime
import math
from billing_utils import create_invoice

inventory = {
    "P101": {"name": "Laptop", "price": 45000.0, "stock": 5, "category": "Electronics"},
    "P102": {"name": "Mouse", "price": 500.0, "stock": 20, "category": "Electronics"},
    "P103": {"name": "Keyboard", "price": 1000.0, "stock": 15, "category": "Electronics"},
    "P104": {"name": "Notebook", "price": 100.0, "stock": 50, "category": "Stationery"},
    "P105": {"name": "Pen", "price": 20.0, "stock": 100, "category": "Stationery"},
}
cart = {}
purchased_categories = set()
promotion_categories = {"Electronics", "Fashion"}

while True:
    print("\n1.View inventory  2.Add to cart  3.View cart")
    print("4.Check promotion  5.Generate invoice  6.Exit")
    try:
        choice = int(input("Choice: "))
    except ValueError:
        print("Enter a number.")
        continue

    if choice == 1:
        for code, item in inventory.items():
            print(code, item)
    elif choice == 2:
        code = input("Product code: ").strip().upper()
        if code not in inventory:
            print("Unknown product.")
            continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0 or qty > inventory[code]["stock"]:
                print("Quantity invalid or stock insufficient.")
                continue
            cart[code] = cart.get(code, 0) + qty
            inventory[code]["stock"] -= qty
            purchased_categories.add(inventory[code]["category"])
            print("Added to cart.")
        except ValueError:
            print("Quantity must be an integer.")
    elif choice == 3:
        print("Cart:", cart if cart else "Empty")
    elif choice == 4:
        print("Purchased categories:", purchased_categories)
        print("Promotional categories:", promotion_categories)
        print("Eligible categories:", purchased_categories & promotion_categories)
    elif choice == 5:
        if not cart:
            print("Cart is empty.")
            continue
        print("Invoice timestamp:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        create_invoice(cart, inventory)
        cart.clear()
        purchased_categories.clear()
    elif choice == 6:
        print("Thank you.")
        break
    else:
        print("Invalid choice.")
