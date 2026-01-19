import math
from evaluation import evaluate

def search(board, depth, alpha, beta):
    if depth == 0:
        return evaluate(board), None

    best_move = None
    moves = board.generate_legal_moves()

    moves.sort(key=lambda m: m.captured != 0, reverse=True)

    for move in moves:
        board.make_move(move)
        score, _ = search(board, depth-1, -beta, -alpha)
        score = -score
        board.undo_move()

        if score > alpha:
            alpha = score
            best_move = move
            if alpha >= beta:
                break

    return alpha, best_move

def find_best_move(board, max_depth):
    best = None
    for d in range(1, max_depth+1):
        _, best = search(board, d, -math.inf, math.inf)
    return best
