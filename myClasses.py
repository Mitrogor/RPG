import  random
import time
class Character:
    def __init__(self, name, health, damage):
        self.name = name            # Имя персонажи
        self.health = health       # Текщее здоровье
        self.max_health = health   # Запомним максимум
        self.damage = damage        # Урон за атаку

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
        print(f"💥{self.name} получил {amount} урона, осталось {self.health} HP")

    def attack(self, target):
        if self.is_alive:
            print(f"⚔️{self.name} атакует {target.name}!")
            target.take_damage(self.damage)

    def is_alive(self):
        return self.health > 0

    def __str__(self):
        return f"{self.name} (HP: {self.health}, Dmg: {self.damage})"




class Hero(Character):
    def heal(self, ability, heal_amount):
        self.health += heal_amount
        # Не даем вылечиться выше максимума!
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"✨ {self.name} применил {ability} и восстановил {heal_amount} HP. Теперь здоровья: {self.health}")


class Monster(Character):
    def attack(self, target):
        if random.random() < 0.3:
            combo_strikes = 2
            print(f"⚔️ {self.name} Ловким движением наносит двойной удар!!")
            for _ in range(combo_strikes):
                super().attack(target)
        else:
            super().attack(target)


class Warrior(Hero):
    def attack(self, target):
        # 20% шанс нанести критический урон (х2)
        if random.random() < 0.2:
            crit_damage = self.damage * 2
            print(f"⚔️ {self.name} делает ЯРОСТНЫЙ ВЫПАД! (Крит x2)")
            target.take_damage(crit_damage)
        else:
            super().attack(target)


class Mage(Hero):
    def attack(self, target):
        # Магия игнорирует обычную защиту (в будущем), и выглядит эпично
        print(f"🔥 {self.name} кастует Огненный Шар в {target.name}!")
        target.take_damage(self.damage + 5)  # Маг бьет чуть больнее базового урона


class Archer(Hero):
    def attack(self, target):
        # 20% шанс промахнуться.
        print(f"🏹 {self.name} Выпускат стрелу...")
        if random.random() <= 0.2:
            mist_damage = 0
            print(f"🏹 {self.name} Но промахивается!")
            target.take_damage(mist_damage)
        else:
            print(f"🏹 {self.name} Стрела попадает точно в цель!")
            target.take_damage(self.damage)
