import os
import sys

# Whitebox Testing: Berjalan tanpa GUI (headless) karena hanya menguji logika internal & rumus
os.environ["SDL_VIDEODRIVER"] = "dummy"

import unittest
import pygame
import game


class TestWhitebox(unittest.TestCase):
    """
    WHITEBOX TESTING - Pengujian Struktur & Logika Internal Kode
    Fokus: Menguji fungsi, algoritma, dan rumus matematika di dalam kode secara langsung.
    Tidak memerlukan tampilan GUI karena hanya memeriksa nilai kembalian fungsi.
    """

    def setUp(self):
        """Reset semua variabel game sebelum setiap skenario uji."""
        game.reset()
        game.mode = "MENU"
        game.ai_mode = False
        game.ai_level = "EASY"

    # ------------------------------------------------------------------
    # TC-WB-01: Pengujian Fungsi Reset Status Game
    # ------------------------------------------------------------------
    def test_WB01_reset_state(self):
        """TC-WB-01: Memastikan fungsi reset() mengembalikan semua variabel ke kondisi awal."""
        print("\n[TC-WB-01] Menguji Fungsi Reset Status Game")
        game.board = [["X", "O", "X"], ["", "O", ""], ["X", "", ""]]
        game.player = "O"
        game.game_over = True
        game.winner_line = ((0, 0), (400, 400))
        print(f"  Sebelum reset -> player: {game.player}, game_over: {game.game_over}")

        game.reset()
        print(f"  Setelah reset -> player: {game.player} (Wajib X), game_over: {game.game_over} (Wajib False)")

        self.assertEqual(game.board, [["" for _ in range(3)] for _ in range(3)])
        self.assertEqual(game.player, "X")
        self.assertFalse(game.game_over)
        self.assertIsNone(game.winner_line)
        self.assertEqual(game.giliran_text, "Giliran: X")

    # ------------------------------------------------------------------
    # TC-WB-02: Pengujian Fungsi Deteksi Papan Penuh
    # ------------------------------------------------------------------
    def test_WB02_is_full(self):
        """TC-WB-02: Memastikan is_full() mendeteksi kondisi papan penuh dengan benar."""
        print("\n[TC-WB-02] Menguji Rumus Deteksi Papan Penuh")
        print("  Rumus Logika: all(board[r][c] != '' for r in range(3) for c in range(3))")

        print("  Kasus 1: Papan Kosong -> Wajib False")
        self.assertFalse(game.is_full())

        game.board[0][0] = "X"
        game.board[1][1] = "O"
        print(f"  Kasus 2: Papan Sebagian Terisi -> Wajib False")
        self.assertFalse(game.is_full())

        game.board = [["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]
        print("  Kasus 3: Papan Penuh -> Wajib True")
        self.assertTrue(game.is_full())

    # ------------------------------------------------------------------
    # TC-WB-03: Pengujian Deteksi Kemenangan Baris (Horizontal)
    # ------------------------------------------------------------------
    def test_WB03_check_winner_rows(self):
        """TC-WB-03: Memastikan check_winner() mendeteksi kemenangan baris secara akurat."""
        print("\n[TC-WB-03] Menguji Rumus Kemenangan Baris (Horizontal)")
        print("  Rumus Logika: board[i][0] == board[i][1] == board[i][2] != ''")

        game.board = [["X", "X", "X"], ["O", "", "O"], ["", "", ""]]
        winner = game.check_winner()
        print(f"  Baris 0 -> {game.board[0]} -> Pemenang: {winner} (Wajib X)")
        self.assertEqual(winner, "X")

        game.board = [["", "", "X"], ["O", "O", "O"], ["X", "", ""]]
        winner = game.check_winner()
        print(f"  Baris 1 -> {game.board[1]} -> Pemenang: {winner} (Wajib O)")
        self.assertEqual(winner, "O")

    # ------------------------------------------------------------------
    # TC-WB-04: Pengujian Deteksi Kemenangan Kolom (Vertikal)
    # ------------------------------------------------------------------
    def test_WB04_check_winner_columns(self):
        """TC-WB-04: Memastikan check_winner() mendeteksi kemenangan kolom secara akurat."""
        print("\n[TC-WB-04] Menguji Rumus Kemenangan Kolom (Vertikal)")
        print("  Rumus Logika: board[0][i] == board[1][i] == board[2][i] != ''")

        game.board = [["X", "", "O"], ["X", "O", ""], ["X", "", ""]]
        winner = game.check_winner()
        print(f"  Kolom 0 -> [{game.board[0][0]}, {game.board[1][0]}, {game.board[2][0]}] -> Pemenang: {winner} (Wajib X)")
        self.assertEqual(winner, "X")

        game.board = [["", "X", "O"], ["X", "", "O"], ["", "", "O"]]
        winner = game.check_winner()
        print(f"  Kolom 2 -> [{game.board[0][2]}, {game.board[1][2]}, {game.board[2][2]}] -> Pemenang: {winner} (Wajib O)")
        self.assertEqual(winner, "O")

    # ------------------------------------------------------------------
    # TC-WB-05: Pengujian Deteksi Kemenangan Diagonal
    # ------------------------------------------------------------------
    def test_WB05_check_winner_diagonals(self):
        """TC-WB-05: Memastikan check_winner() mendeteksi kemenangan diagonal secara akurat."""
        print("\n[TC-WB-05] Menguji Rumus Kemenangan Diagonal")
        print("  Diagonal Utama   : board[0][0] == board[1][1] == board[2][2] != ''")
        print("  Diagonal Sekunder: board[0][2] == board[1][1] == board[2][0] != ''")

        game.board = [["X", "O", ""], ["", "X", "O"], ["", "", "X"]]
        winner = game.check_winner()
        print(f"  Diagonal Utama -> [{game.board[0][0]}, {game.board[1][1]}, {game.board[2][2]}] -> Pemenang: {winner} (Wajib X)")
        self.assertEqual(winner, "X")

        game.board = [["O", "X", "O"], ["X", "O", ""], ["O", "", "X"]]
        winner = game.check_winner()
        print(f"  Diagonal Sekunder -> [{game.board[0][2]}, {game.board[1][1]}, {game.board[2][0]}] -> Pemenang: {winner} (Wajib O)")
        self.assertEqual(winner, "O")

    # ------------------------------------------------------------------
    # TC-WB-06: Pengujian Kondisi Tanpa Pemenang (Seri)
    # ------------------------------------------------------------------
    def test_WB06_check_winner_no_winner(self):
        """TC-WB-06: Memastikan check_winner() menghasilkan None jika belum ada pemenang."""
        print("\n[TC-WB-06] Menguji Kondisi Tanpa Pemenang (Seri / Belum Selesai)")
        game.board = [["X", "O", "X"], ["O", "X", "O"], ["O", "X", ""]]
        winner = game.check_winner()
        print(f"  Hasil Evaluasi: {winner} (Wajib None)")
        self.assertIsNone(winner)

    # ------------------------------------------------------------------
    # TC-WB-07: Pengujian Koordinat Garis Kemenangan (check_win)
    # ------------------------------------------------------------------
    def test_WB07_check_win_winner_line(self):
        """TC-WB-07: Memastikan check_win() menghasilkan koordinat garis menang yang tepat."""
        print("\n[TC-WB-07] Menguji Rumus Koordinat Garis Kemenangan (winner_line)")
        game.mode = "GAME"

        game.board = [["X", "X", "X"], ["", "", ""], ["", "", ""]]
        game.check_win()
        print(f"  Rumus Baris i=0: Y = 0*133+66 = 66 -> Garis: {game.winner_line}")
        self.assertEqual(game.winner_line, ((0, 66), (400, 66)))

        game.reset()
        game.mode = "GAME"
        game.board = [["", "O", ""], ["", "O", ""], ["", "O", ""]]
        game.check_win()
        print(f"  Rumus Kolom i=1: X = 1*133+66 = 199 -> Garis: {game.winner_line}")
        self.assertEqual(game.winner_line, ((199, 0), (199, 400)))

        game.reset()
        game.mode = "GAME"
        game.board = [["X", "", ""], ["", "X", ""], ["", "", "X"]]
        game.check_win()
        print(f"  Diagonal Kiri-Kanan: ((0,0),(400,400)) -> Garis: {game.winner_line}")
        self.assertEqual(game.winner_line, ((0, 0), (400, 400)))

    # ------------------------------------------------------------------
    # TC-WB-08: Pengujian Skor Evaluasi Algoritma Minimax
    # ------------------------------------------------------------------
    def test_WB08_minimax_scoring(self):
        """TC-WB-08: Memastikan minimax() menghasilkan skor evaluasi yang tepat."""
        print("\n[TC-WB-08] Menguji Rumus Skor Algoritma Minimax")
        print("  Rumus Skor: O Menang = +1 | X Menang = -1 | Seri = 0")

        game.board = [["O", "O", "O"], ["", "X", ""], ["X", "", ""]]
        score = game.minimax(is_max=True)
        print(f"  O Menang -> Skor Minimax: {score} (Wajib +1)")
        self.assertEqual(score, 1)

        game.board = [["X", "O", ""], ["", "X", "O"], ["", "", "X"]]
        score = game.minimax(is_max=False)
        print(f"  X Menang -> Skor Minimax: {score} (Wajib -1)")
        self.assertEqual(score, -1)

        game.board = [["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]
        score = game.minimax(is_max=True)
        print(f"  Seri -> Skor Minimax: {score} (Wajib 0)")
        self.assertEqual(score, 0)

    # ------------------------------------------------------------------
    # TC-WB-09: Pengujian Langkah Acak AI Easy
    # ------------------------------------------------------------------
    def test_WB09_ai_easy_random_move(self):
        """TC-WB-09: Memastikan ai_easy() memilih salah satu sel kosong secara acak."""
        print("\n[TC-WB-09] Menguji Langkah Acak AI Easy (ai_easy)")
        game.mode = "GAME"
        game.board = [["X", "O", "X"], ["O", "X", "O"], ["O", "", ""]]
        print(f"  Papan Sebelum AI Easy: {game.board[2]}")
        game.ai_easy()
        o_count = sum(row.count("O") for row in game.board)
        print(f"  Papan Setelah AI Easy: {game.board[2]} -> Jumlah O: {o_count} (Wajib 5)")
        self.assertEqual(o_count, 5)

    # ------------------------------------------------------------------
    # TC-WB-10: Pengujian AI Hard - Langkah Menang Instan
    # ------------------------------------------------------------------
    def test_WB10_ai_hard_winning_move(self):
        """TC-WB-10: Memastikan ai_hard() mengambil langkah kemenangan instan jika ada peluang."""
        print("\n[TC-WB-10] Menguji AI Hard - Langkah Menang Instan")
        game.mode = "GAME"
        game.board = [["O", "O", ""], ["X", "", ""], ["X", "", ""]]
        print(f"  Papan Sebelum: {game.board[0]} -> AI harus mengisi (0,2)")
        game.ai_hard()
        print(f"  Papan Setelah: {game.board[0]} -> board[0][2] = {game.board[0][2]} (Wajib O)")
        self.assertEqual(game.board[0][2], "O")

    # ------------------------------------------------------------------
    # TC-WB-11: Pengujian AI Hard - Langkah Menghalangi Lawan
    # ------------------------------------------------------------------
    def test_WB11_ai_hard_blocking_move(self):
        """TC-WB-11: Memastikan ai_hard() menghalangi kemenangan pemain X."""
        print("\n[TC-WB-11] Menguji AI Hard - Langkah Blocking (Menghalangi X Menang)")
        game.mode = "GAME"
        game.board = [["X", "", ""], ["", "X", ""], ["O", "", ""]]
        print(f"  Papan Sebelum:\n  {game.board[0]}\n  {game.board[1]}\n  {game.board[2]}")
        game.ai_hard()
        print(f"  Papan Setelah:\n  {game.board[0]}\n  {game.board[1]}\n  {game.board[2]}")
        print(f"  board[2][2] = {game.board[2][2]} (Wajib O agar X tidak menang)")
        self.assertEqual(game.board[2][2], "O")


if __name__ == "__main__":
    unittest.main(verbosity=2)
