# Materi Mengajar Penalaran Umum — Brain Academy by Ruangguru

Kumpulan bahan ajar, slide presentasi interaktif, bank soal bertimer, dan modul microteaching **Penalaran Umum (SNBT)** yang ditata agar mudah dicari dan langsung siap dipakai mengajar.

## Cara Paling Cepat Membuka Materi

1. **Buka [`index.html`](index.html)** (klik ganda langsung di File Explorer / browser) untuk membuka **Beranda Materi** dengan tombol 1-klik ke semua slide & PDF, atau
2. Masuk langsung ke folder **[`Materi/`](Materi/)** dan pilih nomor materi yang ingin diajarkan.

## Daftar Isi Folder `Materi/`

| No | Folder Materi | Isi Siap Pakai |
| :---: | :--- | :--- |
| **01** | `Materi/01 - Penalaran Deduktif (Pertemuan 07)/` | Slide Presentasi HTML Interaktif (7 bagian materi, 53 slide, 35 soal, 45 ⭐) |
| **02** | `Materi/02 - Penalaran Induktif (Pertemuan 08)/` | Slide Presentasi HTML Interaktif (6 bagian materi visual, 43 slide, 30 soal, 30 ⭐) |
| **03** | `Materi/03 - Penalaran Kuantitatif (Pertemuan 09)/` | Slide Presentasi HTML Interaktif (5 pilar materi visual, 41 slide, 30 soal, 30 ⭐) |
| **04** | `Materi/04 - Bank Soal UTBK SNBT (29 Soal)/` | Slide Interaktif HTML (Easy → Medium → Hard), Presentasi PDF & PPTX, plus `Bahan Referensi/` (soal asli PDF & ekstraksi teks) |
| **05** | `Materi/05 - Microteaching Silogisme/` | Modul Ajar PDF, Slide & Naskah Papan Tulis (PDF & PPTX), serta `Gambar Papan Tulis/` (Papan 1–3) |

## Ringkasan Struktur Folder

```text
RuangGuru-BAC-PU/
├── index.html          # Beranda Materi (menu utama 1-klik untuk semua bahan ajar)
├── Materi/             # Semua file siap pakai mengajar (HTML, PDF, PPTX, Referensi)
├── README.md           # Panduan ringkas ini
└── _generator/         # Folder teknis (skrip Python, aset logo, & sumber pembuat slide)
```

---

<details>
<summary><b>Catatan Teknis (Khusus Jika Ingin Membangun Ulang Slide)</b></summary>

Seluruh kode sumber, aset, dan skrip build disimpan terpisah di dalam folder `_generator/` agar folder utama tetap bersih.

```powershell
# Bangun ulang semua slide interaktif HTML + Beranda (index.html)
.\.venv\Scripts\python.exe _generator\scripts\build_all.py --html

# Bangun ulang materi tertentu
.\.venv\Scripts\python.exe _generator\scripts\build_all.py --deduktif
.\.venv\Scripts\python.exe _generator\scripts\build_all.py --induktif
.\.venv\Scripts\python.exe _generator\scripts\build_all.py --kuantitatif
.\.venv\Scripts\python.exe _generator\scripts\build_all.py --portal

# Bangun ulang seluruh modul termasuk PDF & PPTX
.\.venv\Scripts\python.exe _generator\scripts\build_all.py --all
```

</details>
