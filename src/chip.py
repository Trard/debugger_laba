from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Chip:
    """Фишки казино"""
    amount: int

    def __add__(self, other: Chip) -> Chip:
        amount = self.amount + other.amount

        return Chip(amount)

    def __sub__(self, other: Chip) -> Chip:
        amount = self.amount - other.amount

        if (amount < 0):
            return Chip(0)

        return Chip(amount)
