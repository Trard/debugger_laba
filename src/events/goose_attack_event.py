from src.casino import Casino
from src.casino import Event

class AttackEvent(Event):
    """Событие атаки игрока гусем"""
    def action(self, casino: Casino, rand: int):
        goose = casino.gooses.first_war_goose()

        if goose is None:
            return

        player = casino.players.random(rand)

        print(f"Боевой гусь атаковал игрока {player.name}")
        print(f"Было здоровья: {player.health.amount}")

        goose.attack(player)

        print(f"Стало здоровья: {player.health.amount}")
