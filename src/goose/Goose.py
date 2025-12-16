from src.attributes.health import Health
from src.attributes.speed import Speed
from src.attributes.damage import Damage
from src.attributes.loudness import Loudness
from src.attributes.armor import Armor
from src.damagable import Damagable

class Goose(Damagable):
    """Гусь обыкновенный"""
    def __init__(
        self,
        speed: Speed = Speed(0.5),
        health: Health = Health(100),
        damage: Damage = Damage(5),
        armor: Armor = Armor(0),
        loudness: Loudness = Loudness(30)
    ):
        self.speed = speed
        self.health = health
        self.damage = damage
        self.armor = armor
        self.loudness = loudness

    def honk(self):
        """Крик гуся"""
        if (self.loudness.amount > 50):
            print("Гусь крикнул громко")
        else:
            print("Гусь крикнул негромко")
