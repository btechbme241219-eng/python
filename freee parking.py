hours = int(input("Enter parking hours: "))

if hours <= 2:
    fee = hours * 30
elif hours <= 5:
    fee = 60 + (hours - 2) * 50
else:
    fee = 210 + (hours - 5) * 10

print("Total Parking Fee:", fee)
