weight_kg = float(input("Weight (kg): "))
water_ml = weight_kg * 35
water_liters = water_ml / 1000
print(f"Approximate daily water target: {water_liters:.2f} L ({water_ml:.0f} ml)")
