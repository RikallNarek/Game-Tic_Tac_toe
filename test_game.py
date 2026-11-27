import os
import sys

# Deteksi otomatis jenis pengujian yang dipanggil dari argumen CLI
# - Jika menjalankan TestWhitebox: Matikan GUI (headless / dummy driver)
# - Jika menjalankan TestBlackbox: Aktifkan GUI (visual mode) untuk menunjukkan simulasi gambar
running_whitebox = any("TestWhitebox" in arg for arg in sys.argv)
running_blackbox = any("TestBlackbox" in arg for arg in sys.argv)

if running_whitebox:
    os.environ["SDL_VIDEODRIVER"] = "dummy"
    VISUAL_MODE = False
else:
    # Default untuk Blackbox atau eksekusi global: Aktifkan GUI untuk presentasi gambar
    VISUAL_MODE = True

import unittest
from unittest.mock import patch, MagicMock
import pygame

# Memuat modul game
import game


class BaseTicTacToeTest(unittest.TestCase):
    """Kelas dasar untuk menyatukan logika setup dan penggambaran visual."""
    
    def setUp(self):
        # Reset game variables sebelum setiap pengetesan agar statusnya bersih dan terisolasi
        game.reset()
        game.mode = "MENU"
        game.ai_mode = False
        game.ai_level = "EASY"
        
        # Lakukan penggambaran visual awal jika mode visual aktif
        if VISUAL_MODE:
            self.update_visuals()

    def update_visuals(self):
        """Fungsi pembantu untuk me-render status game saat ini ke jendela layar secara real-time."""
        if not VISUAL_MODE:
            return
        
        if game.mode == "MENU":
            game.draw_menu()
        elif game.mode == "LEVEL":
            game.draw_LEVEL_menu()
        elif game.mode == "GAME":
            game.draw_board()
            text_surface = game.FONT.render(game.giliran_text, True, game.giliran_color)
            game.screen.blit(text_surface, (20, 20))
            
        pygame.display.update()
        pygame.time.delay(300)  # Memberikan jeda 300 ms agar simulasi dapat diamati secara jelas oleh mata


