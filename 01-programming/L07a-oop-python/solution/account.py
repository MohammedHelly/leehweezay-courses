# كورس 01 · درس 07 · حل التمرين: رصيد بـ اتنين underscore و method للسحب
# C01 · L07 · exercise solution · Python 3.13 · 2026
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance = self.__balance + amount

    def withdraw(self, amount):
        if amount > self.__balance:
            print("not enough balance")
        else:
            self.__balance = self.__balance - amount

    def get_balance(self):
        return self.__balance

acc = Account(100)
acc.withdraw(30)
acc.withdraw(500)
print(acc.get_balance())
