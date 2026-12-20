"""Tkinter interface: two players or against the computer, with a running score."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import engine

COLORS = {"bg": "#0f172a", "cell": "#1e293b", "hover": "#334155", "X": "#38bdf8", "O": "#f472b6", "win": "#22c55e", "text": "#e2e8f0"}


class TicTacToe(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Tic-Tac-Toe")
        self.configure(bg=COLORS["bg"], padx=24, pady=20)
        self.resizable(False, False)
        self.mode = tk.StringVar(value="computer")
        self.level = tk.StringVar(value="hard")
        self.scores = {"X": 0, "O": 0, "draw": 0}
        self.starter = "X"
        self._build()
        self.new_game()

    # ── layout ──────────────────────────────────────────────────────────────
    def _build(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TRadiobutton", background=COLORS["bg"], foreground=COLORS["text"], font=("Segoe UI", 10))
        style.map("TRadiobutton", background=[("active", COLORS["bg"])])

        tk.Label(self, text="Tic-Tac-Toe", font=("Segoe UI", 22, "bold"), bg=COLORS["bg"], fg=COLORS["text"]).grid(row=0, column=0, columnspan=3)
        options = tk.Frame(self, bg=COLORS["bg"])
        options.grid(row=1, column=0, columnspan=3, pady=(6, 4))
        for text, value in (("vs Computer", "computer"), ("2 Players", "friend")):
            ttk.Radiobutton(options, text=text, value=value, variable=self.mode, command=self.reset_scores).pack(side="left", padx=6)
        levels = tk.Frame(self, bg=COLORS["bg"])
        levels.grid(row=2, column=0, columnspan=3, pady=(0, 10))
        for value in ("easy", "medium", "hard"):
            ttk.Radiobutton(levels, text=value.capitalize(), value=value, variable=self.level, command=self.reset_scores).pack(side="left", padx=6)

        self.cells: list[tk.Button] = []
        for index in range(9):
            button = tk.Button(self, text="", width=4, height=2, font=("Segoe UI", 32, "bold"), relief="flat", bd=0,
                               bg=COLORS["cell"], activebackground=COLORS["hover"], cursor="hand2",
                               command=lambda i=index: self.human_move(i))
            button.grid(row=3 + index // 3, column=index % 3, padx=4, pady=4)
            self.cells.append(button)

        self.status = tk.Label(self, font=("Segoe UI", 13), bg=COLORS["bg"], fg=COLORS["text"])
        self.status.grid(row=6, column=0, columnspan=3, pady=(12, 2))
        self.score_label = tk.Label(self, font=("Segoe UI", 11), bg=COLORS["bg"], fg="#94a3b8")
        self.score_label.grid(row=7, column=0, columnspan=3)
        tk.Button(self, text="New game", font=("Segoe UI", 11, "bold"), bg="#6366f1", fg="white", relief="flat", padx=16, pady=6,
                  activebackground="#4f46e5", cursor="hand2", command=self.new_game).grid(row=8, column=0, columnspan=3, pady=(12, 0))
        self.bind("<Key-n>", lambda _e: self.new_game())

    # ── game flow ───────────────────────────────────────────────────────────
    def new_game(self) -> None:
        self.board = engine.new_board()
        self.turn = self.starter
        self.starter = engine.other(self.starter)  # players alternate who starts
        for cell in self.cells:
            cell.config(text="", bg=COLORS["cell"], state="normal")
        self._refresh()
        if self._computer_turn():
            self.after(350, self.computer_move)

    def reset_scores(self) -> None:
        self.scores = {"X": 0, "O": 0, "draw": 0}
        self.starter = "X"
        self.new_game()

    def _computer_turn(self) -> bool:
        return self.mode.get() == "computer" and self.turn == "O" and not engine.is_over(self.board)

    def human_move(self, index: int) -> None:
        if engine.is_over(self.board) or self.board[index] != engine.EMPTY or self._computer_turn():
            return
        self._play(index)
        if self._computer_turn():
            self.after(350, self.computer_move)

    def computer_move(self) -> None:
        if self._computer_turn():
            self._play(engine.computer_move(self.board, "O", self.level.get()))

    def _play(self, index: int) -> None:
        self.board = engine.play(self.board, index, self.turn)
        self.cells[index].config(text=self.turn, fg=COLORS[self.turn], disabledforeground=COLORS[self.turn])
        self.turn = engine.other(self.turn)
        self._refresh()

    def _refresh(self) -> None:
        names = {"X": "You" if self.mode.get() == "computer" else "Player X", "O": "Computer" if self.mode.get() == "computer" else "Player O"}
        line = engine.winning_line(self.board)
        if line:
            mark = self.board[line[0]]
            self.scores[mark] += 1
            for i in line:
                self.cells[i].config(bg=COLORS["win"])
            self.status.config(text=f"🎉 {names[mark]} won!" if mark == "X" or self.mode.get() == "friend" else "The computer won this one.")
            self._lock()
        elif not engine.moves(self.board):
            self.scores["draw"] += 1
            self.status.config(text="It's a draw.")
            self._lock()
        else:
            self.status.config(text=f"{names[self.turn]} to play ({self.turn})")
        self.score_label.config(text=f"{names['X']} {self.scores['X']}  ·  Draws {self.scores['draw']}  ·  {names['O']} {self.scores['O']}")

    def _lock(self) -> None:
        for cell in self.cells:
            cell.config(state="disabled")


def main() -> None:
    TicTacToe().mainloop()
