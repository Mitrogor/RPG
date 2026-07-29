from myClasses  import  Paladin, Monster
from battle import  battle



hero = Paladin("Soodre", 100, 10)
monster = Monster('Ghost', 70, 20)

print(hero)
print(monster)

if __name__ == "__main__":
    battle(hero, monster)