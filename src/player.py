from src.attributes.luck import Luck
from src.attributes.health import Health
from src.attributes.damage import Damage
from src.attributes.armor import Armor
from src.damagable import Damagable
from src.chip import Chip

class Player(Damagable):
    """Класс игрока"""
    def __init__(self, name: str, balance: Chip, luck: Luck, health: Health, damage: Damage, armor: Armor):
        self.name = name
        self.balance = balance
        self.luck = luck
        self.health = health
        self.damage = damage
        self.armor = armor
