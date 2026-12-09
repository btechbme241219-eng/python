systolic = int(input("Systolic BP (top number): "))
diastolic = int(input("Diastolic BP (bottom number): "))

if systolic < 120 and diastolic < 80:
    category = "Normal"
elif systolic < 130 and diastolic < 80:
    category = "Elevated"
elif systolic < 140 or diastolic < 90:
    category = "High BP Stage 1"
else:
    category = "High BP Stage 2"

print(f"Reading: {systolic}/{diastolic} mmHg -> {category}")
