
from src.goose.Goose import Goose
from src.attributes.damage import Damage
from src.casino import Casino
from src.player import Player
from src.attributes.luck import Luck
from src.attributes.health import Health
from src.attributes.armor import Armor
from src.chip import Chip
from src.goose.HonkGoose import HonkGoose
from src.goose.WarGoose import WarGoose
from src.events.find_armor_event import ArmorEvent
from src.events.honk_event import HonkEvent
from src.events.steal_event import StealEvent
from src.events.goose_attack_event import AttackEvent
from src.events.gamble_event import GambleEvent
import io

def test_run_simulation(mocker) -> None:
    casino = Casino(1)

    player1 = Player("Эдик", Chip(200), Luck(0.2), Health(20), Damage(2), Armor(2))
    player2 = Player("Егор", Chip(120), Luck(0.6), Health(20), Damage(5), Armor(1))
    player3 = Player("Максим", Chip(50), Luck(0.3), Health(20), Damage(3), Armor(0))
    player4 = Player("Семен", Chip(10), Luck(0.8), Health(10), Damage(5), Armor(3))
    player5 = Player("Андрей", Chip(5), Luck(0.1), Health(20), Damage(4), Armor(1))
    player6 = Player("Леонид", Chip(53), Luck(0.54), Health(20), Damage(5), Armor(3))

    casino.register_player(player1)
    casino.register_player(player2)
    casino.register_player(player3)
    casino.register_player(player4)
    casino.register_player(player5)
    casino.register_player(player6)

    goose1 = Goose()
    goose2 = Goose()
    goose3 = WarGoose()
    goose4 = HonkGoose()

    casino.register_goose(goose1)
    casino.register_goose(goose2)
    casino.register_goose(goose3)
    casino.register_goose(goose4)

    casino.register_event(ArmorEvent("armor", 1))
    casino.register_event(HonkEvent("honk", 10))
    casino.register_event(StealEvent("steal", 8))
    casino.register_event(AttackEvent("attack", 8))
    casino.register_event(GambleEvent("gamble", 16))

    captured = io.StringIO()
    mocker.patch("sys.stdout", new=captured)

    for i in range(5):
        casino.step()

    out = captured.getvalue().strip()

    assert "Игрок Максим ставит ставку\nИгрок Максим выиграл 10 фишек\nГусь крикнул негромко\nГусь крикнул негромко\nГусь крикнул негромко\nИгрок Эдик ставит ставку\nИгрок Эдик проиграл 10 фишек" in out
