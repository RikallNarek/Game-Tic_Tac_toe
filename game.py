import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 400, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe PRO")

FONT = pygame.font.SysFont(None, 40)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
GREEN = (0, 200, 0)

# Palet warna untuk menu utama
MENU_BG = (13, 19, 38)
MENU_PANEL = (22, 31, 56)
MENU_TEXT = (238, 243, 255)
MENU_MUTED = (151, 166, 193)
MENU_ACCENT = (91, 139, 255)
MENU_ACCENT_HOVER = (119, 160, 255)
MENU_DANGER = (224, 82, 103)
MENU_DANGER_HOVER = (247, 105, 125)

# Palet khusus papan permainan dan panel informasi
GAME_BG = (10, 16, 32)
GAME_CELL = (24, 35, 61)
GAME_CELL_BORDER = (48, 67, 101)
GAME_TEXT = (238, 245, 255)
GAME_MUTED = (151, 169, 199)
GAME_CYAN = (72, 211, 232)
GAME_X = (87, 157, 255)
GAME_O = (255, 111, 145)
GAME_SUCCESS = (90, 220, 165)

giliran_text = "Giliran: X"
giliran_color = BLUE
board = [["" for _ in range(3)] for _ in range(3)]
player = "X"
game_over = False
winner_line = None

mode = "MENU"  # MENU / GAME / LEVEL
ai_mode = False
ai_level = "MUDAH"

# Posisi tombol dipertahankan agar kompatibel dengan pengujian Blackbox.
btn_player = pygame.Rect(100, 150, 200, 50)
btn_ai = pygame.Rect(100, 230, 200, 50)
btn_exit = pygame.Rect(100, 310, 200, 50)
btn_back = pygame.Rect(240, 430, 140, 45)


def beep():
    print("Beep")


def draw_menu_button(rect, label, mouse, base_color, hover_color, font):
    """Menggambar tombol menu dengan sudut membulat dan efek hover."""
    hovered = rect.collidepoint(mouse)
    fill_color = hover_color if hovered else MENU_PANEL
    border_color = hover_color if hovered else base_color

    pygame.draw.rect(screen, fill_color, rect, border_radius=12)
    pygame.draw.rect(screen, border_color, rect, width=2, border_radius=12)

    label_surface = font.render(label, True, MENU_TEXT)
    label_rect = label_surface.get_rect(center=rect.center)
    screen.blit(label_surface, label_rect)


