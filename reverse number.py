n = int(input("Integer enter: "))
rev = 0
temp = abs(n)
while temp > 0:
    rev = rev * 10 + (temp % 10)
    temp //= 10
print("Reversed:", -rev if n < 0 else rev)
