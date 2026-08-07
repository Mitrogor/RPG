from data import Path, json, List, dataclass
# 3. Загружаем данные из JSON

BASE_DIR = Path(__file__).parent 


@dataclass
class AbilityTemplate:
    key: str
    display_name: str
    description: str
    type: str
    base_damage: int
    damage_type: str
    cooldown: int
    stat_multiplier: str
    multiplier_value: float

BASE_DIR = Path(__file__).parent

def load_ability_templates() -> dict[str, AbilityTemplate]:
    path = BASE_DIR / "abilities.json"
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    templates = {}
    for key, data in raw.items():
        templates[key] = AbilityTemplate(
            key=key,
            display_name=data["display_name"],
            description=data["description"],
            type=data["type"],
            base_damage=data["base_damage"],
            damage_type=data["damage_type"],
            cooldown=data["cooldown"],
            stat_multiplier=data["stat_multiplier"],
            multiplier_value=data["multiplier_value"],
        )
    return templates