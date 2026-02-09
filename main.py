# Create a class BankAccount with the following:
# - Attributes: account_holder, balance
# - Methods: deposit(amount), withdraw(amount), display_balance()
# Create an object, perform one deposit and one withdrawal, and display the final balance.


class BankAccount:
    # dep = float(input("Enter the amount to be deposited: "))
    def __init__ (self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self, dep):
        self.balance += dep
    def withdraw(self, wd):
        self.balance -= wd
    def display_balance(self):
        print(self.balance)


acc1 = BankAccount("Vrithika", 100)
acc1.deposit(200)
acc1.withdraw(50)
acc1.display_balance()