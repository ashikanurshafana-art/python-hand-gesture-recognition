# Python Hand Gesture Recognition

Aplikasi pengenalan gesture tangan secara *real-time* menggunakan **OpenCV** dan **MediaPipe** yang dilengkapi dengan umpan balik suara (*Text-to-Speech*) berbahasa Indonesia.

## Tujuan

Project ini dibuat untuk mendemonstrasikan implementasi *Computer Vision* dan *Hand Landmark Tracking* secara *real-time* melalui webcam, serta mengintegrasikannya dengan output audio untuk menghasilkan interaksi yang lebih responsif.

## Fitur

- **Deteksi Tangan Real-Time**: Melacak 21 titik *hand landmarks* menggunakan MediaPipe Hands.
- **Klasifikasi Gesture**: Mengenali 4 gesture tangan berbeda:
  - **Tangan Terbuka** → `"Punten"`
  - **Jari Telunjuk Tegak** → `"aing teh"`
  - **Tangan Mengepal** → `"Asikaa"`
  - **Telunjuk + Kelingking** → `"hatur nuhun"`
- **Umpan Balik Visual**: Menampilkan label teks berwarna sesuai gesture pada layar kamera.
- **Umpan Balik Suara (TTS)**: Mengucapkan teks gesture secara otomatis menggunakan `gTTS` dan `pygame` dengan jeda *cooldown* 2 detik agar tidak bertumpuk.

## Teknologi yang Digunakan

- **Python 3**
- **OpenCV (`opencv-python`)** — Pengambilan gambar dari webcam dan rendering visual.
- **MediaPipe (`mediapipe`)** — Deteksi dan pelacakan *landmark* tangan.
- **gTTS (`gTTS`)** — Konversi teks menjadi suara (Google Text-to-Speech).
- **Pygame (`pygame`)** — Pemutaran file audio hasil TTS.

## Struktur Project

```text
python-hand-gesture-recognition/
├── src/
│   └── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Instalasi

1. **Clone repository ini:**
   ```bash
   git clone https://github.com/<username>/python-hand-gesture-recognition.git
   cd python-hand-gesture-recognition
   ```

2. **Buat dan aktifkan virtual environment (opsional, disarankan):**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Install seluruh dependency:**
   ```bash
   pip install -r requirements.txt
   ```

## Cara Menjalankan Program

Pastikan webcam terhubung dan tidak sedang digunakan oleh aplikasi lain, lalu jalankan:

```bash
python src/main.py
```

- Arahkan tangan ke kamera untuk melihat hasil deteksi gesture dan mendengarkan output suara.
- Tekan tombol **`ESC`** untuk menutup aplikasi.
