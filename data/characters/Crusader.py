from data import Hero, random, Path, Dict, Callable, Any, dataclass, load_abilities_data

#Путь к файлу (кроссплатформенно)
# JSON_PATH = Path(__file__).parent / 

# Реестр: имя способности (str) -> функция (Callable)
ABILITY_MAP: Dict[str, Callable[[str, str], int]] = {
    "holy_strike": lambda a, t: (print(f"{a} бьёт {t}!"), 15)[1],
}


# Данные из JSON: имя -> любые данные (Any)
ABILITIES_DATA: Dict[str, Any] =  load_abilities_data("Crusader.json")
print(ABILITY_MAP.get("description"))
@dataclass
class Crusader(Hero):
    armor = 15
    
    def holy_strike(self):
        pass
        # self.ability_name = "holy_strike"
   
    def prayer_to_Light(self):
            heal_amount = random.choice(range(20, 50))
            self.health += heal_amount
            # Не даем вылечиться выше максимума!
            if self.health > self.max_health:
                self.health = self.max_health
            self.damage_type = 'Light'
            self.ability_name = "Молитва к свету"
            print(f"✨ {self.name} применил {self.ability_name} и восстановил {heal_amount} HP. Теперь здоровья: {self.health}")

    ABILITY_MAP: Dict[str, Callable[[str, str], int]] = {
    "holy_strike": holy_strike,
    "prayer_to_Light": prayer_to_Light,
}