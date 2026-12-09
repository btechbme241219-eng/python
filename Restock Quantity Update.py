inventory = {"Ibuprofen 400mg": 60, "Vitamin C": 30}
med = input("Medicine to restock (Ibuprofen 400mg / Vitamin C): ")
added = int(input("Quantity received: "))

if med in inventory:
    inventory[med] += added
    print(f"Updated {med} stock: {inventory[med]}")
else:
    inventory[med] = added
    print(f"Added new item {med} with stock: {inventory[med]}")
