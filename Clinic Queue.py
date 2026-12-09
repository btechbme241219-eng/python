queue = []

while True:
    action = input("Type 'add <token>', 'next', or 'exit': ").strip().lower()
    if action.startswith("add "):
        token = action.split(" ", 1)[1]
        queue.append(token)
        print(f"Token {token} added. Waiting: {queue}")
    elif action == "next":
        if queue:
            called = queue.pop(0)
            print(f"Now serving token: {called} | Remaining: {queue}")
        else:
            print("No patients in queue.")
    elif action == "exit":
        break
    else:
        print("Invalid command.")
