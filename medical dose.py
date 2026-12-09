weight_kg = float(input("Patient weight (kg): "))
mg_per_kg = float(input("Dose per kg (mg/kg): "))

total_dose_mg = weight_kg * mg_per_kg
print(f"Calculated total dose: {total_dose_mg:.1f} mg")
