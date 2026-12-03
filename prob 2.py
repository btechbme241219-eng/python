amount=float(input("enter purchase amount:"))
if amount> 10000:
    discount = amount * 20/100
elif amount >= 5000:
    discount =amount *10/100
elif amount >=2000:
    discount =amount *5/100
else:
    discount = 0
final_bill = amount - discount
print("purchase amount:",amount)
print("dicount amount:",discount)
print("final bill:",final_bill)
