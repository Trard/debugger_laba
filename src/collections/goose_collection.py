from src.goose.Goose import Goose
from src.goose.WarGoose import WarGoose
from typing import cast, Optional

class GooseCollection(list[Goose]):
    """Коллекция гусей"""
    def top_loudness(self) -> Goose:
        return max(self, key=lambda g: g.loudness.amount)

    def top_health(self) -> Goose:
        return max(self, key=lambda g: g.health.amount)

    def random(self, seed) -> Goose:
        rand_goose = seed % len(self)
        return self[rand_goose]

    def first_war_goose(self) -> Optional[WarGoose]:
        def filter_predicate(g):
            return isinstance(g, WarGoose)

        war_gooses = list(filter(filter_predicate, self))

        if (len(war_gooses) == 0):
            return None

        return cast(WarGoose, war_gooses[0])
