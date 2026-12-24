# كورس 01 · درس 07 · مين يقدر يغيّر الداتا؟
# C01 · L07 · who can change the data? · Python 3.13 · 2026
class Branch:
    def __init__(self, sugar_kg):
        self.__sugar_kg = sugar_kg

    def sell(self, kg):
        if kg > self.__sugar_kg:
            print("not enough sugar")
        else:
            self.__sugar_kg = self.__sugar_kg - kg

    def sugar_left(self):
        return self.__sugar_kg

dokki = Branch(20)
dokki.sell(5)
print(dokki.sugar_left())
dokki.sell(30)
print(dokki.sugar_left())
maadi = Branch(12)
print(maadi.sugar_left())
dokki.__sugar_kg = 0
print(dokki.sugar_left())
dokki._Branch__sugar_kg = 0
print(dokki.sugar_left())
