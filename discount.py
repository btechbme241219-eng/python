bill = float(input("Bill amount: "))
discount = 0.10 * bill if bill >= 1000 else 0
print(f"Final amount: {bill - discount:.2f}")
