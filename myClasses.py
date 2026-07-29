import random
from dataclasses import dataclass, field
import time

damage_types = {
    "Phisical": ("Piercing",
                "Slashing",
                "Bludgeoning"),
    "Magical": ("Fire",
                "Water",
                "Ligthing"),
    "l": ("Piercing",
                "Slashing",
                "Bludgeoning") 
}


@dataclass
class Character:
    name: str                   # Имя существа
    health: int                 # Текщее здоровье
    damage: int                 # Урон за атаку
    armor: int = 0              # Текущий уровень брони
    max_health: int | None = None

    def __post_init__(self):
        if self.max_health is None:
            object.__setattr__(self, "max_health", self.health)
    
    def is_alive(self):
            return self.health > 0

    def take_damage(self, damage, damage_type= damage_types["Phisical"]):
        
        if damage_type == "phisical":
            effective_amount = max(0, damage - self.armor)
            self.health -= effective_amount
            if self.health < 0:
                self.health = 0
        else:
            effective_amount = damage
            self.health -= damage
            if self.health < 0:
                self.health = 0
        print(f"💥{self.name} получил {effective_amount} урона, осталось {self.health} HP")

    def attack(self, target):
        if self.is_alive:
            print(f"⚔️ {self.name} бьёт {target.name} на {self.damage} урона.")
            target.take_damage(self.damage)

    

    def __str__(self):
        return f"{self.name} (HP: {self.health}, Dmg: {self.damage})"

@dataclass
class Hero(Character):
    def heal(self, ability, heal_amount):
        self.health += heal_amount
        # Не даем вылечиться выше максимума!
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"✨ {self.name} применил {ability} и восстановил {heal_amount} HP. Теперь здоровья: {self.health}")

@dataclass
class Monster(Character):
    def attack(self, target, damage_type="Piercing"):
        if random.random() < 0.3:
            combo_strike =  self.damage * 2
            self.Vampirism(target, combo_strike, "Necrotic")
            print(f"⚔️ {self.name} Ловким движением наносит двойной удар и наносит {target.name} {combo_strike} урона!!")

            target.take_damage(combo_strike, "Necrotic")
        else:
            self.Vampirism(target, self.damage, damage_type)
            super().attack(target) 

    def Vampirism(self, target, damage, damage_type):
            
            if damage_type == "Necrotic":
                heal_multiplier = 1.2
            elif damage_type == "Necrotic":
                heal_multiplier = 0.5
            else:
                heal_multiplier = 1.0
            vimp_bite = round(damage * 0.1 * heal_multiplier)
            self.health = round(self.health + vimp_bite)
            print(f" {self.name} применяет Вамперизм и вытягивает из {target.name}  {vimp_bite} HP!!")
            target.take_damage(vimp_bite, )

@dataclass
class Warrior(Hero):
    def attack(self, target):
        # 20% шанс нанести критический урон (х2)
        if random.random() < 0.2:
            crit_damage = self.damage * 2
            print(f"⚔️ {self.name} делает ЯРОСТНЫЙ ВЫПАД! (Крит x2)")
            target.take_damage(crit_damage)
        else:
            super().attack(target)

@dataclass
class Mage(Hero):
    def __init__(self, name, health, damage, armor, damage_type = "magical"):
        super().__init__(name, health, damage, armor)
        self.damage_type = damage_type
        self.armor = 2
    def attack(self, target):
        # Магия игнорирует обычную защиту (в будущем), и выглядит эпично
        print(f"🔥 {self.name} кастует Огненный Шар в {target.name}!")
        target.take_damage(self.damage + 5, self.damage_type)  # Маг бьет чуть больнее базового урона

@dataclass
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

@dataclass
class Paladin(Hero):
    armor = 15
    damage_type = "magical"