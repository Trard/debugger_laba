from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Speed:
    amount: float

    def __add__(self, other: Speed) -> Speed:
        amount = self.amount + other.amount

        if amount > 1.0:
            amount = 1.0

        if amount < 0.0:
            amount = 0.0

        return Speed(amount)
