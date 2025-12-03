class Vault:
    def __init__(self, gold=0, bronze=0, iron=0):
        self.gold = gold
        self.bronze = bronze
        self.iron = iron
    
    def __str__(self):
        return f"{self.gold} Gold, {self.bronze} Bronze, {self.iron} Iron"
    
    def __add__(self, other):
        gold = self.gold + other.gold
        bronze= self.bronze + other.bronze
        iron = self.iron + other.iron
        return Vault(gold, bronze, iron)

Vibes = Vault(100, 50, 20)
print(Vibes)

Tolu = Vault(120, 40, 20)
print(Tolu)

total = Vibes + Tolu
print (total)

