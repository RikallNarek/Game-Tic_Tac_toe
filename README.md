# Tic Tac Toe PRO - Unit Testing (Whitebox & Blackbox)

Proyek ini adalah implementasi game **Tic Tac Toe PRO** menggunakan **Pygame** di Python, dilengkapi dengan pengujian otomatis (*Unit Testing*) menggunakan metodologi **Whitebox Testing** (pengujian logika internal/struktur) dan **Blackbox Testing** (pengujian antarmuka visual/fungsionalitas).

## 📌 Fitur Game
- Mode 2 Player (lokal).
- Mode Lawan AI dengan 3 tingkat kesulitan (EASY, MEDIUM, HARD).
- AI Hard menggunakan algoritma optimal **Minimax** yang tidak terkalahkan.
- Penambahan tombol **KEMBALI** untuk membatalkan game dan kembali ke Menu Utama.

## 🛠️ Persyaratan Sistem
Pastikan Python dan library Pygame telah terinstal di komputer Anda:
```bash
pip install pygame
```

## 🚀 Cara Menjalankan Game
Untuk memainkan game secara manual, jalankan perintah berikut:
```bash
python game.py
```

## 🧪 Cara Menjalankan Unit Testing

### 1. Menjalankan Seluruh Pengujian (20 Kasus Uji)
```bash
python -m unittest test_game.py
```

### 2. Menjalankan Whitebox Testing Saja (Tanpa GUI/Latar Belakang)
Menguji kebenaran rumus matematika koordinat pemenang, status papan penuh, dan evaluasi skor AI Minimax secara langsung di level kode:
```bash
python -m unittest test_game.TestWhitebox
```

### 3. Menjalankan Blackbox Testing Saja (Menampilkan Simulasi GUI)
Membuka jendela game secara otomatis dan mensimulasikan klik mouse serta navigasi pengguna untuk memastikan fungsionalitas UI berjalan normal:
```bash
python -m unittest test_game.TestBlackbox
```

---

## 📂 Struktur Berkas
- `game.py`: Kode utama permainan yang telah di-refactor agar mendukung modularitas dan testabilitas.
- `test_game.py`: Berkas unit testing yang memisahkan kelas pengujian `TestWhitebox` dan `TestBlackbox`.
- `.gitignore`: Mengabaikan berkas cache biner Python saat diunggah ke repositori.
