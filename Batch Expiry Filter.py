from datetime import date

today = date.today()
batches = [
    ("Cough Syrup", date(2026, 12, 20)),
    ("Eye Drops", date(2027, 6, 15)),
    ("Insulin Vial", date(2026, 12, 28))
]

for name, exp_date in batches:
    days_left = (exp_date - today).days
    if 0 <= days_left <= 30:
        print(f"Expiring soon: {name} in {days_left} days ({exp_date})")
