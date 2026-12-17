import random

import pytest

from src.snake_game import SnakeGame


def game_at(snake, direction=(1, 0), food=(7, 7), width=10, height=10):
    game = SnakeGame(width=width, height=height, rng=random.Random(1))
    game.snake = list(snake)
    game.direction = direction
    game.food = food
    return game


def test_moves_forward_and_keeps_length():
    game = game_at([(3, 3), (2, 3), (1, 3)])
    game.step()
    assert game.snake == [(4, 3), (3, 3), (2, 3)]


def test_eating_food_increases_score_and_length():
    game = game_at([(3, 3), (2, 3), (1, 3)], food=(4, 3))
    game.step()
    assert game.score == 10
    assert len(game.snake) == 4
    assert game.food not in game.snake


def test_wall_collision_ends_game():
    game = game_at([(9, 4), (8, 4), (7, 4)])
    game.step()
    assert game.game_over


def test_self_collision_ends_game():
    game = game_at([(3, 3), (4, 3), (4, 4), (3, 4)], direction=(1, 0))
    game.step()
    assert game.game_over


def test_reverse_direction_is_ignored():
    game = game_at([(3, 3), (2, 3), (1, 3)], direction=(1, 0))
    game.turn((-1, 0))
    assert game.direction == (1, 0)


def test_game_does_not_advance_after_game_over():
    game = game_at([(9, 4), (8, 4), (7, 4)])
    game.step()
    old_snake = game.snake.copy()
    game.step()
    assert game.snake == old_snake


def test_small_board_is_rejected():
    with pytest.raises(ValueError):
        SnakeGame(width=5, height=10)
