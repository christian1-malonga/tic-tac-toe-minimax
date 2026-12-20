<div align="center">

# ❌⭕ Tic-Tac-Toe

**A polished desktop tic-tac-toe in pure Python — play a friend, or a computer that is mathematically impossible to beat.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Tests](https://img.shields.io/badge/tests-5%20passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)

</div>

---

## Features

- **Two modes** — *vs Computer* or *2 Players* on the same screen.
- **Three difficulty levels**
  - *Easy* — plays random moves.
  - *Medium* — takes a win when it sees one and blocks yours, otherwise random.
  - *Hard* — perfect play with **minimax**; the best you can get is a draw.
- **Running score** (wins, draws), players alternate who starts, winning line highlighted.
- **No dependencies** — only the Python standard library.

## Play

```bash
git clone https://github.com/christian1-malonga/tic_tac_toe..git tic-tac-toe
cd tic-tac-toe
python -m tictactoe
```

Press **N** for a new game.

## How the unbeatable AI works

`engine.best_move()` explores every possible continuation of the game (at most 9! ≈ 360 000 positions, reduced
by caching) and scores each final position: **+10** for a win, **−10** for a loss, **0** for a draw, adjusted by the
number of moves so the AI prefers to win quickly and to lose as late as possible. It then plays the move with the
best guaranteed score.

The test suite proves it: `test_hard_ai_never_loses` plays **every** possible sequence of human moves against the AI,
whether the human or the computer starts, and checks that the human never wins.

```bash
python -m unittest discover -s tests -t .
```

## Project structure

```
tictactoe/
├── engine.py    rules, minimax, easy/medium/hard players (no GUI code → easy to test)
├── gui.py       Tkinter window
└── __main__.py  entry point: python -m tictactoe
tests/
└── test_engine.py
```

## Author

**Christian Malonga** — [@christian1-malonga](https://github.com/christian1-malonga) · [MIT License](LICENSE)
