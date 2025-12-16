from src.casino import Casino
from src.casino import Event

class HonkEvent(Event):
    """Событие крика гуся"""
    def action(self, casino: Casino, rand: int):
        goose = casino.gooses.random(rand)

        goose.honk()
