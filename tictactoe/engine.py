"""Game rules and computer players — no user-interface code, fully testable."""

from __future__ import annotations

import random
from functools import lru_cache

EMPTY = " "
LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
)

Board = tuple[str, ...]


def new_board() -> Board:
    return (EMPTY,) * 9


def moves(board: Board) -> list[int]:
    return [i for i, cell in enumerate(board) if cell == EMPTY]


def play(board: Board, index: int, mark: str) -> Board:
    if board[index] != EMPTY:
        raise ValueError(f"Cell {index} is already taken.")
    return board[:index] + (mark,) + board[index + 1:]


def winning_line(board: Board) -> tuple[int, int, int] | None:
    for line in LINES:
        a, b, c = line
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return line
    return None


def winner(board: Board) -> str | None:
    line = winning_line(board)
    return board[line[0]] if line else None


def is_over(board: Board) -> bool:
    return winner(board) is not None or not moves(board)


def other(mark: str) -> str:
    return "O" if mark == "X" else "X"


@lru_cache(maxsize=None)
def _score(board: Board, to_move: str, me: str, depth: int) -> int:
    """Minimax with depth so the AI wins fast and loses slow."""
    won = winner(board)
    if won == me:
        return 10 - depth
    if won == other(me):
        return depth - 10
    if not moves(board):
        return 0
    results = [_score(play(board, m, to_move), other(to_move), me, depth + 1) for m in moves(board)]
    return max(results) if to_move == me else min(results)


def best_move(board: Board, mark: str) -> int:
    """The optimal move for `mark` (never loses).  Ties are broken toward the centre, then corners."""
    preference = [4, 0, 2, 6, 8, 1, 3, 5, 7]
    candidates = sorted(moves(board), key=preference.index)
    return max(candidates, key=lambda m: _score(play(board, m, mark), other(mark), mark, 1))


def computer_move(board: Board, mark: str, level: str = "hard", rng: random.Random | None = None) -> int:
    """easy = random, medium = wins/blocks when it can, hard = perfect play."""
    rng = rng or random.Random()
    available = moves(board)
    if level == "easy":
        return rng.choice(available)
    if level == "medium":
        for target in (mark, other(mark)):  # win first, otherwise block
            for m in available:
                if winner(play(board, m, target)) == target:
                    return m
        return rng.choice(available)
    return best_move(board, mark)
