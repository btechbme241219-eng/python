vitals = {
    "name": input("Patient name: "),
    "age": int(input("Age: ")),
    "heart_rate_bpm": int(input("Heart rate (bpm): ")),
    "spo2_percent": int(input("SpO2 (%): "))
}

print("\n--- Vitals Summary ---")
for key, val in vitals.items():
    print(f"{key}: {val}")
