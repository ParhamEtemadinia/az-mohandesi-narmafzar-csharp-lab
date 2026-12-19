"""Classic Nokia-style Snake game for the terminal (Python 3.11+)."""
from __future__ import annotations

import random
import sys
import time
from dataclasses import dataclass, field

Point = tuple[int, int]
DIRECTIONS: dict[str, Point] = {
    "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0),
    "\x1b[A": (0, -1), "\x1b[B": (0, 1),
    "\x1b[D": (-1, 0), "\x1b[C": (1, 0),
}


@dataclass
class SnakeGame:
    width: int = 24
    height: int = 14
    rng: random.Random = field(default_factory=random.Random)
    snake: list[Point] = field(default_factory=list)
    direction: Point = (1, 0)
    food: Point = (0, 0)
    score: int = 0
    game_over: bool = False

    def __post_init__(self) -> None:
        if self.width < 8 or self.height < 8:
            raise ValueError("Andaze-ye safhe bayad hadaghal 8x8 bashad.")
        if not self.snake:
            self.snake = [(self.width // 2, self.height // 2),
                          (self.width // 2 - 1, self.height // 2),
                          (self.width // 2 - 2, self.height // 2)]
        self.food = self._new_food()

    def _new_food(self) -> Point:
        free = [(x, y) for y in range(self.height) for x in range(self.width)
                if (x, y) not in self.snake]
        return self.rng.choice(free) if free else (-1, -1)

    def turn(self, new_direction: Point) -> None:
        if new_direction != (-self.direction[0], -self.direction[1]):
            self.direction = new_direction

    def step(self) -> None:
        if self.game_over:
            return
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        eating = new_head == self.food

        if not (0 <= new_head[0] < self.width and 0 <= new_head[1] < self.height):
            self.game_over = True
            return
        body_to_check = self.snake if eating else self.snake[:-1]
        if new_head in body_to_check:
            self.game_over = True
            return

        self.snake.insert(0, new_head)
        if eating:
            self.score += 10
            self.food = self._new_food()
            if self.food == (-1, -1):
                self.game_over = True
        else:
            self.snake.pop()


def _read_key() -> str | None:
    """Read one key without waiting; supports Windows and Unix-like terminals."""
    if sys.platform == "win32":
        import msvcrt
        if not msvcrt.kbhit():
            return None
        key = msvcrt.getch()
        if key in (b"\x00", b"\xe0"):
            key2 = msvcrt.getch()
            return {b"H": "\x1b[A", b"P": "\x1b[B",
                    b"K": "\x1b[D", b"M": "\x1b[C"}.get(key2)
        try:
            return key.decode("utf-8").lower()
        except UnicodeDecodeError:
            return None

    import select
    import termios
    import tty
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        ready, _, _ = select.select([sys.stdin], [], [], 0)
        if not ready:
            return None
        key = sys.stdin.read(1)
        if key == "\x1b":
            ready, _, _ = select.select([sys.stdin], [], [], 0.001)
            if ready:
                key += sys.stdin.read(1)
                ready, _, _ = select.select([sys.stdin], [], [], 0.001)
                if ready:
                    key += sys.stdin.read(1)
        return key.lower() if len(key) == 1 else key
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


def draw(game: SnakeGame) -> None:
    board = [[" " for _ in range(game.width)] for _ in range(game.height)]
    for x, y in game.snake:
        board[y][x] = "O"
    fx, fy = game.food
    if fx >= 0:
        board[fy][fx] = "*"
    print("\033[H\033[J", end="")
    print("  M A R  |  WASD / Kelid-haye Jahat: harekat  |  Q: khorooj")
    print("+" + "--" * game.width + "+")
    for row in board:
        print("|" + "".join(f" {cell}" for cell in row) + " |")
    print("+" + "--" * game.width + "+")
    print(f"Emtiaz: {game.score}")


def play() -> None:
    game = SnakeGame()
    print("\033[?25l", end="")
    try:
        while not game.game_over:
            draw(game)
            key = _read_key()
            if key == "q":
                break
            if key in DIRECTIONS:
                game.turn(DIRECTIONS[key])
            game.step()
            time.sleep(0.24)
        draw(game)
        print("\nBazi tamoom shod! Emtiyaz-e nahayi:", game.score)
    finally:
        print("\033[?25h", end="")


if __name__ == "__main__":
    try:
        play()
    except (KeyboardInterrupt, EOFError):
        print("\nBazi baste shod.")
