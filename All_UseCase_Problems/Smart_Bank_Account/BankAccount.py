class InSufficientBalanceException(Exception):
    pass


class BankAccount:
    balance = 0

    def __init__(self, balance):
        self.balance = balance

    def __str__(self):
        print(f" Balance : ${self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InSufficientBalanceException(f" Amount : ${amount} is greater Than Balance : ${self.balance}")
        else:
            self.balance -= amount
            print(f" Amount WithDrawn : ${amount} After WithDraw : Balance : ${self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f" Amount Deposited Successfully !! ")
            print(f" Amount : ${amount} After Deposit : ${self.balance}")
        else:
            print(f" Entered Amount ${amount} is In Valid Please Enter Valid Amount !")

    def ViewBalance(self):
        print(f" Balance : ${self.balance}")
