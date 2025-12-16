from src.damagable import Damagable
from src.goose.Goose import Goose

class WarGoose(Goose):
    """Боевой гусь, может атаковать"""
    def attack(self, damagable: Damagable):
        damagable.applyDamage(self.damage)
