from src.casino import Casino
from src.casino import Event
from src.chip import Chip

class GambleEvent(Event):
    """Событие ставки игроком фишек"""
    def action(self, casino: Casino, rand: int):
        player = casino.players.random(rand)

        gamble_amount = Chip(10)

        if player.balance.amount < 10:
            gamble_amount = player.balance

        print(f"Игрок {player.name} ставит ставку")

        if (casino.random.random() > (1 - player.luck.amount)):
            player.balance += gamble_amount
            print(f"Игрок {player.name} выиграл {gamble_amount.amount} фишек")
        else:
            player.balance -= gamble_amount
            print(f"Игрок {player.name} проиграл {gamble_amount.amount} фишек")
