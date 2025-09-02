def deposit(user, amount):
    if amount > 0:
        user.balance += amount
        print(f"Deposited {amount} successfully. Your balance now: {user.balance}")
    else:
        print("Invalid amount")
