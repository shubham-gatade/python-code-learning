class Account:

    def __init__(self, name, balance, min_balance):
        self.name = name
        self.balance = balance
        self.min_balance = min_balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance - amount >= self.min_balance:
            self.balance -= amount
        else:
            print("Sorry, Insufficient Funds")

    def printStatement(self):
        print("Account Balance:", self.balance)


class Current(Account):

    def __init__(self, name, balance):
        super().__init__(name, balance, min_balance=-1000)

    def __str__(self):
        return "{}'s Current Account with Balance :{}".format(self.name, self.balance)


class Savings(Account):

    def __init__(self, name, balance):
        super().__init__(name, balance, min_balance=0)

    def __str__(self):
        return "{}'s Savings Account with Balance :{}".format(self.name, self.balance)


c = Savings("Durga", 10000)

print(c)  # Durga's Savings Account with Balance :10000

c.deposit(5000)  # Balance = 15000

c.printStatement()  # Account Balance: 15000

c.withdraw(16000)  # Sorry, Insufficient Funds

c.withdraw(15000)  # Balance = 0

print(c)  # Durga's Savings Account with Balance :0


c2 = Current("Ravi", 20000)

c2.deposit(6000)  # Balance = 26000

print(c2)  # Ravi's Current Account with Balance :26000

c2.withdraw(27000)  # Balance = -1000

print(c2)  # Ravi's Current Account with Balance :-1000
