def transfer(sender, receiver, amount):
    if sender.username == receiver.username:
        print("You cannot transfer to yourself")
    elif amount <= 0:
        print("Invalid transfer")
    elif amount > sender.balance:
        print("Not enough balance")
    else:
        sender.balance -= amount
        receiver.balance += amount
        print(f"Transfer successful! {amount} transferred from {sender.username} to {receiver.username}")
        print(f"{sender.username}'s balance: {sender.balance}")
        print(f"{receiver.username}'s balance: {receiver.balance}")
