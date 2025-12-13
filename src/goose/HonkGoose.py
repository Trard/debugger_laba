from src.attributes.health import Health
from src.attributes.speed import Speed
from src.attributes.damage import Damage
from src.attributes.loudness import Loudness
from src.attributes.armor import Armor
from src.damagable import Damagable
from src.goose.Goose import Goose
from src.player import Player

class HonkGoose(Goose):
    def honk(self):
        self.speed += self.speed

        print("Гусь использовал супер крик. Теперь у него х2 скорость")

        return super().honk()