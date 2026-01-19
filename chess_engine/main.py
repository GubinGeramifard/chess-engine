from board import Board
from constants import *
from ai import find_best_move

b = Board()

print("Initial legal moves:", len(b.generate_legal_moves()))

best = find_best_move(b, depth=3)

print("AI selected move:", best.start, "->", best.end)
