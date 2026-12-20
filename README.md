<div align="center">

# Tic-Tac-Toe with Minimax

**Desktop tic-tac-toe in pure Python with a game-theoretically optimal opponent, verified by exhaustive testing.**

Adversarial search · Three difficulty levels · Zero dependencies

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-4B5563?style=flat-square)](https://docs.python.org/3/library/tkinter.html)
[![Algorithm](https://img.shields.io/badge/AI-minimax-6E7781?style=flat-square)](#the-optimal-player)
[![Dependencies](https://img.shields.io/badge/dependencies-none-2EA44F?style=flat-square)](#quick-start)
[![Tests](https://img.shields.io/badge/tests-5%20passing-2EA44F?style=flat-square)](#verification)
[![License](https://img.shields.io/badge/license-MIT-0A66C2?style=flat-square)](LICENSE)

<img src="docs/screenshot.png" alt="Game window with a winning line highlighted" width="300">

</div>

---

## Overview

Tic-tac-toe is a solved game: with perfect play from both sides it always ends in a draw. This project implements that
perfect play with the **minimax** algorithm, wraps it in a clean desktop interface, and proves the claim with a test
that plays every possible game against the computer.

## Features

| Feature | Description |
|---|---|
| Game modes | Versus the computer, or two players on the same screen |
| Difficulty levels | Easy, medium and hard, each backed by a distinct strategy |
| Session score | Wins and draws tracked across games; the starting player alternates |
| Feedback | The winning line is highlighted |
| Shortcut | Press `N` to start a new game |
| Portability | Standard library only; runs anywhere Python and Tk are available |

## Difficulty levels

| Level | Strategy | Expected result against a strong human |
|---|---|---|
| Easy | Uniformly random legal move | Human usually wins |
| Medium | Wins immediately when possible, blocks an immediate threat, otherwise random | Competitive |
| Hard | Full minimax search | Never loses; the best a human can obtain is a draw |

## The optimal player

`engine.best_move()` searches the complete game tree from the current position.

```mermaid
flowchart TB
    P[Current position] --> M1[Candidate move 1]
    P --> M2[Candidate move 2]
    P --> M3[Candidate move n]
    M1 --> R1[Opponent replies<br/>minimise score]
    M2 --> R2[Opponent replies<br/>minimise score]
    M3 --> R3[Opponent replies<br/>minimise score]
    R1 & R2 & R3 --> T[Terminal positions scored]
    T --> B[Play the move with the<br/>highest guaranteed score]
```

| Element | Design |
|---|---|
| Search | Exhaustive minimax over at most 9! (about 362,880) move sequences, reduced by caching positions |
| Terminal scores | +10 for a win, -10 for a loss, 0 for a draw |
| Depth adjustment | Scores are adjusted by the number of moves played, so the engine wins as fast as possible and delays an unavoidable loss |
| Separation of concerns | `engine.py` contains no interface code, so the rules and the AI are tested in isolation |

## Quick start

```bash
git clone https://github.com/christian1-malonga/tic-tac-toe-minimax.git tic-tac-toe
cd tic-tac-toe
python -m tictactoe
```

## Verification

```bash
python -m unittest discover -s tests -t .
```

| Test | What it proves |
|---|---|
| `test_winner_and_lines` | Every winning line is detected |
| `test_cannot_play_taken_cell` | Illegal moves are rejected |
| `test_ai_takes_the_win_and_blocks` | The tactical player wins and defends correctly |
| `test_hard_ai_never_loses` | Exhaustive: every possible sequence of human moves, with either side starting, never beats the hard AI |
| `test_easy_ai_plays_legal_moves` | The random player only plays legal moves |

## Project structure

```
tic_tac_toe/
├── tictactoe/
│   ├── engine.py      Rules, minimax and the three players
│   ├── gui.py         Tkinter interface
│   └── __main__.py    Entry point (python -m tictactoe)
├── tests/
│   └── test_engine.py Test suite
└── docs/              Screenshot
```

## Possible extensions

- [ ] Alpha-beta pruning and a benchmark against plain minimax
- [ ] Generalisation to n x n boards with k in a row, using depth-limited search and heuristics
- [ ] Reinforcement-learning agent trained by self-play, evaluated against the minimax player

## License

Released under the [MIT License](LICENSE).

## Author

**Christian Malonga** — AI Engineer · [GitHub](https://github.com/christian1-malonga)
