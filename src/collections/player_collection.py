from src.player import Player

class PlayerCollection(list[Player]):
    """Коллекция игроков"""
    def top_balance(self) -> Player:
        return max(self, key=lambda p: p.balance.amount)

    def top_damage(self) -> Player:
        return max(self, key=lambda p: p.damage.amount)

    def top_armor(self) -> Player:
        return max(self, key=lambda p: p.armor.amount)

    def random(self, seed) -> Player:
        rand_player = seed % len(self)
        return self[rand_player]
