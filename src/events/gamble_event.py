from src.casino import Casino
from src.casino import Event

class GambleEvent(Event):
    """Событие ставки игроком фишек"""
    def action(self, casino: Casino, rand: int):
        player = casino.players.random(rand)

        gamble_amount = 10

        if player.balance.amount < 10:
            gamble_amount = player.balance.amount

        print(f"Игрок {player.name} ставит ставку")

        if (casino.random.random() > (1 - player.luck.amount)):
            player.balance.amount += gamble_amount
            print(f"Игрок {player.name} выиграл {gamble_amount} фишек")
        else:
            player.balance.amount -= gamble_amount
            print(f"Игрок {player.name} проиграл {gamble_amount} фишек")
