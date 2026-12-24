# كورس 01 · درس 07 · الـ class من جوّه
# C01 · L07 · inside a class · Python 3.13 · 2026
class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def get_balance(self):
        return self.balance

acc = Account(100)
acc.deposit(50)
print(acc.get_balance())
