from datetime import date

expiry_str = input("Expiry date (YYYY-MM-DD): ")
expiry_date = date.fromisoformat(expiry_str)
today = date.today()

days_left = (expiry_date - today).days
if days_left < 0:
    print(f"Expired {abs(days_left)} days ago!")
elif days_left == 0:
    print("Expires today!")
else:
    print(f"Valid. {days_left} days remaining until expiry.")
