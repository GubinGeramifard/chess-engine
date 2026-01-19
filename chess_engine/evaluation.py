from constants import *

PAWN_TABLE = [
    [0,0,0,0,0,0,0,0],
    [5,5,5,5,5,5,5,5],
    [1,1,2,3,3,2,1,1],
    [0,0,0,2,2,0,0,0],
    [0,0,0,-2,-2,0,0,0],
    [1,-1,-2,0,0,-2,-1,1],
    [1,2,2,-2,-2,2,2,1],
    [0,0,0,0,0,0,0,0]
]

def evaluate(board):
    score = 0
    for r in range(8):
        for c in range(8):
            piece = board.board[r][c]
            if piece != EMPTY:
                score += PIECE_VALUES[piece]
                if abs(piece) == WP:
                    table = PAWN_TABLE if piece > 0 else PAWN_TABLE[::-1]
                    score += table[r][c] * (1 if piece > 0 else -1)
    return score
