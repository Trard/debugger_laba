from src.chip import Chip

class CasinoBalance(dict[str, Chip]):
    """Представляет собой баланс казино"""
    def __setitem__(self, key: str, value: Chip) -> None:
        print(f"Обновление баланса казино: ${key} -> ${value}")

        return super().__setitem__(key, value)
