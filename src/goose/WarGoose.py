from src.attributes.health import Health
from src.attributes.speed import Speed
from src.attributes.damage import Damage
from src.attributes.loudness import Loudness
from src.attributes.armor import Armor
from src.damagable import Damagable
from src.goose.Goose import Goose
from src.player import Player

class WarGoose(Goose):
    def attack(self, damagable: Damagable):
        damagable.applyDamage(self.damage)