# =========================================================================
# 1. WHITEBOX TESTING (Pengujian Struktur & Logika Internal - Tanpa Gambar, Menampilkan Rumus/Logika)
# =========================================================================
class TestWhitebox(BaseTicTacToeTest):

    def test_reset_state(self):
        """Memastikan fungsi reset() membersihkan papan dan mengembalikan status awal."""
        print("\n--- [Whitebox] Menguji Rumus Reset Status Game ---")
        game.board = [["X", "O", "X"], ["", "O", ""], ["X", "", ""]]
        game.player = "O"
        game.game_over = True
        game.winner_line = ((0, 0), (400, 400))

        print(f"Status Sebelum Reset: board={game.board}, player={game.player}")
        game.reset()
        print(f"Status Setelah Reset: board={game.board}, player={game.player} (Wajib 'X')")

        self.assertEqual(game.board, [["" for _ in range(3)] for _ in range(3)])
        self.assertEqual(game.player, "X")
        self.assertFalse(game.game_over)
        self.assertIsNone(game.winner_line)

    def test_is_full(self):
        """Memastikan fungsi is_full() mendeteksi papan penuh dengan benar."""
        print("\n--- [Whitebox] Menguji Rumus Evaluasi Papan Penuh (is_full) ---")
        print("Rumus Logika: all(cell != '' for cell in board)")
        
        # Papan kosong
        print("Kasus 1: Papan Kosong")
        self.assertFalse(game.is_full())

        # Papan setengah terisi
        game.board[0][0] = "X"
        game.board[1][1] = "O"
        print(f"Kasus 2: Papan Terisi Sebagian -> {game.board[0]}")
        self.assertFalse(game.is_full())

        # Papan penuh
        game.board = [
            ["X", "O", "X"],
            ["X", "O", "O"],
            ["O", "X", "X"]
        ]
        print("Kasus 3: Papan Terisi Penuh")
        self.assertTrue(game.is_full())

    def test_check_winner_rows(self):
        """Memastikan check_winner() mendeteksi kemenangan pada baris (horizontal)."""
        print("\n--- [Whitebox] Menguji Rumus Kemenangan Baris (Row Win) ---")
        print("Rumus Logika: board[i][0] == board[i][1] == board[i][2] != ''")
        
        # Baris 0 menang
        game.board = [
            ["X", "X", "X"],
            ["O", "", "O"],
            ["", "", ""]
        ]
        winner = game.check_winner()
        print(f"Papan: {game.board[0]} -> Evaluasi: {game.board[0][0]} == {game.board[0][1]} == {game.board[0][2]} -> Winner: {winner}")
        self.assertEqual(winner, "X")

        # Baris 1 menang
        game.board = [
            ["", "", "X"],
            ["O", "O", "O"],
            ["X", "", ""]
        ]
        winner = game.check_winner()
        print(f"Papan: {game.board[1]} -> Evaluasi: {game.board[1][0]} == {game.board[1][1]} == {game.board[1][2]} -> Winner: {winner}")
        self.assertEqual(winner, "O")

    def test_check_winner_columns(self):
        """Memastikan check_winner() mendeteksi kemenangan pada kolom (vertikal)."""
        print("\n--- [Whitebox] Menguji Rumus Kemenangan Kolom (Column Win) ---")
        print("Rumus Logika: board[0][i] == board[1][i] == board[2][i] != ''")
        
        # Kolom 0 menang
        game.board = [
            ["X", "", "O"],
            ["X", "O", ""],
            ["X", "", ""]
        ]
        winner = game.check_winner()
        print(f"Kolom 0: [{game.board[0][0]}, {game.board[1][0]}, {game.board[2][0]}] -> Winner: {winner}")
        self.assertEqual(winner, "X")

    def test_check_winner_diagonals(self):
        """Memastikan check_winner() mendeteksi kemenangan diagonal."""
        print("\n--- [Whitebox] Menguji Rumus Kemenangan Diagonal ---")
        print("Rumus Diagonal Utama: board[0][0] == board[1][1] == board[2][2] != ''")
        print("Rumus Diagonal Sekunder: board[0][2] == board[1][1] == board[2][0] != ''")
        
        # Diagonal kiri-atas ke kanan-bawah
        game.board = [
            ["X", "O", ""],
            ["", "X", "O"],
            ["", "", "X"]
        ]
        winner = game.check_winner()
        print(f"Diagonal Utama: [{game.board[0][0]}, {game.board[1][1]}, {game.board[2][2]}] -> Winner: {winner}")
        self.assertEqual(winner, "X")

    def test_check_winner_no_winner(self):
        """Memastikan check_winner() menghasilkan None jika belum ada pemenang atau seri."""
        print("\n--- [Whitebox] Menguji Kasus Tanpa Pemenang ---")
        game.board = [
            ["X", "O", "X"],
            ["O", "X", "O"],
            ["O", "X", ""]
        ]
        winner = game.check_winner()
        print(f"Hasil Evaluasi: {winner} (Wajib None)")
        self.assertIsNone(winner)

    def test_check_win_and_winner_line(self):
        """Memastikan check_win() mengembalikan True dan menghitung koordinat garis menang secara akurat."""
        print("\n--- [Whitebox] Menguji Rumus Koordinat Garis Kemenangan (Winner Line) ---")
        game.mode = "GAME"
        
        # Menang baris ke-0
        game.board = [
            ["X", "X", "X"],
            ["", "", ""],
            ["", "", ""]
        ]
        game.check_win()
        print("Rumus Koordinat Horizontal Baris i: Y = i * 133 + 66")
        print(f"Untuk i=0 -> Y = 0 * 133 + 66 = 66 -> Garis: {game.winner_line}")
        self.assertTrue(game.check_win())
        self.assertEqual(game.winner_line, ((0, 66), (400, 66)))

        # Menang kolom ke-1
        game.reset()
        game.mode = "GAME"
        game.board = [
            ["", "O", ""],
            ["", "O", ""],
            ["", "O", ""]
        ]
        game.check_win()
        print("Rumus Koordinat Vertikal Kolom i: X = i * 133 + 66")
        print(f"Untuk i=1 -> X = 1 * 133 + 66 = 199 -> Garis: {game.winner_line}")
        self.assertTrue(game.check_win())
        self.assertEqual(game.winner_line, ((199, 0), (199, 400)))

        # Menang diagonal kiri-ke-kanan
        game.reset()
        game.mode = "GAME"
        game.board = [
            ["X", "", ""],
            ["", "X", ""],
            ["", "", "X"]
        ]
        game.check_win()
        print("Rumus Koordinat Diagonal Kiri-Kanan: ((0, 0), (400, 400))")
        print(f"Hasil Garis: {game.winner_line}")
        self.assertTrue(game.check_win())
        self.assertEqual(game.winner_line, ((0, 0), (400, 400)))

    def test_minimax_scoring(self):
        """Memastikan minimax() mengembalikan skor evaluasi yang tepat untuk status akhir."""
        print("\n--- [Whitebox] Menguji Rumus Evaluasi Skor Minimax ---")
        print("Rumus Skor Akhir: O Menang = +1, X Menang = -1, Seri = 0")
        
        # O menang -> skor 1
        game.board = [
            ["O", "O", "O"],
            ["", "X", ""],
            ["X", "", ""]
        ]
        score_o = game.minimax(is_max=True)
        print(f"Evaluasi O Menang -> Skor Minimax: {score_o}")
        self.assertEqual(score_o, 1)

        # X menang -> skor -1
        game.board = [
            ["X", "O", ""],
            ["", "X", "O"],
            ["", "", "X"]
        ]
        score_x = game.minimax(is_max=False)
        print(f"Evaluasi X Menang -> Skor Minimax: {score_x}")
        self.assertEqual(score_x, -1)

        # Seri -> skor 0
        game.board = [
            ["X", "O", "X"],
            ["X", "O", "O"],
            ["O", "X", "X"]
        ]
        score_draw = game.minimax(is_max=True)
        print(f"Evaluasi Game Seri -> Skor Minimax: {score_draw}")
        self.assertEqual(score_draw, 0)

    def test_ai_easy(self):
        """Memastikan ai_easy() mengisi salah satu sel kosong di papan."""
        print("\n--- [Whitebox] Menguji Rumus Langkah Acak AI Easy ---")
        game.mode = "GAME"
        game.board = [
            ["X", "O", "X"],
            ["O", "X", "O"],
            ["O", "", ""]
        ]
        print(f"Papan Sebelum AI Easy: {game.board[2]}")
        game.ai_easy()
        print(f"Papan Setelah AI Easy: {game.board[2]}")
        o_count = sum(row.count("O") for row in game.board)
        self.assertEqual(o_count, 5)

    def test_ai_hard_winning_move(self):
        """Memastikan AI Hard memilih langkah instan untuk memenangkan game jika ada peluang."""
        print("\n--- [Whitebox] Menguji Rumus AI Hard Winning Move ---")
        game.mode = "GAME"
        game.board = [
            ["O", "O", ""],
            ["X", "", ""],
            ["X", "", ""]
        ]
        print(f"Papan Sebelum AI Jalan: {game.board[0]}")
        game.ai_hard()
        print(f"Papan Setelah AI Jalan (Wajib Isi (0,2)): {game.board[0]}")
        self.assertEqual(game.board[0][2], "O")

    def test_ai_hard_blocking_move(self):
        """Memastikan AI Hard menghalangi kemenangan X."""
        print("\n--- [Whitebox] Menguji Rumus AI Hard Blocking Move ---")
        game.mode = "GAME"
        game.board = [
            ["X", "", ""],
            ["", "X", ""],
            ["O", "", ""]
        ]
        print(f"Papan Sebelum AI Jalan:\n{game.board[0]}\n{game.board[1]}\n{game.board[2]}")
        game.ai_hard()
        print(f"Papan Setelah AI Jalan (Wajib Isi (2,2) untuk Block X):\n{game.board[0]}\n{game.board[1]}\n{game.board[2]}")
        self.assertEqual(game.board[2][2], "O")


