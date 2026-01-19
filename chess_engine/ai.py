from constants import *

PIECE_VALUES = {
    WP: 100, WN: 320, WB: 330, WR: 500, WQ: 900, WK: 0,
    BP: -100, BN: -320, BB: -330, BR: -500, BQ: -900, BK: 0,
    EMPTY: 0
}


def evaluate(board):
    score = 0
    for r in range(8):
        for c in range(8):
            score += PIECE_VALUES[board.board[r][c]]
    return score


def move_score(move):
    if move.captured != EMPTY:
        return abs(move.captured) * 10
    return 0


def minimax(board, depth, alpha, beta, maximizing):
    state = board.game_state()

    if state == "checkmate":
        return -999999 if maximizing else 999999
    if state == "stalemate":
        return 0

    if depth == 0:
        return evaluate(board)

    legal_moves = board.generate_legal_moves()
    legal_moves.sort(key=move_score, reverse=True)  # 🔥 move ordering

    if maximizing:
        max_eval = -float("inf")
        for move in legal_moves:
            board.make_move(move)
            eval = minimax(board, depth - 1, alpha, beta, False)
            board.undo_move()
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval

    else:
        min_eval = float("inf")
        for move in legal_moves:
            board.make_move(move)
            eval = minimax(board, depth - 1, alpha, beta, True)
            board.undo_move()
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval


def find_best_move(board, depth=2):   # 🔥 depth lowered to 2 (much faster)
    best_move = None
    best_value = -float("inf") if board.turn == WHITE else float("inf")

    legal_moves = board.generate_legal_moves()
    legal_moves.sort(key=move_score, reverse=True)

    for move in legal_moves:
        board.make_move(move)
        value = minimax(
            board,
            depth - 1,
            -float("inf"),
            float("inf"),
            board.turn == BLACK
        )
        board.undo_move()

        if board.turn == WHITE and value > best_value:
            best_value = value
            best_move = move

        elif board.turn == BLACK and value < best_value:
            best_value = value
            best_move = move

    return best_move
