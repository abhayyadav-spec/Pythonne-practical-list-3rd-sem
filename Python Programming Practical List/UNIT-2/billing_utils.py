# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 2 | Question: 2.1 | Helper module: billing_utils.py

def calculate_discount(subtotal):
    if subtotal >= 5000:
        return subtotal * 0.20
    if subtotal >= 2000:
        return subtotal * 0.10
    if subtotal >= 1000:
        return subtotal * 0.05
    return 0.0

def calculate_gst(taxable_amount, rate=18):
    return taxable_amount * rate / 100

def create_invoice(cart, inventory):
    subtotal = sum(inventory[code]["price"] * qty for code, qty in cart.items())
    discount = calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = calculate_gst(taxable)
    total = taxable + gst
    print("\n========== INVOICE ==========")
    for code, qty in cart.items():
        item = inventory[code]
        print(f'{item["name"]:<15} x {qty:<3} = Rs. {item["price"] * qty:.2f}')
    print(f"Subtotal: Rs. {subtotal:.2f}")
    print(f"Discount: Rs. {discount:.2f}")
    print(f"GST (18%): Rs. {gst:.2f}")
    print(f"Grand total: Rs. {total:.2f}")
    return total
