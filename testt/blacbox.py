import os
import sys
import unittest
from unittest.mock import patch
import pygame

# Blackbox Testing: Aktifkan GUI agar simulasi interaksi pengguna terlihat secara visual
import game


class TestBlackbox(unittest.TestCase):
    """
    BLACKBOX TESTING - Pengujian Fungsionalitas & Antarmuka Pengguna (UI)
    Fokus: Mensimulasikan input pengguna (klik mouse, keyboard) dan memverifikasi
           transisi layar serta perilaku game dari sudut pandang pengguna.
    Jendela game AKAN muncul secara visual untuk menampilkan simulasi interaksi.
    """

    def setUp(self):
        """Reset semua variabel game dan tampilkan kondisi awal sebelum setiap skenario uji."""
        game.reset()
        game.mode = "MENU"
        game.ai_mode = False
        game.ai_level = "EASY"
        self._render()

    def _render(self):
        """Menggambar kondisi game saat ini ke jendela layar secara real-time."""
        if game.mode == "MENU":
            game.draw_menu()
        elif game.mode == "LEVEL":
            game.draw_LEVEL_menu()
        elif game.mode == "GAME":
            game.draw_board()
            text_surface = game.FONT.render(game.giliran_text, True, game.giliran_color)
            game.screen.blit(text_surface, (20, 20))
        pygame.display.update()
        pygame.time.delay(500)  # Jeda 500ms agar tampilan dapat diamati saat presentasi

    # ------------------------------------------------------------------
    # TC-BB-01: Klik Tombol "2 PLAYER" di Menu Utama
    # ------------------------------------------------------------------
    def test_BB01_click_menu_2_player(self):
        """TC-BB-01: Simulasi klik "2 PLAYER" harus beralih ke mode GAME tanpa AI."""
        print("\n[TC-BB-01] Simulasi Klik Tombol '2 PLAYER' di Menu Utama")
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 170), button=1)
        game.handle_event(event)
        self._render()

        print(f"  mode: {game.mode} (Wajib GAME), ai_mode: {game.ai_mode} (Wajib False)")
        self.assertEqual(game.mode, "GAME")
        self.assertFalse(game.ai_mode)

    # ------------------------------------------------------------------
    # TC-BB-02: Klik Tombol "LAWAN AI" di Menu Utama
    # ------------------------------------------------------------------
    def test_BB02_click_menu_lawan_ai(self):
        """TC-BB-02: Simulasi klik "LAWAN AI" harus beralih ke mode LEVEL dengan ai_mode True."""
        print("\n[TC-BB-02] Simulasi Klik Tombol 'LAWAN AI' di Menu Utama")
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 250), button=1)
        game.handle_event(event)
        self._render()

        print(f"  mode: {game.mode} (Wajib LEVEL), ai_mode: {game.ai_mode} (Wajib True)")
        self.assertEqual(game.mode, "LEVEL")
        self.assertTrue(game.ai_mode)

    # ------------------------------------------------------------------
    # TC-BB-03: Klik Tombol "KELUAR" di Menu Utama
    # ------------------------------------------------------------------
    @patch("sys.exit")
    @patch("pygame.quit")
    def test_BB03_click_menu_keluar(self, mock_quit, mock_exit):
        """TC-BB-03: Simulasi klik "KELUAR" harus memanggil pygame.quit dan sys.exit."""
        print("\n[TC-BB-03] Simulasi Klik Tombol 'KELUAR' di Menu Utama")
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, 330), button=1)
        game.handle_event(event)

        print(f"  pygame.quit() dipanggil: {mock_quit.called} (Wajib True)")
        print(f"  sys.exit()   dipanggil: {mock_exit.called} (Wajib True)")
        mock_quit.assert_called_once()
        mock_exit.assert_called_once()

    # ------------------------------------------------------------------
    # TC-BB-04: Pemilihan Level Kesulitan AI (EASY, MEDIUM, HARD)
    # ------------------------------------------------------------------
    def test_BB04_level_menu_selection(self):
        """TC-BB-04: Simulasi klik pada setiap pilihan level kesulitan AI."""
        print("\n[TC-BB-04] Simulasi Pemilihan Level Kesulitan AI")

        for level_name, y_pos, expected_level in [("MUDAH", 130, "EASY"), ("SEDANG", 200, "MEDIUM"), ("SULIT", 290, "HARD")]:
            game.mode = "LEVEL"
            game.ai_mode = True
            self._render()
            event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(150, y_pos), button=1)
            game.handle_event(event)
            self._render()
            print(f"  Klik '{level_name}' (y={y_pos}) -> ai_level: {game.ai_level} (Wajib {expected_level}), mode: {game.mode} (Wajib GAME)")
            self.assertEqual(game.ai_level, expected_level)
            self.assertEqual(game.mode, "GAME")

    # ------------------------------------------------------------------
    # TC-BB-05: Klik Sel Kosong di Papan Permainan
    # ------------------------------------------------------------------
    def test_BB05_click_valid_board_cell(self):
        """TC-BB-05: Simulasi klik pada sel kosong harus menempatkan simbol dan ganti giliran."""
        print("\n[TC-BB-05] Simulasi Klik Sel Kosong di Papan Permainan")
        game.mode = "GAME"
        game.ai_mode = False
        game.player = "X"
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(50, 50), button=1)
        game.handle_event(event)
        self._render()

        print(f"  board[0][0]: {game.board[0][0]} (Wajib X), player: {game.player} (Wajib O/berganti)")
        self.assertEqual(game.board[0][0], "X")
        self.assertEqual(game.player, "O")

    # ------------------------------------------------------------------
    # TC-BB-06: Klik Sel yang Sudah Terisi (Input Tidak Valid)
    # ------------------------------------------------------------------
    def test_BB06_click_occupied_cell(self):
        """TC-BB-06: Klik sel yang sudah terisi harus diabaikan sistem (tidak ganti giliran)."""
        print("\n[TC-BB-06] Simulasi Klik Sel yang Sudah Terisi (Input Tidak Valid)")
        game.mode = "GAME"
        game.ai_mode = False
        game.player = "X"
        game.board[0][0] = "O"
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(50, 50), button=1)
        game.handle_event(event)
        self._render()

        print(f"  board[0][0]: {game.board[0][0]} (Wajib tetap O), player: {game.player} (Wajib tetap X)")
        self.assertEqual(game.board[0][0], "O")
        self.assertEqual(game.player, "X")

    # ------------------------------------------------------------------
    # TC-BB-07: Klik di Luar Area Papan Permainan
    # ------------------------------------------------------------------
    def test_BB07_click_out_of_bounds(self):
        """TC-BB-07: Klik di luar area papan (y >= 400) tidak boleh mengubah papan."""
        print("\n[TC-BB-07] Simulasi Klik di Luar Area Papan Permainan (y >= 400)")
        game.mode = "GAME"
        game.ai_mode = False
        game.player = "X"
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(50, 410), button=1)
        game.handle_event(event)
        self._render()

        papan_kosong = [["" for _ in range(3)] for _ in range(3)]
        print(f"  Papan masih kosong: {game.board == papan_kosong} (Wajib True)")
        self.assertEqual(game.board, papan_kosong)
        self.assertEqual(game.player, "X")

    # ------------------------------------------------------------------
    # TC-BB-08: Klik Tombol "KEMBALI" saat Bermain
    # ------------------------------------------------------------------
    def test_BB08_click_kembali_button(self):
        """TC-BB-08: Klik tombol KEMBALI harus mereset papan dan kembali ke Menu Utama."""
        print("\n[TC-BB-08] Simulasi Klik Tombol 'KEMBALI' saat Bermain")
        game.mode = "GAME"
        game.board[0][0] = "X"
        game.board[1][1] = "O"
        self._render()

        event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=(300, 450), button=1)
        game.handle_event(event)
        self._render()

        papan_kosong = [["" for _ in range(3)] for _ in range(3)]
        print(f"  mode: {game.mode} (Wajib MENU), papan kosong: {game.board == papan_kosong} (Wajib True)")
        self.assertEqual(game.mode, "MENU")
        self.assertEqual(game.board, papan_kosong)

    # ------------------------------------------------------------------
    # TC-BB-09: Tekan Tombol Keyboard 'R' untuk Reset
    # ------------------------------------------------------------------
    def test_BB09_keyboard_reset(self):
        """TC-BB-09: Penekanan tombol keyboard 'R' harus mereset papan permainan."""
        print("\n[TC-BB-09] Simulasi Tekan Keyboard 'R' untuk Reset Papan")
        game.mode = "GAME"
        game.board[0][0] = "X"
        game.board[1][1] = "O"
        self._render()

        event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_r)
        game.handle_event(event)
        self._render()

        papan_kosong = [["" for _ in range(3)] for _ in range(3)]
        print(f"  Papan setelah tekan R: {game.board == papan_kosong} (Wajib True/Kosong)")
        self.assertEqual(game.board, papan_kosong)


if __name__ == "__main__":
    unittest.main(verbosity=2)
