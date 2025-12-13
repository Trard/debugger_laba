from __future__ import annotations
from src.collections.player_collection import PlayerCollection
from src.collections.goose_collection import GooseCollection
from src.chip import Chip
from src.goose.Goose import Goose
from src.player import Player
import sys
import time
import random
import abc

class Event(abc.ABC):
    def __init__(self, name: str, weight: int):
        self.name = name
        self.weight = weight

    @abc.abstractmethod
    def action(self, casino: Casino, rand: int):
        """Воспроизводит действие"""

class Casino:
    def __init__(self, seed: int = int(time.time())) -> None:
        self.random = random.Random(seed)
        self.players = PlayerCollection()
        self.gooses = GooseCollection()
        self.events = EventCollection()
        self.goose_balances: dict[Goose, Chip] = {}
        self.goose_incomes: dict[Goose, Chip] = {}
        
    def register_player(self, player: Player):
        self.players.append(player)

    def register_goose(self, goose: Goose):
        self.gooses.append(goose)

    def register_event(self, event: Event):
        self.events.append(event)

    def step(self):
        rand = random.randint(1, sys.maxsize)
        event = self.events.choose_n_based_on_weight(rand)

        event.action(self, rand)

        dead_players = list(filter(lambda p: p.health.amount <= 0, self.players))

        for player in dead_players:
            print(f"Игрок {player.name} умер")
            self.players.remove(player)

        broke_players = list(filter(lambda p: p.balance.amount <= 0, self.players))

        for player in broke_players:
            print(f"Игрок {player.name} обнищал")
            self.players.remove(player)

class EventCollection(list[Event]):
    def weight_sum(self) -> int:
        weight_sum = 0

        for event in self:
            weight_sum += event.weight

        return weight_sum

    def choose_n_based_on_weight(self, n: int) -> Event:
        weight_sum = self.weight_sum()
        chosen = n % weight_sum

        for event in reversed(self):
            weight_sum -= event.weight

            if weight_sum <= chosen:
                return event
            
        raise IndexError()