class User:
    def __init__(self, username, password, balance=0):
        self.username = username
        self.password = password
        self.balance = balance

    def __str__(self):
        return f"User({self.username}, Balance: {self.balance})"
