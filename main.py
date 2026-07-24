from myClasses  import  Archer, Monster
from battle import  battle



hero = Archer("Soodre", 100, 15)
monster = Monster('Spider', 70, 20)

print(hero)
print(monster)

battle(hero, monster)