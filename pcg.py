stock = {
    "Paracetamol 500mg": 120,
    "Amoxicillin 250mg": 18,
    "Cetirizine 10mg": 45,
    "ORS Sachet": 10
}
reorder_level = 25

for medicine, qty in stock.items():
    if qty < reorder_level:
        print(f"LOW STOCK: {medicine} ({qty} left)")
    else:
        print(f"OK: {medicine} ({qty} left)")
