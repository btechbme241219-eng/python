prices = {"Bandage": 25.0, "Antiseptic": 80.0, "Thermometer": 190.0}
cart = ["Bandage", "Antiseptic", "Thermometer"]

subtotal = sum(prices.get(item, 0.0) for item in cart)
discount = subtotal * 0.05 if subtotal >= 200 else 0.0
print(f"Subtotal: {subtotal:.2f}")
print(f"Discount: {discount:.2f}")
print(f"Total Payable: {subtotal - discount:.2f}")
