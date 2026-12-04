age = int(input("enter your age:"))
if age < 18 or age > 60:
    print ("not eligible")
elif age <= 30:
    print("premium = 5000")
elif age <= 45:
    print("premium = 7000")
else:
    print("premium = 10000")
