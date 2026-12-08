base = float(input("Base: "))
height = float(input("Height: "))
print("Area:", 0.5 * base * height)
a = int(input("Dividend: "))
b = int(input("Divisor: "))
print("Floor quotient:", a // b)
print("Remainder:", a % b)nums = [float(x) for x in input("Numbers (space vittu kudu): ").split()]
print("Average:", sum(nums) / len(nums))
