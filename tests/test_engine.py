import itertools
import random
import unittest

from tictactoe import engine


class EngineTests(unittest.TestCase):
    def test_winner_and_lines(self):
        board = ("X", "X", "X", " ", "O", " ", "O", " ", " ")
        self.assertEqual(engine.winner(board), "X")
        self.assertEqual(engine.winning_line(board), (0, 1, 2))
        self.assertIsNone(engine.winner(engine.new_board()))

    def test_cannot_play_taken_cell(self):
        board = engine.play(engine.new_board(), 4, "X")
        with self.assertRaises(ValueError):
            engine.play(board, 4, "O")

    def test_ai_takes_the_win_and_blocks(self):
        win = ("O", "O", " ", "X", "X", " ", " ", " ", " ")
        self.assertEqual(engine.best_move(win, "O"), 2)
        block = ("X", "X", " ", " ", "O", " ", " ", " ", " ")
        self.assertEqual(engine.best_move(block, "O"), 2)
        self.assertEqual(engine.computer_move(block, "O", "medium", random.Random(1)), 2)

    def test_hard_ai_never_loses(self):
        """Play every possible sequence of human moves against the AI: it never loses."""
        def explore(board, turn):
            if engine.is_over(board):
                self.assertNotEqual(engine.winner(board), "X", board)
                return
            if turn == "O":
                explore(engine.play(board, engine.best_move(board, "O"), "O"), "X")
            else:
                for move in engine.moves(board):
                    explore(engine.play(board, move, "X"), "O")
        explore(engine.new_board(), "X")  # human starts
        explore(engine.new_board(), "O")  # computer starts

    def test_easy_ai_plays_legal_moves(self):
        rng = random.Random(0)
        board = engine.new_board()
        for mark in itertools.islice(itertools.cycle("XO"), 9):
            if engine.is_over(board):
                break
            board = engine.play(board, engine.computer_move(board, mark, "easy", rng), mark)
        self.assertTrue(engine.is_over(board))


if __name__ == "__main__":
    unittest.main()
