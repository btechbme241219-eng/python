tabs_per_day = int(input("Daily tablets count: "))
days = int(input("Number of days: "))

total_tablets = tabs_per_day * days
print(f"Total tablets needed: {total_tablets}")
start_hour = int(input("First dose hour (0-23): "))
interval_hours = int(input("Gap between doses (hours): "))
doses_per_day = int(input("Doses per day: "))

print("Today's reminder schedule:")
for i in range(doses_per_day):
    hour = (start_hour + i * interval_hours) % 24
    print(f"Dose {i + 1}: {hour:02d}:00")volume_ml = float(input("Total fluid volume (ml): "))
hours = float(input("Infusion time (hours): "))
drop_factor = float(input("Drop factor (drops/ml, e.g., 20): "))

minutes = hours * 60
drops_per_min = (volume_ml * drop_factor) / minutes if minutes > 0 else 0
print(f"Drip rate: {drops_per_min:.1f} drops/min")
