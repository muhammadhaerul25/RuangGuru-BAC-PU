# RuangGuru — Brain Academy Penalaran Umum (`RuangGuru-BAC-PU`)

Repositori materi pembelajaran dan slide interaktif **Penalaran Umum (PU)** untuk kelas Brain Academy – Ruangguru.

## Struktur Proyek

```text
RuangGuru-BAC-PU/
├── index.html                                  # Entrypoint web interaktif (GitHub Pages)
├── requirements.txt                            # Dependensi Python
├── assets/
│   └── ruangguru_logo.png                      # Aset logo Ruangguru
├── data/
│   ├── source/
│   │   └── TS-0X4L6GF1_UTBK_SNBT_Reg3_PU_2026_2027_Raw.pdf
│   └── extracted/
│       └── TS-0X4L6GF1_Bank_Soal_Ekstraksi.md  # Ekstraksi teks & tabel indeks 29 soal
├── scripts/
│   └── build_all.py                            # Runner build + verifikasi terpadu
├── src/
│   ├── bank_soal/                              # Generator Bank Soal TS-0X4L6GF1
│   │   ├── data.py                             # 29 soal (Easy -> Medium -> Hard), alur sesi, transisi
│   │   ├── build_interactive.py                # Pembangun HTML interaktif (90 panel)
│   │   └── build_slides.py                     # Pembangun PDF & PPTX (89 slide)
│   └── silogisme/                              # Generator Microteaching Silogisme
│       ├── board.py, svgkit.py, style.css
│       ├── pages1.py .. pages4.py, pages_script.py, questions.py
│       ├── build_pdf.py, build_slides.py
│       └── check_layout.py, logic_check.py, shot.py
└── output/
    ├── bank_soal/
    │   ├── TS-0X4L6GF1_Bank_Soal_Interactive.html
    │   ├── TS-0X4L6GF1_Bank_Soal_Slides.pdf
    │   └── TS-0X4L6GF1_Bank_Soal_Slides.pptx
    └── silogisme/
        ├── PU_Silogisme_Slides_Whiteboard_Script.pdf
        ├── PU_Silogisme_Slides_Whiteboard_Script.pptx
        ├── PU_Silogisme_Teaching_Material.pdf
        └── board_state{1,2,3}.{png,svg}
```

## Konvensi Penamaan File
- **`TS-0X4L6GF1_Bank_Soal_*`**: Seluruh artefak paket Bank Soal UTBK/SNBT Reg 3 Penalaran Umum 2026/2027.
- **`PU_Silogisme_*`**: Seluruh artefak materi microteaching Penalaran Umum: Silogisme.
- **`src/<modul>/`**: Dipisahkan menurut modul (`bank_soal` dan `silogisme`) agar tidak bercampur.

## Cara Build & Verifikasi

```powershell
# Build & verifikasi Bank Soal (HTML interaktif, PDF 89 slide, PPTX 89 slide, Markdown)
.\.venv\Scripts\python.exe scripts\build_all.py

# Build seluruh modul (Bank Soal + Silogisme)
.\.venv\Scripts\python.exe scripts\build_all.py --all
```

## Fitur Utama Bank Soal Interaktif (`index.html`)
- **Urutan Berjenjang:** 29 soal terurut **Easy (10) → Medium (12) → Hard (7)**.
- **Alur Kelas / Layar TV:** Cover → Panduan Sesi → Slide Transisi Kreatif → Slide Soal (Timer Adaptif 35 detik – 3 menit) → Pilih Opsi → Klik **`Jawab`** → Tampil Benar/Salah & Pembahasan → Tombol **`Soal Selanjutnya`**.
- **Kontrol Mengajar:** *Auto-Timer*, *Mode Teks TV Besar*, *Suara*, *Layar Penuh*, *Tandai Ragu (`F`)*, *Drawer Filter Level*, *Reveal Bertahap*, dan *Ringkasan Analitik Skor*.
