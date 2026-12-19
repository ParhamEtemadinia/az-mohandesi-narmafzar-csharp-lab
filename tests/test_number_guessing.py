import pytest

from src.number_guessing import DIFFICULTIES, play_round


class FixedRandom:
    def randint(self, _start, _end):
        return 2


def test_difficulty_settings_match_assignment():
    assert DIFFICULTIES["1"] == ("Easy", 20, 7)
    assert DIFFICULTIES["2"] == ("Medium", 50, 6)
    assert DIFFICULTIES["3"] == ("Hard", 100, 5)


def test_invalid_difficulty_is_rejected():
    with pytest.raises(ValueError):
        play_round("4")


def test_correct_guess_wins(monkeypatch, capsys):
    guesses = iter(["1", "2"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(guesses))
    assert play_round("1", FixedRandom()) is True
    output = capsys.readouterr().out
    assert "Too low." in output
    assert "Correct! You win." in output
    assert "Attempts remaining: 6" in output
