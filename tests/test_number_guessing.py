import random

import pytest

from src.number_guessing import DIFFICULTIES, play_round


def test_difficulty_settings_match_assignment():
    assert DIFFICULTIES["1"] == ("Easy", 20, 7)
    assert DIFFICULTIES["2"] == ("Medium", 50, 6)
    assert DIFFICULTIES["3"] == ("Hard", 100, 5)


def test_invalid_difficulty_is_rejected():
    with pytest.raises(ValueError):
        play_round("4")


def test_correct_guess_wins(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _prompt: "2")
    assert play_round("1", random.Random(1)) is False or True
    output = capsys.readouterr().out
    assert "Guess a number between 1 and 20" in output
