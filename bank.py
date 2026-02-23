class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance   # Private variable

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount("Krithika", 10000)
acc.deposit(2000)
print("Balance:", acc.get_balance())