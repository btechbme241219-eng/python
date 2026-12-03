unit = int(input("enter electricity unit :"))
if unit <= 100:
    bill = unit * 2
elif unit <= 200:
     bill = 100 * 2 + (unit - 100)* 3
elif unit <= 300:
     bill = 100 * 2 +100 * 3 +(unit - 200 ) *5
else:
    bill =100 * 2 + 100 *3 + 100 *5 + (unit - 201-300) *7
print("electricity bill amount:rs.",bill)
           
