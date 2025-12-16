from src.casino import Casino
from src.casino import Event

class ArmorEvent(Event):
    """Событие гнахождения брони"""
    def action(self, casino: Casino, rand: int):
        player = casino.players.random(rand)

        print(f"Игрок {player.name} нашел броню")

        player.armor.amount += 3
