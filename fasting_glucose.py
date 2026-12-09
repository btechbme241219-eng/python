fasting_glucose = float(input("Enter fasting blood glucose (mg/dL): "))

if fasting_glucose < 70:
    status = "Low (below 70 mg/dL)"
elif fasting_glucose <= 99:
    status = "Normal reference range (70-99 mg/dL)"
elif fasting_glucose <= 125:
    status = "Prediabetes range (100-125 mg/dL)"
else:
    status = "High / Diabetes range (126 mg/dL or higher)"

print("Result:", status)
