# كورس 01 · درس 07 · الاتنين underscore والوراثة
# C01 · L07 · two underscores and inheritance (name mangling) · Python 3.13 · 2026
class Account:
    def __init__(self):
        self.__balance = 100

class SavingsAccount(Account):
    def __init__(self):
        super().__init__()
        self.__balance = 5

print(vars(SavingsAccount()))

s = SavingsAccount()
print(s._Account__balance)
