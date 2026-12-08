class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show_balance(self):
        print(f"Balance: {self.balance}")    

account = BankAccount("Tega", 5000)        
account.deposit(3000)
account.show_balance()