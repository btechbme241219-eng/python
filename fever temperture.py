temp_c = float(input("Body temperature (°C): "))
temp_f = (temp_c * 9 / 5) + 32

print(f"Temperature: {temp_c:.1f}°C ({temp_f:.1f}°F)")
if temp_c >= 38.0:
    print("Status: Fever range (38.0°C or higher)")
elif temp_c >= 37.5:
    print("Status: Slightly elevated (37.5°C - 37.9°C)")
else:
    print("Status: Normal range")
