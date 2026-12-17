import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "cards"))

from card import GameCard
from players import Computer


def test_computer_normal_decision(monkeypatch):
    """Tests the computer decision under normal conditions."""
    computer = Computer()
    hand = [GameCard("King")]
    table_card = GameCard("King")

    monkeypatch.setattr("players.random.randint", lambda a, b: 30)

    result = computer.decide_move(
        hand, table_card, 5, [1, 2, 3, 4], 1
    )

    assert result == "callout"


def test_computer_first_turn():
    """Tests that the computer places a card when no cards have been played."""
    computer = Computer()
    hand = [GameCard("King")]
    table_card = GameCard("King")

    result = computer.decide_move(
        hand, table_card, 5, [1, 2, 3, 4], 0
    )

    assert result == "place"
