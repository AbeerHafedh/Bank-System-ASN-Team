class Withdraw:
    def __init__(self, user):
        self.user = user

    def do_withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.user.balance:
            print("Not enough balance")
        else:
            self.user.balance -= amount
            print(f"Withdrawn {amount} from {self.user.username}'s account")
            print(f"Current balance: {self.user.balance}")
