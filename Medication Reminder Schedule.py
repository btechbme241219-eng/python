start_hour = int(input("First dose hour (0-23): "))
interval_hours = int(input("Gap between doses (hours): "))
doses_per_day = int(input("Doses per day: "))

print("Today's reminder schedule:")
for i in range(doses_per_day):
    hour = (start_hour + i * interval_hours) % 24
    print(f"Dose {i + 1}: {hour:02d}:00")