# =========================================================================
# 2. BLACKBOX TESTING (Pengujian Fungsionalitas & Transisi Status - Menampilkan Gambar/Simulasi GUI)
# =========================================================================
class TestBlackbox(BaseTicTacToeTest):

    def test_click_menu_2_player(self):
        """Mensimulasikan klik tombol '2 PLAYER' pada layar Menu Utama."""
        self.update_visuals()
        # Koordinat klik dalam batas btn_player (100, 150, 200, 50) -> e.g. x=150, y=170
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 170), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        # Transisi status yang diharapkan
        self.assertEqual(game.mode, "GAME")
        self.assertFalse(game.ai_mode)

    def test_click_menu_lawan_ai(self):
        """Mensimulasikan klik tombol 'LAWAN AI' pada layar Menu Utama."""
        self.update_visuals()
        # Koordinat klik dalam batas btn_ai (100, 230, 200, 50) -> e.g. x=150, y=250
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 250), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        # Transisi status yang diharapkan
        self.assertEqual(game.mode, "LEVEL")
        self.assertTrue(game.ai_mode)

    @patch("sys.exit")
    @patch("pygame.quit")
    def test_click_menu_keluar(self, mock_quit, mock_exit):
        """Mensimulasikan klik tombol 'KELUAR' pada layar Menu Utama."""
        self.update_visuals()
        # Koordinat klik dalam batas btn_exit (100, 310, 200, 50) -> e.g. x=150, y=330
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 330), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        # Harus memanggil fungsi penutup aplikasi
        mock_quit.assert_called_once()
        mock_exit.assert_called_once()

    def test_level_menu_selection(self):
        """Mensimulasikan pemilihan level pada menu pemilihan tingkat kesulitan AI."""
        game.mode = "LEVEL"
        game.ai_mode = True
        self.update_visuals()

        # Klik EASY: y antara 100 dan 170 -> e.g. x=150, y=130
        event_easy = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 130), button=1)
        game.handle_event(event_easy)
        self.update_visuals()
        self.assertEqual(game.ai_level, "EASY")
        self.assertEqual(game.mode, "GAME")

        # Klik MEDIUM: y antara 180 dan 250 -> e.g. x=150, y=200
        game.mode = "LEVEL"
        self.update_visuals()
        event_medium = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 200), button=1)
        game.handle_event(event_medium)
        self.update_visuals()
        self.assertEqual(game.ai_level, "MEDIUM")
        self.assertEqual(game.mode, "GAME")

        # Klik HARD: y antara 260 dan 330 -> e.g. x=150, y=290
        game.mode = "LEVEL"
        self.update_visuals()
        event_hard = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 290), button=1)
        game.handle_event(event_hard)
        self.update_visuals()
        self.assertEqual(game.ai_level, "HARD")
        self.assertEqual(game.mode, "GAME")

    def test_click_game_board_valid(self):
        """Mensimulasikan klik pada sel kosong di papan game."""
        game.mode = "GAME"
        game.ai_mode = False
        game.player = "X"
        self.update_visuals()

        # Klik sel baris 0, kolom 0 -> pos=(50, 50) karena ukuran sel ~133
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(50, 50), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        self.assertEqual(game.board[0][0], "X")
        self.assertEqual(game.player, "O") # Giliran berganti ke O

    def test_click_game_board_invalid_occupied(self):
        """Mensimulasikan klik pada sel yang sudah terisi di papan game."""
        game.mode = "GAME"
        game.ai_mode = False
        game.player = "X"
        game.board[0][0] = "O"
        self.update_visuals()

        # Klik sel baris 0, kolom 0 yang sudah ditempati O
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(50, 50), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        # Sel harus tetap berisi "O" dan giliran player harus tetap "X" (tidak berganti)
        self.assertEqual(game.board[0][0], "O")
        self.assertEqual(game.player, "X")

    def test_click_game_board_invalid_out_of_bounds(self):
        """Mensimulasikan klik di area di luar papan grid (y >= 400)."""
        game.mode = "GAME"
        game.ai_mode = False
        game.player = "X"
        self.update_visuals()

        # Klik di bawah papan grid game (misalnya y=410, tapi bukan area tombol kembali)
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(50, 410), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        # Papan harus tetap kosong, player tetap "X"
        self.assertEqual(game.board, [["" for _ in range(3)] for _ in range(3)])
        self.assertEqual(game.player, "X")

    def test_click_kembali(self):
        """Mensimulasikan klik pada tombol 'KEMBALI' saat bermain."""
        game.mode = "GAME"
        game.board[0][0] = "X"
        game.board[1][1] = "O"
        self.update_visuals()

        # Klik koordinat tombol kembali btn_back (240, 430, 140, 45) -> e.g. x=300, y=450
        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(300, 450), button=1)
        
        game.handle_event(event)
        self.update_visuals()

        # Harus mereset game dan kembali ke menu utama
        self.assertEqual(game.mode, "MENU")
        self.assertEqual(game.board, [["" for _ in range(3)] for _ in range(3)])

    def test_keyboard_reset_button(self):
        """Mensimulasikan penekanan tombol keyboard 'R' untuk mereset game."""
        game.mode = "GAME"
        game.board[0][0] = "X"
        game.board[1][1] = "O"
        self.update_visuals()

        event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_r)
        
        game.handle_event(event)
        self.update_visuals()

        # Papan game harus kosong kembali
        self.assertEqual(game.board, [["" for _ in range(3)] for _ in range(3)])


if __name__ == "__main__":
    unittest.main()
