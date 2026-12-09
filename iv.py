volume_ml = float(input("Total fluid volume (ml): "))
hours = float(input("Infusion time (hours): "))
drop_factor = float(input("Drop factor (drops/ml, e.g., 20): "))

minutes = hours * 60
drops_per_min = (volume_ml * drop_factor) / minutes if minutes > 0 else 0
print(f"Drip rate: {drops_per_min:.1f} drops/min")
