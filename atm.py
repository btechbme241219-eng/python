balance = 5000
withdraw = float(input(f"Balance: ₹{balance}. Enter amount to withdraw: "))

if withdraw <= 0:
    print("Invalid amount.")
elif withdraw > balance:
    print("Insufficient balance!")
else:
    balance -= withdraw
    print(f"Please collect cash. Remaining balance: ₹{balance:.2f}")
