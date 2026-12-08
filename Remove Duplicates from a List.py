items = input("Items (space gap enter): ").split()
unique_items = list(dict.fromkeys(items))
print("Unique items:", unique_items)
