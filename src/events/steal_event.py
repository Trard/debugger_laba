from src.casino import Casino
from src.casino import Event
from src.chip import Chip

class StealEvent(Event):
    """Событие кражи гусем у игрока фишек"""
    def action(self, casino: Casino, rand: int):
        goose = casino.gooses.random(rand)
        player = casino.players.random(rand)

        toSteal = rand % 50

        money = round(goose.speed.amount * toSteal)

        stolen = player.balance - Chip(money)

        player.balance -= stolen

        print(f"Гусь украл у {player.name} 10 фишек")
