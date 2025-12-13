from __future__ import annotations
from typing import Optional, Iterator, Iterable
from src.chip import Chip


class ChipCollection:
    """Списковая коллекция для объектов Chip, реализована через композицию."""
    def __init__(self, items: Optional[list[Chip]] = None) -> None:
        self._items: list[Chip] = []
        if items is not None:
            self.extend(items)

    def _check_type(self, item) -> None:
        if not isinstance(item, Chip):
            raise TypeError(f"ChipCollection принимает только Chip, получили: {type(item)!r}")

    def append(self, chip: Chip) -> None:
        self._check_type(chip)
        self._items.append(chip)

    def extend(self, chips: list[Chip]) -> None:
        for chip in chips:
            self._check_type(chip)
            self._items.append(chip)

    def insert(self, index: int, chip: Chip) -> None:
        self._check_type(chip)
        self._items.insert(index, chip)

    def remove(self, chip: Chip) -> None:
        self._items.remove(chip)

    def pop(self, index: int = -1) -> Chip:
        return self._items.pop(index)

    def clear(self) -> None:
        self._items.clear()

    def index(self, chip: Chip, start: int = 0, end: Optional[int] = None) -> int:
        return self._items.index(chip, start, len(self._items) if end is None else end)

    def count(self, chip: Chip) -> int:
        return self._items.count(chip)

    def reverse(self) -> None:
        self._items.reverse()

    def copy(self) -> ChipCollection:
        return ChipCollection(self._items.copy())

    def to_list(self) -> list[Chip]:
        return self._items.copy()
    
    def most_valuable(self) -> Chip:
        return max(self._items, key=lambda c: c.amount)

    def least_valuable(self) -> Chip:
        return max(self._items, key=lambda c: c.amount)
    
    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[Chip]:
        return iter(self._items)

    def __getitem__(self, index):
        result = self._items[index]

        if isinstance(index, slice):
            return ChipCollection(result)
        return result

    def __setitem__(self, index, value) -> None:
        if isinstance(index, slice):
            if not isinstance(value, Iterable):
                raise TypeError()
            
            new_list = []

            for v in value:
                self._check_type(v)
                new_list.append(v)

            self._items[index] = new_list
        else:
            self._check_type(value)
            self._items[index] = value

    def __delitem__(self, index) -> None:
        del self._items[index]

    def __contains__(self, item) -> bool:
        return item in self._items

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._items!r})"

    def __eq__(self, other) -> bool:
        if isinstance(other, ChipCollection):
            return self._items == other._items
        if isinstance(other, list):
            return self._items == other
        return NotImplemented
        
