import pygame
import sys
import os
from board import Board
from constants import *
from ai import find_best_move

# ----------------- SETTINGS -----------------
WIDTH = HEIGHT = 640
SQUARE_SIZE = WIDTH // 8
FPS = 60

LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
BLUE = (100, 149, 237)
GREEN = (118, 150, 86)
RED = (200, 60, 60)
WHITE_TEXT = (255, 255, 255)

IMAGES = {}

# ----------------- LOAD PIECE IMAGES -----------------
def load_images():
    base_path = os.path.dirname(__file__)

    for piece in ["wp","wr","wn","wb","wq","wk","bp","br","bn","bb","bq","bk"]:
        path = os.path.join(base_path, piece + ".png")
        image = pygame.image.load(path)
        image = pygame.transform.scale(image, (SQUARE_SIZE, SQUARE_SIZE))
        IMAGES[piece] = image

# ----------------- DRAW FUNCTIONS -----------------
def draw_board(screen):
    for r in range(8):
        for c in range(8):
            color = LIGHT if (r + c) % 2 == 0 else DARK
            pygame.draw.rect(screen, color, pygame.Rect(c*SQUARE_SIZE, r*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces(screen, board):
    for r in range(8):
        for c in range(8):
            piece = board.board[r][c]
            if piece != EMPTY:
                key = piece_to_key(piece)
                screen.blit(IMAGES[key], (c*SQUARE_SIZE, r*SQUARE_SIZE))

def piece_to_key(piece):
    mapping = {
        WP: "wp", WR: "wr", WN: "wn", WB: "wb", WQ: "wq", WK: "wk",
        BP: "bp", BR: "br", BN: "bn", BB: "bb", BQ: "bq", BK: "bk"
    }
    return mapping[piece]

def highlight_square(screen, r, c, color):
    s = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
    s.set_alpha(120)
    s.fill(color)
    screen.blit(s, (c*SQUARE_SIZE, r*SQUARE_SIZE))

def highlight_moves(screen, moves):
    for move in moves:
        r, c = move.end
        center = (c*SQUARE_SIZE + SQUARE_SIZE//2, r*SQUARE_SIZE + SQUARE_SIZE//2)
        pygame.draw.circle(screen, GREEN, center, 10)

# ----------------- TEXT / STATUS -----------------
def draw_status(screen, board):
    font = pygame.font.SysFont("arial", 24)

    state = board.game_state()

    if state == "checkmate":
        text = "CHECKMATE"
        color = RED
    elif state == "stalemate":
        text = "STALEMATE"
        color = RED
    elif board.in_check(board.turn):
        text = "CHECK"
        color = RED
    else:
        text = "White to move" if board.turn == WHITE else "Black to move"
        color = WHITE_TEXT

    label = font.render(text, True, color)
    screen.blit(label, (10, HEIGHT - 30))

# ----------------- MAIN LOOP -----------------
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Chess Engine")
    clock = pygame.time.Clock()

    load_images()
    board = Board()

    selected = None
    legal_moves = []

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                r = y // SQUARE_SIZE
                c = x // SQUARE_SIZE

                if selected is None:
                    piece = board.board[r][c]
                    if piece != EMPTY and piece * board.turn > 0:
                        selected = (r, c)
                        all_moves = board.generate_legal_moves()
                        legal_moves = [m for m in all_moves if m.start == selected]

                else:
                    move = None
                    for m in legal_moves:
                        if m.end == (r, c):
                            move = m
                            break

                    if move:
                        board.make_move(move)

                        # AI move (black)
                        if board.turn == BLACK and board.game_state() == "playing":
                            ai_move = find_best_move(board, depth=3)
                            if ai_move:
                                board.make_move(ai_move)

                    selected = None
                    legal_moves = []

        # DRAW
        draw_board(screen)

        if selected:
            highlight_square(screen, selected[0], selected[1], BLUE)
            highlight_moves(screen, legal_moves)

        draw_pieces(screen, board)
        draw_status(screen, board)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
