from user import User
from Operstions.transfer import transfer
from Operstions.deposit import deposit
from Operstions.withdraw import Withdraw

users = {
    "abeer": User("abeer", "1234", 800),
    "sarah": User("sarah", "4321", 600),
    "nawal": User("nawal", "2413", 400),
}


username = input("Enter username: ").lower()
password = input("Enter password: ")

if username in users :
    if users[username].password == password:
        user = users[username]
    print(f"Login successful! Welcome {user.username},Your Balance is: {user.balance}")

for _ in range(100):  
    print("\nChoose operation:")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Transfer")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        deposit(user, amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        withdraw_action = Withdraw(user)
        withdraw_action.do_withdraw(amount)

    elif choice == "3":
        receiver_name = input("Enter receiver username: ").lower()
        if receiver_name in users:
            amount = float(input("Enter transfer amount: "))
            transfer(user, users[receiver_name], amount)
        else:
            print("Receiver not found")

    elif choice == "4":
        print("Goodbye!")
        break  

    else:
        print("Invalid choice")
