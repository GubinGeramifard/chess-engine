from constants import *
from move import Move


class Board:
    def __init__(self):
        self.board = self.start_position()
        self.turn = WHITE
        self.move_stack = []

    def start_position(self):
        return [
            [BR, BN, BB, BQ, BK, BB, BN, BR],
            [BP] * 8,
            [EMPTY] * 8,
            [EMPTY] * 8,
            [EMPTY] * 8,
            [EMPTY] * 8,
            [WP] * 8,
            [WR, WN, WB, WQ, WK, WB, WN, WR],
        ]

    # =======================
    # Move execution
    # =======================

    def make_move(self, move):
        r1, c1 = move.start
        r2, c2 = move.end
        move.captured = self.board[r2][c2]
        self.board[r2][c2] = move.piece
        self.board[r1][c1] = EMPTY
        self.turn *= -1
        self.move_stack.append(move)

    def undo_move(self):
        move = self.move_stack.pop()
        r1, c1 = move.start
        r2, c2 = move.end
        self.board[r1][c1] = move.piece
        self.board[r2][c2] = move.captured
        self.turn *= -1

    # =======================
    # Move generation
    # =======================

    def generate_legal_moves(self):
        legal = []
        for move in self.generate_pseudo_moves():
            self.make_move(move)
            if not self.in_check(-self.turn):
                legal.append(move)
            self.undo_move()
        return legal

    def generate_pseudo_moves(self, for_attack=False):
        moves = []

        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece == EMPTY:
                    continue

                if not for_attack and piece * self.turn <= 0:
                    continue

                if abs(piece) == WP:
                    moves += self._pawn_moves(r, c, piece, for_attack)

                elif abs(piece) == WR:
                    moves += self._sliding_moves(r, c, piece, [(1, 0), (-1, 0), (0, 1), (0, -1)])

                elif abs(piece) == WB:
                    moves += self._sliding_moves(r, c, piece, [(1, 1), (1, -1), (-1, 1), (-1, -1)])

                elif abs(piece) == WQ:
                    moves += self._sliding_moves(
                        r, c, piece,
                        [(1, 0), (-1, 0), (0, 1), (0, -1),
                         (1, 1), (1, -1), (-1, 1), (-1, -1)]
                    )

                elif abs(piece) == WN:
                    moves += self._knight_moves(r, c, piece)

                elif abs(piece) == WK:
                    moves += self._king_moves(r, c, piece)

        return moves

    # =======================
    # Piece move helpers
    # =======================

    def _pawn_moves(self, r, c, piece, for_attack):
        moves = []
        direction = -1 if piece > 0 else 1
        start_row = 6 if piece > 0 else 1

        if not for_attack:
            nr = r + direction
            if 0 <= nr < 8 and self.board[nr][c] == EMPTY:
                moves.append(Move((r, c), (nr, c), piece))

                if r == start_row and self.board[r + 2 * direction][c] == EMPTY:
                    moves.append(Move((r, c), (r + 2 * direction, c), piece))

        for dc in [-1, 1]:
            nr, nc = r + direction, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                target = self.board[nr][nc]
                if target != EMPTY and target * piece < 0:
                    moves.append(Move((r, c), (nr, nc), piece, target))
                elif for_attack:
                    moves.append(Move((r, c), (nr, nc), piece))

        return moves

    def _sliding_moves(self, r, c, piece, directions):
        moves = []

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                target = self.board[nr][nc]
                if target == EMPTY:
                    moves.append(Move((r, c), (nr, nc), piece))
                else:
                    if target * piece < 0:
                        moves.append(Move((r, c), (nr, nc), piece, target))
                    break
                nr += dr
                nc += dc

        return moves

    def _knight_moves(self, r, c, piece):
        moves = []
        jumps = [(2, 1), (2, -1), (-2, 1), (-2, -1),
                 (1, 2), (1, -2), (-1, 2), (-1, -2)]

        for dr, dc in jumps:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                target = self.board[nr][nc]
                if target == EMPTY or target * piece < 0:
                    moves.append(Move((r, c), (nr, nc), piece, target))

        return moves

    def _king_moves(self, r, c, piece):
        moves = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < 8 and 0 <= nc < 8:
                    target = self.board[nr][nc]
                    if target == EMPTY or target * piece < 0:
                        moves.append(Move((r, c), (nr, nc), piece, target))
        return moves

    # =======================
    # Check & game state
    # =======================

    def in_check(self, color):
        king_piece = WK if color == WHITE else BK
        king_pos = None

        for r in range(8):
            for c in range(8):
                if self.board[r][c] == king_piece:
                    king_pos = (r, c)
                    break
            if king_pos:
                break

        if king_pos is None:
            return False

        original_turn = self.turn
        self.turn = -color

        for move in self.generate_pseudo_moves(for_attack=True):
            if move.end == king_pos:
                self.turn = original_turn
                return True

        self.turn = original_turn
        return False

    def is_checkmate(self, color):
        if not self.in_check(color):
            return False
        return len(self.generate_legal_moves()) == 0

    def is_stalemate(self, color):
        if self.in_check(color):
            return False
        return len(self.generate_legal_moves()) == 0

    def game_state(self):
        if self.is_checkmate(self.turn):
            return "checkmate"
        if self.is_stalemate(self.turn):
            return "stalemate"
        return "ongoing"
