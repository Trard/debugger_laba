from src.attributes.damage import Damage
from src.attributes.armor import Armor
from src.attributes.health import Health
from abc import ABC


class Damagable(ABC):
    armor: Armor
    health: Health

    def applyDamage(self, damage: Damage):
        applicable_damage = (damage.amount - self.armor.amount)

        if (applicable_damage <= 0):
            return

        self.health.amount -= applicable_damage

    def is_dead(self):
        return self.health.amount <= 0