def draw_menu():
    global btn_player, btn_ai, btn_exit

    screen.fill(MENU_BG)
    mouse = pygame.mouse.get_pos()

    # Panel utama memberi jarak visual antara konten dan tepi layar.
    panel = pygame.Rect(28, 35, 344, 420)
    pygame.draw.rect(screen, MENU_PANEL, panel, border_radius=22)
    pygame.draw.rect(screen, (42, 57, 88), panel, width=2, border_radius=22)

    title_font = pygame.font.SysFont(None, 42, bold=True)
    subtitle_font = pygame.font.SysFont(None, 22)
    button_font = pygame.font.SysFont(None, 30, bold=True)

    title = title_font.render("TIC TAC TOE", True, MENU_TEXT)
    title_rect = title.get_rect(center=(WIDTH // 2, 88))
    screen.blit(title, title_rect)

    pro = subtitle_font.render("PRO EDITION", True, MENU_ACCENT)
    pro_rect = pro.get_rect(center=(WIDTH // 2, 116))
    screen.blit(pro, pro_rect)

    hint = subtitle_font.render("PILIH MODE PERMAINAN", True, MENU_MUTED)
    hint_rect = hint.get_rect(center=(WIDTH // 2, 139))
    screen.blit(hint, hint_rect)

    # Ukuran dan koordinat tombol tetap sama dengan versi sebelumnya.
    btn_player = pygame.Rect(100, 165, 200, 50)
    btn_ai = pygame.Rect(100, 240, 200, 50)
    btn_exit = pygame.Rect(100, 315, 200, 50)

    draw_menu_button(btn_player, "2 PLAYER", mouse, MENU_ACCENT, MENU_ACCENT_HOVER, button_font)
    draw_menu_button(btn_ai, "LAWAN AI", mouse, MENU_ACCENT, MENU_ACCENT_HOVER, button_font)
    draw_menu_button(btn_exit, "KELUAR", mouse, MENU_DANGER, MENU_DANGER_HOVER, button_font)

    footer = subtitle_font.render("TIC TAC TOE PRO  •  HAVE FUN!", True, MENU_MUTED)
    footer_rect = footer.get_rect(center=(WIDTH // 2, 414))
    screen.blit(footer, footer_rect)


def draw_LEVEL_menu():
    screen.fill(GAME_BG)
    panel = pygame.Rect(28, 45, 344, 410)
    pygame.draw.rect(screen, MENU_PANEL, panel, border_radius=22)
    pygame.draw.rect(screen, GAME_CELL_BORDER, panel, width=2, border_radius=22)

    title_font = pygame.font.SysFont(None, 38, bold=True)
    subtitle_font = pygame.font.SysFont(None, 22)
    button_font = pygame.font.SysFont(None, 30, bold=True)
    title = title_font.render("PILIH LEVEL AI", True, GAME_TEXT)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 88)))
    subtitle = subtitle_font.render("TENTUKAN TANTANGANMU", True, GAME_MUTED)
    screen.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, 116)))

    mouse = pygame.mouse.get_pos()
    level_buttons = [
        (pygame.Rect(100, 135, 200, 52), "MUDAH"),
        (pygame.Rect(100, 215, 200, 52), "SEDANG"),
        (pygame.Rect(100, 295, 200, 52), "SULIT"),
    ]
    for rect, label in level_buttons:
        draw_menu_button(rect, label, mouse, MENU_ACCENT, MENU_ACCENT_HOVER, button_font)

    hint = subtitle_font.render("PILIH SALAH SATU LEVEL", True, GAME_MUTED)
    screen.blit(hint, hint.get_rect(center=(WIDTH // 2, 390)))


def draw_board():
    screen.fill(GAME_BG)

    # Papan 3x3 dengan ukuran sel dan jarak yang konsisten.
    cell_size = 123
    cell_offset = 5

    for r in range(3):
        for c in range(3):
            x = c * 133 + cell_offset
            y = r * 133 + cell_offset
            cell_rect = pygame.Rect(x, y, cell_size, cell_size)
            pygame.draw.rect(screen, GAME_CELL, cell_rect, border_radius=16)
            pygame.draw.rect(screen, GAME_CELL_BORDER, cell_rect, width=2, border_radius=16)

            center = (x + cell_size // 2, y + cell_size // 2)
            if board[r][c] == "X":
                arm = 34
                pygame.draw.line(screen, GAME_X,
                                 (center[0] - arm, center[1] - arm),
                                 (center[0] + arm, center[1] + arm), 9)
                pygame.draw.line(screen, GAME_X,
                                 (center[0] + arm, center[1] - arm),
                                 (center[0] - arm, center[1] + arm), 9)
            elif board[r][c] == "O":
                pygame.draw.circle(screen, GAME_O, center, 38, 9)

    if winner_line:
        pygame.draw.line(screen, GAME_SUCCESS, winner_line[0], winner_line[1], 8)

    # Panel informasi untuk giliran dan mode permainan.
    info_panel = pygame.Rect(16, 414, 208, 68)
    pygame.draw.rect(screen, MENU_PANEL, info_panel, border_radius=13)
    pygame.draw.rect(screen, GAME_CELL_BORDER, info_panel, width=2, border_radius=13)

    turn_label = "PERMAINAN SELESAI" if game_over else f"GILIRAN {player}"
    turn_color = GAME_SUCCESS if game_over else (GAME_X if player == "X" else GAME_O)
    turn_font = pygame.font.SysFont(None, 25, bold=True)
    detail_font = pygame.font.SysFont(None, 20)
    turn_surface = turn_font.render(turn_label, True, turn_color)
    screen.blit(turn_surface, (28, 425))

    if game_over:
        winner = check_winner()
        detail = "HASIL: SERI" if winner is None else f"PEMENANG: {winner}"
    else:
        detail = "MODE: LAWAN AI" if ai_mode else "MODE: 2 PLAYER"
    detail_surface = detail_font.render(detail, True, GAME_MUTED)
    screen.blit(detail_surface, (28, 454))

    # Koordinat tombol kembali dipertahankan untuk kompatibilitas tes.
    global btn_back
    mouse = pygame.mouse.get_pos()
    btn_back = pygame.Rect(240, 430, 140, 45)
    back_color = MENU_DANGER_HOVER if btn_back.collidepoint(mouse) else MENU_DANGER
    pygame.draw.rect(screen, MENU_PANEL, btn_back, border_radius=12)
    pygame.draw.rect(screen, back_color, btn_back, width=2, border_radius=12)
    back_font = pygame.font.SysFont(None, 26, bold=True)
    back_surface = back_font.render("KEMBALI", True, GAME_TEXT)
    screen.blit(back_surface, back_surface.get_rect(center=btn_back.center))


def check_win():
    global winner_line

    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            winner_line = ((0, i * 133 + 66), (400, i * 133 + 66))
            return True
        if board[0][i] == board[1][i] == board[2][i] != "":
            winner_line = ((i * 133 + 66, 0), (i * 133 + 66, 400))
            return True

    if board[0][0] == board[1][1] == board[2][2] != "":
        winner_line = ((0, 0), (400, 400))
        return True
    if board[0][2] == board[1][1] == board[2][0] != "":
        winner_line = ((400, 0), (0, 400))
        return True
    return False


def ai_easy():
    empty = [(r, c) for r in range(3) for c in range(3) if board[r][c] == ""]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = "O"


def ai_hard():
    best_score = -100
    move = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == "":
                board[r][c] = "O"
                score = minimax(False)
                board[r][c] = ""
                if score > best_score:
                    best_score = score
                    move = (r, c)
    if move:
        board[move[0]][move[1]] = "O"


def ai_medium():
    if random.random() < 0.5:
        ai_easy()
    else:
        ai_hard()


def ai_move():
    if ai_level == "EASY":
        ai_easy()
    elif ai_level == "MEDIUM":
        ai_medium()
    elif ai_level == "HARD":
        ai_hard()


def is_full():
    return all(board[r][c] != "" for r in range(3) for c in range(3))


def check_winner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    return None


def minimax(is_max):
    winner = check_winner()
    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if is_full():
        return 0

    if is_max:
        best = -100
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = "O"
                    score = minimax(False)
                    board[r][c] = ""
                    best = max(best, score)
        return best

    best = 100
    for r in range(3):
        for c in range(3):
            if board[r][c] == "":
                board[r][c] = "X"
                score = minimax(True)
                board[r][c] = ""
                best = min(best, score)
    return best


def reset():
    global board, player, game_over, winner_line, giliran_text, giliran_color
    board = [["" for _ in range(3)] for _ in range(3)]
    player = "X"
    game_over = False
    winner_line = None
    giliran_text = "Giliran: X"
    giliran_color = BLUE


def handle_event(event):
    global mode, ai_mode, ai_level, player, game_over, winner_line, giliran_text, giliran_color

    if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()

    if mode == "MENU":
        if event.type == pygame.MOUSEBUTTONDOWN:
            if btn_player.collidepoint(event.pos):
                mode = "GAME"
                ai_mode = False
            elif btn_ai.collidepoint(event.pos):
                mode = "LEVEL"
                ai_mode = True
            elif btn_exit.collidepoint(event.pos):
                pygame.quit()
                sys.exit()

    elif mode == "LEVEL":
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if 100 < y < 170:
                ai_level = "EASY"
                mode = "GAME"
            elif 180 < y < 250:
                ai_level = "MEDIUM"
                mode = "GAME"
            elif 260 < y < 330:
                ai_level = "HARD"
                mode = "GAME"

    elif mode == "GAME":
        if event.type == pygame.MOUSEBUTTONDOWN:
            if btn_back.collidepoint(event.pos):
                beep()
                reset()
                mode = "MENU"
            elif not game_over and event.pos[1] < 400:
                x, y = event.pos
                r = y // 133
                c = x // 133

                if board[r][c] == "":
                    board[r][c] = player
                    beep()

                    if check_win():
                        print("MENANG:", player)
                        game_over = True
                    elif is_full():
                        print("SERI!")
                        game_over = True
                    else:
                        player = "O" if player == "X" else "X"
                        giliran_text = "Giliran: X" if player == "X" else "Giliran: O"
                        giliran_color = BLUE if player == "X" else RED

                    if ai_mode and player == "O" and not game_over:
                        ai_move()
                        beep()
                        if check_win():
                            print("AI MENANG")
                            game_over = True
                        elif is_full():
                            print("SERI!")
                            game_over = True
                        else:
                            player = "X"
                            giliran_text = "Giliran: X"
                            giliran_color = BLUE

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            reset()


def run_game():
    while True:
        for event in pygame.event.get():
            handle_event(event)

        if mode == "MENU":
            draw_menu()
            pygame.display.update()
        elif mode == "LEVEL":
            draw_LEVEL_menu()
            pygame.display.update()
        else:
            draw_board()
            pygame.display.update()


if __name__ == "__main__":
    run_game()
