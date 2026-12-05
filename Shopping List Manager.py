def show_list(items):
    print("\nYour Shopping List:")
    for idx, item in enumerate(items, start=1):
        print(f"{idx}. {item}")

shopping_list = []

while True:
    item = input("Add an item (or type 'done' to finish): ").strip()
    if item.lower() == "done":
        break
    if item:
        shopping_list.append(item)

show_list(shopping_list)
