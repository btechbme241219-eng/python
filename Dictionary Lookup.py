phonebook = {
    "arun": "9876543210",
    "divya": "9123456780",
    "meena": "9988776655"
}
name = input("Search name (arun/divya/meena): ").lower()
print("Number:", phonebook.get(name, "Not found"))
