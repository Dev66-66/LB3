class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        print(f"Current Balance: {self.balance}")

    def deposit(self, amount):
        self.balance += amount
        print(f"New Balance: {self.balance}")
        return self.balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"New Balance: {self.balance}")
            return self.balance

        else:
            print("Error: insufficient funds")
            return None


account1 = BankAccount("Max", 1000)
account1.deposit(100)
account1.withdraw(1101)


