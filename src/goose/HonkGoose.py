from src.goose.Goose import Goose

class HonkGoose(Goose):
    """Хонк гусь, может громко кричать и у него есть супер способность."""
    def honk(self):
        self.speed += self.speed

        print("Гусь использовал супер крик. Теперь у него х2 скорость")

        return super().honk()
