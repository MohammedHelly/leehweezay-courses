# كورس 01 · درس 07 · الـ constructor بيشتغل إمتى؟
# C01 · L07 · when does the constructor run? · Python 3.13 · 2026
class Account:
    def __init__(self, balance):
        print("__init__ runs")
        self.balance = balance

first = Account(100)
second = Account(30)
print(first.balance)
print(second.balance)
