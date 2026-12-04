level = int(input("enter water level:"))
if level == 0:
    print("empty tank")
elif level <= 25:
    print("low water")
elif level <= 75:
    print("medium water")
elif level < 100:
    print("high water")
else:
    print("tank full")
