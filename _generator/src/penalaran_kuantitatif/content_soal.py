# -*- coding: utf-8 -*-
"""Data Lengkap 30 Soal (Kuis 1–5 · 1 ⭐/soal = 30 ⭐) — Penalaran Kuantitatif Pertemuan ke-09.
Sumber: Bank Aktivitas Siswa & Panduan Mengajar — Brain Academy by Ruangguru.
Setiap soal dilengkapi timer adaptif, kunci jawaban, inti konsep, 3 langkah pembahasan, dan analisis opsi A–E.
Catatan: 4 tabel pada Kuis 4 menggunakan tabel 4 baris yang bersih sesuai Panduan Mengajar.
"""


def _f(num: str, den: str) -> str:
    """Render pecahan vertikal rapi (stacked fraction) untuk teks soal & opsi."""
    return f'<span class="frac"><span class="fn">{num}</span><span class="fd">{den}</span></span>'


def _mf(whole: str, num: str, den: str) -> str:
    """Render pecahan campuran rapi (mis. 4 1/2)."""
    return f'<span class="mnum">{whole}{_f(num, den)}</span>'


def _tbl(h1: str, h2: str, rows: list[tuple[str, str]]) -> str:
    """Render tabel data 2 kolom yang bersih untuk Kuis 4."""
    body = "".join(f"<tr><td>{k}</td><td class='num'>{v}</td></tr>" for k, v in rows)
    return (
        f'<div class="q-tbl-wrap"><table class="q-tbl">'
        f"<thead><tr><th>{h1}</th><th class='num'>{h2}</th></tr></thead>"
        f"<tbody>{body}</tbody></table></div>"
    )


QUESTIONS = {
    # =========================================================================
    # KUIS 1 — OPERASI HITUNG DASAR (9 SOAL · 1 ⭐)
    # =========================================================================
    "K1-01": {
        "id": "K1-01",
        "source_quiz": "Kuis 1",
        "source_num": 1,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 40,
        "category": "Operasi Hitung Campuran · Prioritas KaBaTaKu",
        "stem": 'Hasil dari <span class="math-inl">64 &minus; 18 &times; 2 + 36 &divide; 4</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "37",
            "B": "31",
            "C": "41",
            "D": "55",
            "E": "101",
        },
        "answer": "A",
        "key_concept": "Patuhi prioritas urutan operasi (KaBaTaKu): kerjakan perkalian (×) dan pembagian (÷) terlebih dahulu sebelum pengurangan (−) dan penjumlahan (+).",
        "steps": [
            ("Kerjakan Perkalian & Pembagian Dulu", "<code>18 × 2 = 36</code> dan <code>36 ÷ 4 = 9</code>."),
            ("Substitusi ke Bentuk Awal", "Persamaan menjadi <code>64 − 36 + 9</code>."),
            ("Hitung dari Kiri ke Kanan", "<code>64 − 36 = 28</code>, lalu <code>28 + 9 = <b>37</b></code> (<b>Opsi A</b>)."),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat! 64 − 36 + 9 = 28 + 9 = 37."),
            "B": ("salah", "Terjadi kesalahan hitung saat mengurangi atau menambah (+3 bukan +9)."),
            "C": ("salah", "Bukan hasil 64 − 36 + 9; selisih 4 lebih besar dari jawaban benar."),
            "D": ("salah", "Jebakan salah membagi atau mengabaikan pengurangan penuh 18 × 2."),
            "E": ("salah", "Jebakan mengabaikan prioritas operasi (menghitung langsung dari kiri ke kanan: (64−18)×2+9 = 101)."),
        },
    },
    "K1-02": {
        "id": "K1-02",
        "source_quiz": "Kuis 1",
        "source_num": 2,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Operasi Pecahan Biasa · Samakan Penyebut",
        "stem": f'Nilai dari <span class="math-inl">{_f("3","4")} + {_f("5","6")} &minus; {_f("1","3")}</span> adalah ....',
        "prompt": "",
        "options": {
            "A": _f("7", "12"),
            "B": _f("5", "4"),
            "C": _f("11", "12"),
            "D": _f("17", "12"),
            "E": _f("19", "12"),
        },
        "answer": "B",
        "key_concept": "Samakan penyebut menggunakan KPK dari 4, 6, dan 3 yaitu 12, operasikan pembilangnya, lalu sederhanakan hasil akhir.",
        "steps": [
            ("Samakan Penyebut ke KPK = 12", f"{_f('3','4')} = {_f('9','12')}, {_f('5','6')} = {_f('10','12')}, dan {_f('1','3')} = {_f('4','12')}."),
            ("Hitung Pembilang", f"{_f('9 + 10 − 4','12')} = {_f('15','12')}."),
            ("Sederhanakan Pecahan", f"Bagi pembilang dan penyebut dengan 3 → <b>{_f('5','4')}</b> (<b>Opsi B</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Salah menjumlahkan pembilang (seperti 9 + 10 − 12 = 7/12)."),
            "B": ("benar", "Tepat! 9/12 + 10/12 − 4/12 = 15/12 = 5/4."),
            "C": ("salah", "Terjadi kesalahan operasi tanda atau konversi 1/3."),
            "D": ("salah", "Salah mengonversi 1/3 menjadi 2/12 sehingga 19 − 2 = 17/12."),
            "E": ("salah", "Lupa mengurangkan 1/3 (berhenti di 9/12 + 10/12 = 19/12)."),
        },
    },
    "K1-03": {
        "id": "K1-03",
        "source_quiz": "Kuis 1",
        "source_num": 3,
        "stars": 1,
        "section": 1,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Operasi Campuran · Pecahan, Desimal & Persen",
        "stem": f'Hasil dari <span class="math-inl">{_f("2","5")} &times; 1,25 + 30% &times; 0,6</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "0,58",
            "B": "0,62",
            "C": "0,68",
            "D": "0,72",
            "E": "0,78",
        },
        "answer": "C",
        "key_concept": "Ubah semua bilangan ke bentuk yang sama (desimal) karena seluruh opsi jawaban berbentuk desimal, lalu hitung kedua perkalian sebelum dijumlahkan.",
        "steps": [
            ("Ubah Semua ke Desimal", f"{_f('2','5')} = <code>0,4</code> dan <code>30% = 0,3</code>."),
            ("Hitung Masing-Masing Perkalian", "<code>0,4 × 1,25 = 0,5</code> dan <code>0,3 × 0,6 = 0,18</code>."),
            ("Jumlahkan Hasil Akhir", "<code>0,5 + 0,18 = <b>0,68</b></code> (<b>Opsi C</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Salah hitung 0,3 × 0,6 dianggap 0,08 sehingga 0,5 + 0,08 = 0,58."),
            "B": ("salah", "Salah mengalikan 0,4 × 1,25 atau salah penjumlahan desimal."),
            "C": ("benar", "Tepat! 0,50 + 0,18 = 0,68."),
            "D": ("salah", "Kesalahan konversi pecahan atau persen."),
            "E": ("salah", "Salah hitung 0,5 + 0,28 = 0,78."),
        },
    },
    "K1-04": {
        "id": "K1-04",
        "source_quiz": "Kuis 1",
        "source_num": 4,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Operasi Desimal · Tanda Kurung & Pembagian",
        "stem": 'Hasil dari <span class="math-inl">(1,2 + 0,45) &divide; 0,15</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "9",
            "B": "10",
            "C": "12",
            "D": "11",
            "E": "15",
        },
        "answer": "D",
        "key_concept": "Kerjakan operasi di dalam tanda kurung terlebih dahulu, lalu hilangkan koma pada pembagian desimal dengan mengalikan pembilang dan penyebut dengan 100.",
        "steps": [
            ("Hitung Dalam Kurung", "<code>1,2 + 0,45 = 1,20 + 0,45 = 1,65</code>."),
            ("Hilangkan Koma (×100)", "<code>1,65 ÷ 0,15 = 165 ÷ 15</code>."),
            ("Hitung Pembagian", "<code>15 × 10 = 150</code>, sisa <code>15</code> → <code>165 ÷ 15 = <b>11</b></code> (<b>Opsi D</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "15 × 9 = 135, bukan 165."),
            "B": ("salah", "15 × 10 = 150, masih kurang 15."),
            "C": ("salah", "15 × 12 = 180, melebihi 165."),
            "D": ("benar", "Tepat! 1,65 ÷ 0,15 = 165 ÷ 15 = 11."),
            "E": ("salah", "Jebakan 15 × 15 = 225 atau mengabaikan tanda kurung (1,2 + 0,45÷0,15 = 4,2)."),
        },
    },
    "K1-05": {
        "id": "K1-05",
        "source_quiz": "Kuis 1",
        "source_num": 5,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 40,
        "category": "Membandingkan Bilangan · Pecahan, Desimal & Persen",
        "stem": "Bilangan yang paling besar adalah ....",
        "prompt": "",
        "options": {
            "A": "0,72",
            "B": _f("7", "10"),
            "C": "68%",
            "D": "0,705",
            "E": _f("3", "4"),
        },
        "answer": "E",
        "key_concept": "Untuk membandingkan bilangan yang berbeda bentuk, ubah semuanya ke satu bentuk yang sama (desimal 3 angka di belakang koma) agar tidak tertipu jumlah digit.",
        "steps": [
            ("Ubah Semua Opsi ke Desimal", f"A = <code>0,720</code> · B = {_f('7','10')} = <code>0,700</code> · C = <code>68% = 0,680</code> · D = <code>0,705</code> · E = {_f('3','4')} = <code>0,750</code>."),
            ("Bandingkan Nilai Terbesar", "Urutan dari kecil ke besar: <code>0,680 &lt; 0,700 &lt; 0,705 &lt; 0,720 &lt; <b>0,750</b></code>."),
            ("Pilih Jawaban", f"Bilangan paling besar adalah <b>{_f('3','4')}</b> = 0,75 (<b>Opsi E</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "0,72 masih lebih kecil daripada 3/4 (0,75)."),
            "B": ("salah", "7/10 = 0,70, lebih kecil dari 0,75."),
            "C": ("salah", "68% = 0,68, justru merupakan bilangan paling kecil di antara semua opsi."),
            "D": ("salah", "Jebakan jumlah digit: 0,705 tampak panjang tetapi nilainya lebih kecil dari 0,72 maupun 0,75."),
            "E": ("benar", "Tepat! 3/4 = 0,75 adalah nilai terbesar."),
        },
    },
    "K1-06": {
        "id": "K1-06",
        "source_quiz": "Kuis 1",
        "source_num": 6,
        "stars": 1,
        "section": 1,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Operasi Campuran · Persen, Pecahan & Desimal",
        "stem": f'Hasil dari <span class="math-inl">25% &times; 48 + {_f("3","5")} &times; 30 &minus; 0,4 &times; 20</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "22",
            "B": "18",
            "C": "20",
            "D": "24",
            "E": "26",
        },
        "answer": "A",
        "key_concept": "Pecah ekspresi menjadi tiga kelompok perkalian terpisah, ubah 25% menjadi ¼ untuk menyederhanakan cepat, lalu gabungkan hasilnya.",
        "steps": [
            ("Hitung Tiap Kelompok Perkalian", f"<code>25% × 48 = ¼ × 48 = 12</code> ; <code>{_f('3','5')} × 30 = 3 × 6 = 18</code> ; <code>0,4 × 20 = 8</code>."),
            ("Gabungkan Sesuai Tanda Operasi", "Persamaan menjadi <code>12 + 18 − 8</code>."),
            ("Hitung Hasil Akhir", "<code>30 − 8 = <b>22</b></code> (<b>Opsi A</b>)."),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat! 12 + 18 − 8 = 22."),
            "B": ("salah", "Salah hitung salah satu suku (misalnya 3/5 × 30 dikira 14)."),
            "C": ("salah", "Kurang 2 dari hasil sebenarnya 22."),
            "D": ("salah", "Lebih 2 dari hasil sebenarnya 22."),
            "E": ("salah", "Salah hitung 0,4 × 20 dikira 4 sehingga 30 − 4 = 26."),
        },
    },
    "K1-07": {
        "id": "K1-07",
        "source_quiz": "Kuis 1",
        "source_num": 7,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Akar Kuadrat, Pangkat & Operasi Campuran",
        "stem": 'Hasil dari <span class="math-inl">&radic;81 + 3<sup>2</sup> &times; 2 &minus; 20 &divide; 4</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "20",
            "B": "22",
            "C": "24",
            "D": "18",
            "E": "26",
        },
        "answer": "B",
        "key_concept": "Hitung nilai akar dan pangkat terlebih dahulu (√81 = 9 dan 3² = 9), lanjutkan dengan perkalian dan pembagian, baru tambah dan kurang.",
        "steps": [
            ("Hitung Akar & Pangkat Dulu", "<code>√81 = 9</code> dan <code>3² = 9</code> (ingat: 3² = 3×3, bukan 3×2!)."),
            ("Kerjakan Kali & Bagi", "<code>9 × 2 = 18</code> dan <code>20 ÷ 4 = 5</code>."),
            ("Gabungkan Hasil Akhir", "<code>9 + 18 − 5 = 27 − 5 = <b>22</b></code> (<b>Opsi B</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Kurang 2 dari hasil benar 22."),
            "B": ("benar", "Tepat! 9 + 18 − 5 = 22."),
            "C": ("salah", "Salah bagi 20 ÷ 4 dikira 3 sehingga 27 − 3 = 24."),
            "D": ("salah", "Jebakan menghitung 3² = 6 (3×2) sehingga 9 + 12 − 5 = 16, atau salah pengurangan."),
            "E": ("salah", "Salah hitung penjumlahan/pengurangan akhir."),
        },
    },
    "K1-08": {
        "id": "K1-08",
        "source_quiz": "Kuis 1",
        "source_num": 8,
        "stars": 1,
        "section": 1,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Pecahan Campuran & Konversi Desimal",
        "stem": f'Nilai dari <span class="math-inl">{_mf("4","1","2")} &minus; {_mf("1","3","4")} + {_f("2","5")}</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "3,05",
            "B": "3,25",
            "C": "3,15",
            "D": "3,35",
            "E": "3,45",
        },
        "answer": "C",
        "key_concept": "Karena seluruh pilihan jawaban berbentuk desimal dan penyebutnya familiar (2, 4, 5), konversi langsung ke desimal adalah cara tercepat.",
        "steps": [
            ("Konversi Semua ke Desimal", f"{_mf('4','1','2')} = <code>4,50</code> · {_mf('1','3','4')} = <code>1,75</code> · {_f('2','5')} = <code>0,40</code>."),
            ("Kurangkan Dua Suku Pertama", "<code>4,50 − 1,75 = 2,75</code>."),
            ("Tambahkan Suku Ketiga", "<code>2,75 + 0,40 = <b>3,15</b></code> (<b>Opsi C</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Salah mengonversi 2/5 menjadi 0,30 sehingga 2,75 + 0,30 = 3,05."),
            "B": ("salah", "Salah mengurangkan 4,5 − 1,75 menjadi 2,85."),
            "C": ("benar", "Tepat! 4,50 − 1,75 + 0,40 = 2,75 + 0,40 = 3,15."),
            "D": ("salah", "Jebakan menganggap 4,5 − 1,75 = 2,95 lalu + 0,4 = 3,35."),
            "E": ("salah", "Salah hitung pengurangan bagian pecahan (seperti 4−1 = 3 ditambah 0,45)."),
        },
    },
    "K1-09": {
        "id": "K1-09",
        "source_quiz": "Kuis 1",
        "source_num": 9,
        "stars": 1,
        "section": 1,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Operasi Desimal & Tanda Kurung Berganda",
        "stem": 'Hasil dari <span class="math-inl">(0,8 &divide; 0,04) &minus; 3 &times; (2,5 + 1,5)</span> adalah ....',
        "prompt": "",
        "options": {
            "A": "6",
            "B": "10",
            "C": "12",
            "D": "8",
            "E": "14",
        },
        "answer": "D",
        "key_concept": "Selesaikan masing-masing tanda kurung lebih dulu; untuk 0,8 ÷ 0,04 kalikan keduanya dengan 100 menjadi 80 ÷ 4 agar tidak salah letak koma.",
        "steps": [
            ("Hitung Kurung Pertama", "<code>0,8 ÷ 0,04 = 80 ÷ 4 = 20</code>."),
            ("Hitung Kurung Kedua & Perkalian", "<code>2,5 + 1,5 = 4</code>, lalu <code>3 × 4 = 12</code>."),
            ("Kurangkan Kedua Hasil", "<code>20 − 12 = <b>8</b></code> (<b>Opsi D</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Salah hitung 20 − 14 = 6."),
            "B": ("salah", "Salah hitung 20 − 10 = 10."),
            "C": ("salah", "Jebakan berhenti di hasil 3 × 4 = 12 tanpa mengurangkan dari 20."),
            "D": ("benar", "Tepat! 20 − 12 = 8."),
            "E": ("salah", "Salah mengoperasikan 2,5 + 1,5 atau 3 × 2 = 6 → 20 − 6 = 14."),
        },
    },

    # =========================================================================
    # KUIS 2 — RASIO, PERBANDINGAN, DAN PERSENTASE (6 SOAL · 1 ⭐)
    # =========================================================================
    "K2-01": {
        "id": "K2-01",
        "source_quiz": "Kuis 2",
        "source_num": 1,
        "stars": 1,
        "section": 2,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Rasio 2 Bagian · Diketahui Total",
        "stem": (
            "Perbandingan jumlah buku fiksi dan nonfiksi di sebuah rak adalah <b>3 : 5</b>. "
            "Jika jumlah seluruh buku di rak tersebut <b>96 buku</b>, banyak buku <b>nonfiksi</b> adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "36",
            "B": "48",
            "C": "54",
            "D": "64",
            "E": "60",
        },
        "answer": "E",
        "key_concept": "Jika diketahui jumlah total, jumlahkan seluruh angka rasio untuk mencari nilai 1 bagian, lalu kalikan dengan angka rasio yang ditanyakan.",
        "steps": [
            ("Hitung Jumlah Bagian Rasio", "Total bagian = <code>3 + 5 = 8 bagian</code>."),
            ("Cari Nilai 1 Bagian", "<code>1 bagian = 96 ÷ 8 = 12 buku</code>."),
            ("Hitung Buku Nonfiksi (5 Bagian)", "<code>5 × 12 = <b>60 buku</b></code> (<b>Opsi E</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Jebakan tertukar target: 36 adalah banyak buku fiksi (3 × 12), bukan nonfiksi."),
            "B": ("salah", "48 adalah setengah dari 96 (4 bagian), padahal nonfiksi 5 bagian."),
            "C": ("salah", "Salah membagi 96 ÷ 8."),
            "D": ("salah", "64 bukan kelipatan 12 yang sesuai rasio 5."),
            "E": ("benar", "Tepat! Nonfiksi = (5/8) × 96 = 5 × 12 = 60 buku."),
        },
    },
    "K2-02": {
        "id": "K2-02",
        "source_quiz": "Kuis 2",
        "source_num": 2,
        "stars": 1,
        "section": 2,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Rasio 3 Bagian · Diketahui 1 Bagian",
        "stem": (
            "Perbandingan jumlah peserta dari kelas X, XI, dan XII dalam suatu kegiatan adalah <b>2 : 3 : 4</b>. "
            "Jika jumlah peserta <b>kelas XI adalah 45 orang</b>, jumlah <b>seluruh peserta</b> adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "135",
            "B": "120",
            "C": "125",
            "D": "130",
            "E": "140",
        },
        "answer": "A",
        "key_concept": "Cocokkan angka yang diketahui (45 orang) dengan rasio miliknya (kelas XI = 3 bagian) untuk menemukan nilai 1 bagian, lalu kalikan dengan total seluruh rasio.",
        "steps": [
            ("Cari Nilai 1 Bagian dari Kelas XI", "Kelas XI = <code>3 bagian = 45 orang</code> → <code>1 bagian = 45 ÷ 3 = 15 orang</code>."),
            ("Hitung Total Bagian Rasio", "Total bagian = <code>2 + 3 + 4 = 9 bagian</code>."),
            ("Hitung Jumlah Seluruh Peserta", "<code>9 × 15 = <b>135 orang</b></code> (<b>Opsi A</b>)."),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat! 1 bagian = 15, sehingga total 9 × 15 = 135 orang (X=30, XI=45, XII=60)."),
            "B": ("salah", "120 = 8 × 15 (salah menjumlahkan 2+3+4 dikira 8)."),
            "C": ("salah", "Bukan kelipatan 15 yang sesuai 9 bagian."),
            "D": ("salah", "Salah perkalian 9 × 15."),
            "E": ("salah", "Melebihi hasil 9 × 15 = 135."),
        },
    },
    "K2-03": {
        "id": "K2-03",
        "source_quiz": "Kuis 2",
        "source_num": 3,
        "stars": 1,
        "section": 2,
        "difficulty": "Menengah",
        "duration_sec": 45,
        "category": "Perbandingan Berbalik Nilai · Mesin & Waktu",
        "stem": (
            "Sebanyak <b>6 mesin</b> dapat menyelesaikan pekerjaan dalam <b>10 jam</b>. "
            "Jika kemampuan setiap mesin sama, waktu yang dibutuhkan <b>4 mesin</b> untuk menyelesaikan pekerjaan yang sama adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "12 jam",
            "B": "15 jam",
            "C": "14 jam",
            "D": "16 jam",
            "E": "18 jam",
        },
        "answer": "B",
        "key_concept": "Cek arah hubungan: jumlah mesin berkurang (6 → 4) berarti waktu kerja pasti bertambah lama (berbalik nilai), gunakan hasil kali tetap A₁ × B₁ = A₂ × B₂.",
        "steps": [
            ("Identifikasi Jenis Perbandingan", "Mesin makin <i>sedikit</i> → waktu makin <i>lama</i> (<b>Perbandingan Berbalik Nilai</b>)."),
            ("Hitung Total Beban Kerja", "<code>Total beban = 6 mesin × 10 jam = 60 mesin-jam</code>."),
            ("Bagi dengan 4 Mesin", "<code>Waktu = 60 ÷ 4 = <b>15 jam</b></code> (<b>Opsi B</b>). Cek kewajaran: 15 jam &gt; 10 jam ✓."),
        ],
        "option_analysis": {
            "A": ("salah", "Jebakan menganggap selisih 2 mesin = +2 jam (10 + 2 = 12 jam), padahal proporsional berbalik nilai."),
            "B": ("benar", "Tepat! 6 × 10 = 4 × t → t = 60 ÷ 4 = 15 jam."),
            "C": ("salah", "4 × 14 = 56, belum mencapai beban kerja 60 mesin-jam."),
            "D": ("salah", "4 × 16 = 64, melebihi beban kerja 60 mesin-jam."),
            "E": ("salah", "4 × 18 = 72, terlalu besar."),
        },
    },
    "K2-04": {
        "id": "K2-04",
        "source_quiz": "Kuis 2",
        "source_num": 4,
        "stars": 1,
        "section": 2,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Persentase Perubahan · Basis Nilai Awal",
        "stem": (
            "Harga sebuah tas naik dari <b>Rp160.000</b> menjadi <b>Rp200.000</b>. "
            "Persentase kenaikan harga tas tersebut adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "20%",
            "B": "30%",
            "C": "25%",
            "D": "35%",
            "E": "40%",
        },
        "answer": "C",
        "key_concept": "Persentase kenaikan/penurunan selalu dibandingkan terhadap nilai AWAL: (Selisih ÷ Harga Awal) × 100%.",
        "steps": [
            ("Hitung Besar Kenaikan Harga", "<code>Selisih = 200.000 − 160.000 = Rp40.000</code>."),
            ("Bagi dengan Harga Awal", f"<code>Persentase = {_f('40.000','160.000')} × 100% = {_f('1','4')} × 100%</code>."),
            ("Hitung Hasil Akhir", "<code>¼ × 100% = <b>25%</b></code> (<b>Opsi C</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Jebakan fatal! 20% muncul jika salah membagi dengan harga akhir (40.000 ÷ 200.000 = 20%)."),
            "B": ("salah", "30% dari Rp160.000 adalah Rp48.000 (bukan Rp40.000)."),
            "C": ("benar", "Tepat! 40.000 / 160.000 × 100% = 25%."),
            "D": ("salah", "35% dari Rp160.000 adalah Rp56.000."),
            "E": ("salah", "Jebakan melihat angka selisih 40 ribu lalu langsung menganggapnya 40%."),
        },
    },
    "K2-05": {
        "id": "K2-05",
        "source_quiz": "Kuis 2",
        "source_num": 5,
        "stars": 1,
        "section": 2,
        "difficulty": "Menengah",
        "duration_sec": 55,
        "category": "Diskon Bertingkat · Basis Berubah",
        "stem": (
            "Sebuah jaket mendapat <b>diskon 20%</b> dari harga awal <b>Rp250.000</b>. "
            "Setelah itu, pembeli mendapat <b>potongan tambahan 10%</b> dari harga setelah diskon pertama. "
            "Harga akhir jaket tersebut adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "Rp175.000",
            "B": "Rp185.000",
            "C": "Rp190.000",
            "D": "Rp180.000",
            "E": "Rp200.000",
        },
        "answer": "D",
        "key_concept": "Diskon bertingkat TIDAK boleh dijumlahkan langsung (20% + 10% ≠ 30%)! Hitung diskon pertama dari harga awal, lalu diskon kedua dari harga setelah diskon pertama.",
        "steps": [
            ("Hitung Diskon Pertama (20%)", "<code>20% × 250.000 = Rp50.000</code> → Harga setelah diskon 1 = <code>250.000 − 50.000 = Rp200.000</code>."),
            ("Hitung Diskon Kedua (10% dari Rp200.000)", "<code>10% × 200.000 = Rp20.000</code>."),
            ("Hitung Harga Akhir", "<code>200.000 − 20.000 = <b>Rp180.000</b></code> (<b>Opsi D</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Jebakan klasik! Rp175.000 muncul jika menjumlahkan diskon langsung 20%+10% = 30% (70% × 250.000 = 175.000)."),
            "B": ("salah", "Salah hitung diskon kedua (dikira Rp15.000)."),
            "C": ("salah", "Salah hitung diskon kedua (dikira Rp10.000)."),
            "D": ("benar", "Tepat! 250.000 → 200.000 → 180.000 (atau 0,8 × 0,9 × 250.000 = 180.000)."),
            "E": ("salah", "Jebakan berhenti di langkah tengah (baru menghitung harga setelah diskon pertama)."),
        },
    },
    "K2-06": {
        "id": "K2-06",
        "source_quiz": "Kuis 2",
        "source_num": 6,
        "stars": 1,
        "section": 2,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Persentase Bertingkat · Bagian dari Bagian",
        "stem": (
            "Dalam suatu kelompok, <b>40%</b> anggota mengikuti kelas matematika. "
            "Dari anggota yang mengikuti kelas matematika, <b>25%</b> juga mengikuti kelas sains. "
            "Jika jumlah seluruh anggota kelompok adalah <b>120 orang</b>, banyak anggota yang mengikuti kedua kelas tersebut adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "10",
            "B": "14",
            "C": "16",
            "D": "18",
            "E": "12",
        },
        "answer": "E",
        "key_concept": "Cermati kalimat 'dari anggota yang mengikuti kelas matematika': artinya 25% dihitung dari jumlah peserta matematika (48), BUKAN dari seluruh 120 anggota.",
        "steps": [
            ("Hitung Peserta Kelas Matematika", "<code>40% × 120 = 0,4 × 120 = 48 orang</code>."),
            ("Hitung 25% dari Peserta Matematika", "<code>25% × 48 = ¼ × 48 = 12 orang</code>."),
            ("Verifikasi Cepat", "Alternatif: <code>25% × 40% = 10%</code> dari total → <code>10% × 120 = <b>12 orang</b></code> (<b>Opsi E</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Kurang tepat; 10% dari 120 adalah 12, bukan 10."),
            "B": ("salah", "Salah hitung 40% × 120 atau ¼ × 48."),
            "C": ("salah", "16 adalah ⅓ dari 48 (bukan ¼ / 25%)."),
            "D": ("salah", "18 bukan hasil ¼ × 48."),
            "E": ("benar", "Tepat! 40% × 120 = 48, lalu 25% × 48 = 12 orang."),
        },
    },

    # =========================================================================
    # KUIS 3 — SOAL CERITA DAN PEMODELAN SEDERHANA (6 SOAL · 1 ⭐)
    # =========================================================================
    "K3-01": {
        "id": "K3-01",
        "source_quiz": "Kuis 3",
        "source_num": 1,
        "stars": 1,
        "section": 3,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Pemodelan Arus Stok · Tambah & Kurang Bertahap",
        "stem": (
            "Di rak perpustakaan terdapat <b>240 buku</b>. Pada hari Senin, <b>35 buku dipinjam</b> "
            "dan <b>18 buku dikembalikan</b>. Pada hari Selasa, <b>27 buku dipinjam lagi</b>. "
            "Banyak buku yang ada di rak setelah kejadian tersebut adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "196",
            "B": "186",
            "C": "190",
            "D": "204",
            "E": "216",
        },
        "answer": "A",
        "key_concept": "Terjemahkan peristiwa secara urut: 'dipinjam' berarti buku berkurang (−), sedangkan 'dikembalikan' berarti buku bertambah (+).",
        "steps": [
            ("Susun Model Matematika", "<code>Sisa = 240 − 35 + 18 − 27</code>."),
            ("Hitung Setelah Hari Senin", "<code>240 − 35 = 205</code>, lalu <code>205 + 18 = 223 buku</code>."),
            ("Hitung Setelah Hari Selasa", "<code>223 − 27 = <b>196 buku</b></code> (<b>Opsi A</b>)."),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat! 240 − 35 + 18 − 27 = 196 buku."),
            "B": ("salah", "Kurang 10 akibat kesalahan meminjam saat mengurangkan 223 − 27."),
            "C": ("salah", "Salah hitung selisih total keluar masuk."),
            "D": ("salah", "Lebih 8 dari hasil sebenarnya 196."),
            "E": ("salah", "Salah tanda operasi pada salah satu kejadian."),
        },
    },
    "K3-02": {
        "id": "K3-02",
        "source_quiz": "Kuis 3",
        "source_num": 2,
        "stars": 1,
        "section": 3,
        "difficulty": "Dasar",
        "duration_sec": 40,
        "category": "Pemodelan Kali & Bagi Rata",
        "stem": (
            "Seorang panitia menyiapkan <b>7 kotak</b> berisi alat tulis. Setiap kotak berisi <b>24 alat tulis</b>. "
            "Seluruh alat tulis tersebut dibagikan sama banyak kepada <b>8 kelompok</b>. "
            "Banyak alat tulis yang diterima setiap kelompok adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "18",
            "B": "21",
            "C": "19",
            "D": "20",
            "E": "24",
        },
        "answer": "B",
        "key_concept": "Tulis sebagai (7 × 24) ÷ 8. Tip cepat: sederhanakan 24 ÷ 8 = 3 terlebih dahulu sebelum mengalikan dengan 7!",
        "steps": [
            ("Susun Model Matematika", "<code>Bagian per kelompok = (7 × 24) ÷ 8</code>."),
            ("Hitung Total / Sederhanakan", "Cara biasa: <code>7 × 24 = 168</code>. Cara cepat: <code>24 ÷ 8 = 3</code>."),
            ("Hitung Hasil Akhir", "<code>168 ÷ 8 = <b>21</b></code> (atau <code>7 × 3 = <b>21</b></code>) → <b>Opsi B</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "18 = 6 × 3 (salah mengambil banyak kotak menjadi 6)."),
            "B": ("benar", "Tepat! (7 × 24) ÷ 8 = 7 × 3 = 21 alat tulis."),
            "C": ("salah", "8 × 19 = 152, bukan 168."),
            "D": ("salah", "8 × 20 = 160, kurang 8 dari 168."),
            "E": ("salah", "8 × 24 = 192 (itu jika kotaknya ada 8, bukan 7)."),
        },
    },
    "K3-03": {
        "id": "K3-03",
        "source_quiz": "Kuis 3",
        "source_num": 3,
        "stars": 1,
        "section": 3,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Persamaan Linear Satu Variabel",
        "stem": (
            "Harga <b>3 buku tulis</b> dan <b>1 pulpen</b> adalah <b>Rp37.000</b>. "
            "Jika harga 1 pulpen adalah <b>Rp7.000</b>, harga <b>1 buku tulis</b> adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "Rp8.000",
            "B": "Rp9.000",
            "C": "Rp10.000",
            "D": "Rp11.000",
            "E": "Rp12.000",
        },
        "answer": "C",
        "key_concept": "Misalkan harga 1 buku tulis = x, bentuk persamaan 3x + 7.000 = 37.000, kurangkan harga pulpen dulu baru bagi 3.",
        "steps": [
            ("Bentuk Model Persamaan", "Misal harga 1 buku = <code>x</code> → <code>3x + 7.000 = 37.000</code>."),
            ("Cari Harga 3 Buku Tulis", "<code>3x = 37.000 − 7.000 = 30.000</code>."),
            ("Bagi dengan 3", "<code>x = 30.000 ÷ 3 = <b>Rp10.000</b></code> (<b>Opsi C</b>). Cek: 3(10rb)+7rb = 37rb ✓."),
        ],
        "option_analysis": {
            "A": ("salah", "3 × 8.000 + 7.000 = Rp31.000 (terlalu kecil)."),
            "B": ("salah", "3 × 9.000 + 7.000 = Rp34.000 (kurang Rp3.000)."),
            "C": ("benar", "Tepat! 3 × 10.000 + 7.000 = Rp37.000."),
            "D": ("salah", "3 × 11.000 + 7.000 = Rp40.000 (melebihi total)."),
            "E": ("salah", "3 × 12.000 + 7.000 = Rp43.000."),
        },
    },
    "K3-04": {
        "id": "K3-04",
        "source_quiz": "Kuis 3",
        "source_num": 4,
        "stars": 1,
        "section": 3,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Aritmetika Sosial · Keuntungan Total",
        "stem": (
            "Seorang pedagang membeli <b>15 botol minuman</b> dengan harga <b>Rp18.000 per botol</b>. "
            "Semua botol tersebut dijual dengan harga <b>Rp22.000 per botol</b>. "
            "Keuntungan total pedagang tersebut adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "Rp45.000",
            "B": "Rp50.000",
            "C": "Rp55.000",
            "D": "Rp60.000",
            "E": "Rp65.000",
        },
        "answer": "D",
        "key_concept": "Cara paling cepat dan hemat hitung: cari keuntungan per 1 botol terlebih dahulu, lalu kalikan dengan jumlah botol.",
        "steps": [
            ("Hitung Keuntungan per Botol", "<code>Untung/botol = 22.000 − 18.000 = Rp4.000</code>."),
            ("Kalikan dengan Jumlah Botol", "<code>Keuntungan total = 15 × Rp4.000</code>."),
            ("Hasil Akhir", "<code>15 × 4.000 = <b>Rp60.000</b></code> (<b>Opsi D</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "15 × 3.000 = Rp45.000 (salah selisih harga dikira Rp3.000)."),
            "B": ("salah", "Bukan hasil 15 × 4.000."),
            "C": ("salah", "Kurang Rp5.000 dari Rp60.000."),
            "D": ("benar", "Tepat! (22.000 − 18.000) × 15 = 4.000 × 15 = Rp60.000."),
            "E": ("salah", "Lebih Rp5.000 dari Rp60.000."),
        },
    },
    "K3-05": {
        "id": "K3-05",
        "source_quiz": "Kuis 3",
        "source_num": 5,
        "stars": 1,
        "section": 3,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Durasi Waktu · Konversi 60 Menit = 1 Jam",
        "stem": (
            "Latihan klub basket dimulai pukul <b>07.35</b>. Latihan berlangsung selama <b>1 jam 25 menit</b>, "
            "kemudian dilanjutkan dengan evaluasi selama <b>20 menit</b>. Kegiatan selesai pada pukul ...."
        ),
        "prompt": "",
        "options": {
            "A": "08.50",
            "B": "09.00",
            "C": "09.10",
            "D": "09.30",
            "E": "09.20",
        },
        "answer": "E",
        "key_concept": "Tambahkan durasi secara bertahap dan ingat bahwa 60 menit = 1 jam (35 menit + 25 menit = 60 menit tepat = 1 jam).",
        "steps": [
            ("Tambahkan Durasi Latihan", "<code>07.35 + 1 jam 25 menit</code>: <code>35 + 25 = 60 menit = 1 jam</code> → tepat pukul <code>09.00</code>."),
            ("Tambahkan Waktu Evaluasi", "<code>09.00 + 20 menit = 09.20</code>."),
            ("Simpulan", "Kegiatan selesai pada pukul <b>09.20</b> (<b>Opsi E</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Salah menjumlahkan menit atau lupa menambah 1 jam dari 60 menit."),
            "B": ("salah", "Jebakan berhenti di langkah tengah! 09.00 baru selesai latihan, belum ditambah evaluasi 20 menit."),
            "C": ("salah", "Kurang 10 menit dari waktu selesai 09.20."),
            "D": ("salah", "Lebih 10 menit dari waktu selesai 09.20."),
            "E": ("benar", "Tepat! 07.35 + 1 jam 25 menit = 09.00, lalu + 20 menit = 09.20."),
        },
    },
    "K3-06": {
        "id": "K3-06",
        "source_quiz": "Kuis 3",
        "source_num": 6,
        "stars": 1,
        "section": 3,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Rata-Rata · Mencari Nilai Data yang Belum Diketahui",
        "stem": (
            "Rata-rata nilai <b>5 siswa</b> adalah <b>76</b>. Empat nilai yang sudah diketahui adalah "
            "<b>70, 75, 80, dan 78</b>. Nilai siswa kelima adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "77",
            "B": "74",
            "C": "75",
            "D": "76",
            "E": "78",
        },
        "answer": "A",
        "key_concept": "Gunakan rumus balik rata-rata: Jumlah seluruh data = Rata-rata × Banyak data, lalu kurangi dengan jumlah data yang sudah diketahui.",
        "steps": [
            ("Hitung Jumlah Total 5 Siswa", "<code>Total 5 siswa = 5 × 76 = 380</code>."),
            ("Jumlahkan 4 Nilai yang Diketahui", "<code>70 + 75 + 80 + 78 = 303</code>."),
            ("Cari Nilai Siswa Kelima", "<code>380 − 303 = <b>77</b></code> (<b>Opsi A</b>). Tip selisih ke 76: <code>(−6)+(−1)+(+4)+(+2) = −1</code> → butuh <code>+1</code> jadi <code>77</code>!"),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat! 380 − 303 = 77."),
            "B": ("salah", "Jika 74, total = 377 sehingga rata-rata 75,4 (bukan 76)."),
            "C": ("salah", "Jika 75, total = 378 (rata-rata 75,6)."),
            "D": ("salah", "Jebakan mengira siswa kelima pasti sama dengan rata-rata 76, padahal selisih 4 data belum seimbang."),
            "E": ("salah", "Jika 78, total = 381 (rata-rata 76,2)."),
        },
    },

    # =========================================================================
    # KUIS 4 — DATA TABEL, DIAGRAM, DAN INTERPRETASI INFORMASI (5 SOAL · 1 ⭐)
    # =========================================================================
    "K4-01": {
        "id": "K4-01",
        "source_quiz": "Kuis 4",
        "source_num": 1,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 35,
        "category": "Membaca Tabel · Nilai Terbesar (Maksimum)",
        "stem": (
            "Perhatikan tabel jumlah buku yang dipinjam di perpustakaan selama empat hari berikut:"
            + _tbl("Hari", "Jumlah Buku", [("Senin", "36"), ("Selasa", "42"), ("Rabu", "39"), ("Kamis", "45")])
        ),
        "prompt": "Hari dengan jumlah buku dipinjam paling banyak adalah ....",
        "options": {
            "A": "Senin",
            "B": "Kamis",
            "C": "Selasa",
            "D": "Rabu",
            "E": "Senin dan Rabu",
        },
        "answer": "B",
        "key_concept": "Bandingkan seluruh angka pada kolom Jumlah Buku secara menyeluruh sebelum memilih nama hari yang bersesuaian.",
        "steps": [
            ("Baca Seluruh Nilai Kolom Jumlah Buku", "Senin = <code>36</code>, Selasa = <code>42</code>, Rabu = <code>39</code>, Kamis = <code>45</code>."),
            ("Bandingkan Nilai Terbesar", "Urutan dari kecil ke besar: <code>36 &lt; 39 &lt; 42 &lt; <b>45</b></code>."),
            ("Kunci Baris Target", "Nilai tertinggi <code>45</code> berada pada hari <b>Kamis</b> (<b>Opsi B</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Senin hanya 36 buku (justru yang paling sedikit)."),
            "B": ("benar", "Tepat! Kamis memiliki jumlah peminjaman tertinggi yaitu 45 buku."),
            "C": ("salah", "Selasa sebanyak 42 buku, masih di bawah Kamis (45)."),
            "D": ("salah", "Rabu sebanyak 39 buku."),
            "E": ("salah", "Senin (36) dan Rabu (39) adalah dua hari dengan jumlah paling sedikit."),
        },
    },
    "K4-02": {
        "id": "K4-02",
        "source_quiz": "Kuis 4",
        "source_num": 2,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 35,
        "category": "Mengolah Tabel · Selisih Dua Data",
        "stem": (
            "Tabel berikut menunjukkan jumlah peserta empat kegiatan ekstrakurikuler:"
            + _tbl("Kegiatan", "Jumlah Peserta", [("Basket", "28"), ("Futsal", "35"), ("Tari", "24"), ("Musik", "31")])
        ),
        "prompt": "Selisih jumlah peserta Futsal dan Tari adalah ....",
        "options": {
            "A": "7",
            "B": "9",
            "C": "11",
            "D": "13",
            "E": "15",
        },
        "answer": "C",
        "key_concept": "Kunci tepat dua baris yang disebut pertanyaan (Futsal dan Tari), lalu hitung selisih = nilai besar − nilai kecil.",
        "steps": [
            ("Ambil Data Tepat dari Tabel", "Futsal = <code>35 peserta</code> · Tari = <code>24 peserta</code>."),
            ("Hitung Selisih", "<code>Selisih = 35 − 24 = 11</code>."),
            ("Pilih Jawaban", "Selisih jumlah peserta Futsal dan Tari adalah <b>11</b> (<b>Opsi C</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "7 adalah selisih Basket (28) dan Futsal (35), atau Musik (31) dan Tari (24) — salah baris!"),
            "B": ("salah", "Salah pengurangan 35 − 24."),
            "C": ("benar", "Tepat! 35 − 24 = 11."),
            "D": ("salah", "Lebih 2 dari selisih sebenarnya 11."),
            "E": ("salah", "Terlalu besar dari selisih 35 − 24."),
        },
    },
    "K4-03": {
        "id": "K4-03",
        "source_quiz": "Kuis 4",
        "source_num": 3,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 40,
        "category": "Mengolah Tabel · Total Keseluruhan",
        "stem": (
            "Perhatikan tabel jumlah kotak makanan yang disiapkan panitia berikut:"
            + _tbl("Jenis Makanan", "Jumlah Kotak", [("Nasi ayam", "48"), ("Nasi telur", "36"), ("Roti", "25"), ("Buah", "32")])
        ),
        "prompt": "Jumlah seluruh kotak makanan yang disiapkan panitia adalah ....",
        "options": {
            "A": "131",
            "B": "136",
            "C": "146",
            "D": "141",
            "E": "151",
        },
        "answer": "D",
        "key_concept": "Pasangkan angka yang membentuk puluhan bulat terlebih dahulu agar penjumlahan lebih cepat dan bebas salah simpan (48 + 32 = 80!).",
        "steps": [
            ("Kelompokkan Pasangan Mudah", "<code>48 + 32 = 80</code> (angka puluhan bulat!)."),
            ("Jumlahkan Dua Data Lainnya", "<code>36 + 25 = 61</code>."),
            ("Gabungkan Hasil Total", "<code>80 + 61 = <b>141 kotak</b></code> (<b>Opsi D</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Kurang 10 akibat lupa menyimpan puluhan saat menjumlahkan satuan (8+6+5+2 = 21)."),
            "B": ("salah", "Kurang 5 dari total sebenarnya 141."),
            "C": ("salah", "Lebih 5 dari total sebenarnya 141."),
            "D": ("benar", "Tepat! 48 + 36 + 25 + 32 = 141 kotak."),
            "E": ("salah", "Lebih 10 dari total sebenarnya 141."),
        },
    },
    "K4-04": {
        "id": "K4-04",
        "source_quiz": "Kuis 4",
        "source_num": 4,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 40,
        "category": "Mengolah Tabel · Persentase dari Baris Tertentu",
        "stem": (
            "Tabel berikut menunjukkan jumlah siswa dalam beberapa kelas:"
            + _tbl("Kelas", "Jumlah Siswa", [("X-A", "32"), ("X-B", "36"), ("X-C", "40"), ("X-D", "28")])
            + "Sebanyak <b>25%</b> siswa dari setiap kelas mengikuti kegiatan kebersihan sekolah."
        ),
        "prompt": "Banyak siswa kelas <b>X-C</b> yang mengikuti kegiatan kebersihan adalah ....",
        "options": {
            "A": "8",
            "B": "9",
            "C": "11",
            "D": "12",
            "E": "10",
        },
        "answer": "E",
        "key_concept": "Fokus hanya pada baris kelas X-C (40 siswa) dan gunakan konversi cepat 25% = ¼ agar langsung bisa dibagi 4.",
        "steps": [
            ("Kunci Baris Kelas X-C", "Dari tabel, jumlah siswa kelas X-C = <code>40 siswa</code>."),
            ("Ubah 25% ke Pecahan", "<code>25% = ¼</code>."),
            ("Hitung Banyak Peserta", "<code>¼ × 40 = <b>10 siswa</b></code> (<b>Opsi E</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "8 adalah 25% dari kelas X-A (¼ × 32) — salah baris!"),
            "B": ("salah", "9 adalah 25% dari kelas X-B (¼ × 36) — salah baris!"),
            "C": ("salah", "Bukan seperempat dari 40."),
            "D": ("salah", "12 adalah 30% dari 40, bukan 25%."),
            "E": ("benar", "Tepat! 25% × 40 = ¼ × 40 = 10 siswa."),
        },
    },
    "K4-05": {
        "id": "K4-05",
        "source_quiz": "Kuis 4",
        "source_num": 5,
        "stars": 1,
        "section": 4,
        "difficulty": "Menengah",
        "duration_sec": 45,
        "category": "Nilai Berbobot · Rata-Rata Tertimbang",
        "stem": (
            "Nilai akhir seorang siswa ditentukan dari <b>60% nilai tugas</b> dan <b>40% nilai tes</b>. "
            "Nilai tugas siswa tersebut adalah <b>80</b>, sedangkan nilai tesnya adalah <b>75</b>. "
            "Nilai akhir siswa tersebut adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "78",
            "B": "76",
            "C": "77",
            "D": "79",
            "E": "80",
        },
        "answer": "A",
        "key_concept": "Kalikan setiap komponen nilai dengan bobot persentasenya masing-masing, lalu jumlahkan: (60% × Tugas) + (40% × Tes).",
        "steps": [
            ("Hitung Kontribusi Nilai Tugas (60%)", "<code>60% × 80 = 0,6 × 80 = 48</code>."),
            ("Hitung Kontribusi Nilai Tes (40%)", "<code>40% × 75 = 0,4 × 75 = 30</code>."),
            ("Jumlahkan Kedua Kontribusi", "<code>48 + 30 = <b>78</b></code> (<b>Opsi A</b>). Cek kewajaran: di antara 75–80 dan lebih dekat ke 80 ✓."),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat! (60% × 80) + (40% × 75) = 48 + 30 = 78."),
            "B": ("salah", "Terlalu dekat ke 75 padahal bobot tugas (80) lebih besar (60%)."),
            "C": ("salah", "Jebakan tertukar bobot: (40%×80) + (60%×75) = 32 + 45 = 77!"),
            "D": ("salah", "Salah hitung kontribusi persentase."),
            "E": ("salah", "80 hanya mungkin jika nilai tes juga 80."),
        },
    },

    # =========================================================================
    # KUIS 5 — POLA BILANGAN DASAR (4 SOAL · 1 ⭐)
    # =========================================================================
    "K5-01": {
        "id": "K5-01",
        "source_quiz": "Kuis 5",
        "source_num": 1,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 35,
        "category": "Pola Bilangan · Tambah Tetap (Aritmetika)",
        "stem": 'Perhatikan pola bilangan berikut:<div class="math-box">6, &nbsp; 11, &nbsp; 16, &nbsp; 21, &nbsp; ...</div>',
        "prompt": "Bilangan berikutnya adalah ....",
        "options": {
            "A": "24",
            "B": "26",
            "C": "25",
            "D": "27",
            "E": "28",
        },
        "answer": "B",
        "key_concept": "Cek selisih antarsuku berurutan pada seluruh barisan untuk memastikan konsistensi pola sebelum menentukan suku berikutnya.",
        "steps": [
            ("Uji Selisih Antarsuku", "<code>11 − 6 = +5</code>, <code>16 − 11 = +5</code>, <code>21 − 16 = +5</code>."),
            ("Pastikan Konsistensi Pola", "Aturan pola konsisten bertambah tetap <code>+5</code>."),
            ("Hitung Suku Berikutnya", "<code>21 + 5 = <b>26</b></code> (<b>Opsi B</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "21 + 3 = 24, tidak sesuai beda +5."),
            "B": ("benar", "Tepat! Pola bertambah tetap +5 sehingga 21 + 5 = 26."),
            "C": ("salah", "21 + 4 = 25, salah beda."),
            "D": ("salah", "21 + 6 = 27, salah beda."),
            "E": ("salah", "21 + 7 = 28, tidak konsisten dengan pola +5."),
        },
    },
    "K5-02": {
        "id": "K5-02",
        "source_quiz": "Kuis 5",
        "source_num": 2,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 35,
        "category": "Pola Bilangan · Kali Tetap (Geometri)",
        "stem": 'Perhatikan pola bilangan berikut:<div class="math-box">3, &nbsp; 6, &nbsp; 12, &nbsp; 24, &nbsp; ...</div>',
        "prompt": "Bilangan berikutnya adalah ....",
        "options": {
            "A": "36",
            "B": "42",
            "C": "48",
            "D": "45",
            "E": "54",
        },
        "answer": "C",
        "key_concept": "Jika selisih antarsuku makin besar dengan cepat (+3, +6, +12), uji rasio perkalian antarsuku berurutan.",
        "steps": [
            ("Uji Rasio Perkalian", "<code>6 ÷ 3 = ×2</code>, <code>12 ÷ 6 = ×2</code>, <code>24 ÷ 12 = ×2</code>."),
            ("Pastikan Konsistensi Pola", "Setiap suku dikali tetap <code>×2</code> dari suku sebelumnya."),
            ("Hitung Suku Berikutnya", "<code>24 × 2 = <b>48</b></code> (<b>Opsi C</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Jebakan mengira polanya ditambah 12 (24 + 12 = 36), padahal bedanya terus berlipat ganda."),
            "B": ("salah", "24 + 18 = 42, tidak sesuai rasio ×2."),
            "C": ("benar", "Tepat! Pola dikali tetap ×2 sehingga 24 × 2 = 48."),
            "D": ("salah", "Bukan kelipatan 2 dari 24."),
            "E": ("salah", "54 terlalu besar dari 24 × 2 = 48."),
        },
    },
    "K5-03": {
        "id": "K5-03",
        "source_quiz": "Kuis 5",
        "source_num": 3,
        "stars": 1,
        "section": 5,
        "difficulty": "Menengah",
        "duration_sec": 45,
        "category": "Pola Bilangan · Selang-Seling (2 Sub-Barisan)",
        "stem": 'Perhatikan pola bilangan berikut:<div class="math-box">4, &nbsp; 9, &nbsp; 7, &nbsp; 12, &nbsp; 10, &nbsp; 15, &nbsp; ...</div>',
        "prompt": "Bilangan berikutnya adalah ....",
        "options": {
            "A": "11",
            "B": "12",
            "C": "14",
            "D": "13",
            "E": "16",
        },
        "answer": "D",
        "key_concept": "Barisan naik–turun–naik–turun menandakan pola selang-seling: pisahkan suku posisi ganjil (1, 3, 5, 7) dan suku posisi genap (2, 4, 6), atau cek pola +5, −2.",
        "steps": [
            ("Pisahkan Posisi Ganjil & Genap", "Ganjil (ke-1, 3, 5, <b>7</b>): <code>4, 7, 10, ...</code> (<code>+3</code>). Genap (ke-2, 4, 6): <code>9, 12, 15</code> (<code>+3</code>)."),
            ("Cek Posisi yang Ditanyakan", "Yang ditanya adalah suku ke-7 (<b>posisi ganjil</b>)."),
            ("Hitung Suku ke-7", "<code>10 + 3 = <b>13</b></code> (atau pola <code>+5, −2</code>: <code>15 − 2 = <b>13</b></code>) → <b>Opsi D</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "10 + 1 = 11, tidak konsisten dengan pola +3 / −2."),
            "B": ("salah", "15 − 3 = 12, padahal penurunan pola adalah −2 (9→7 dan 12→10)."),
            "C": ("salah", "15 − 1 = 14, bukan −2."),
            "D": ("benar", "Tepat! Suku ganjil 4, 7, 10, 13 (selalu +3) atau pola berulang +5, −2."),
            "E": ("salah", "Naik dari 15 ke 16 padahal setelah naik +5 harus turun −2."),
        },
    },
    "K5-04": {
        "id": "K5-04",
        "source_quiz": "Kuis 5",
        "source_num": 4,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Pola Bilangan dalam Narasi · Barisan Kursi",
        "stem": (
            "Seorang petugas menyusun kursi di aula dengan pola tertentu. Pada <b>baris pertama</b> terdapat "
            "<b>8 kursi</b>, <b>baris kedua 12 kursi</b>, <b>baris ketiga 16 kursi</b>, dan <b>baris keempat 20 kursi</b>. "
            "Jika pola tersebut berlanjut, banyak kursi pada <b>baris keenam</b> adalah ...."
        ),
        "prompt": "",
        "options": {
            "A": "24",
            "B": "26",
            "C": "30",
            "D": "32",
            "E": "28",
        },
        "answer": "E",
        "key_concept": "Tulis nomor urut baris secara eksplisit (B1..B6) agar tidak terburu-buru berhenti di baris kelima!",
        "steps": [
            ("Temukan Aturan Pola Tiap Baris", "<code>8, 12, 16, 20</code> → selalu bertambah tetap <code>+4 kursi</code> tiap baris."),
            ("Lanjutkan Hingga Baris Keenam", "Baris ke-5 = <code>20 + 4 = 24</code> · Baris ke-6 = <code>24 + 4 = 28</code>."),
            ("Cek Cepat dengan Rumus", "<code>U₆ = 8 + (6 − 1) × 4 = 8 + 20 = <b>28 kursi</b></code> (<b>Opsi E</b>)."),
        ],
        "option_analysis": {
            "A": ("salah", "Jebakan klasik! 24 adalah banyak kursi pada baris KELIMA, bukan baris keenam."),
            "B": ("salah", "Salah beda (+2 dari 24, seharusnya +4)."),
            "C": ("salah", "Lebih 2 dari hasil benar 28."),
            "D": ("salah", "32 adalah banyak kursi pada baris KETUJUH (kelebihan 1 baris)."),
            "E": ("benar", "Tepat! Baris 1–6: 8, 12, 16, 20, 24, 28 kursi."),
        },
    },
}

# 20 Soal Sisa Bank Soal (30 total - 10 Mini Kuis)
# Paket A (11 soal): sisa Kuis 1 (7 soal) & sisa Kuis 2 (4 soal)
BANK_PAKET_A_IDS = [
    "K1-02", "K1-04", "K1-05", "K1-06", "K1-07", "K1-08", "K1-09",
    "K2-02", "K2-04", "K2-05", "K2-06",
]

# Paket B (9 soal): sisa Kuis 3 (4 soal), sisa Kuis 4 (3 soal), & sisa Kuis 5 (2 soal)
BANK_PAKET_B_IDS = [
    "K3-01", "K3-02", "K3-04", "K3-05",
    "K4-01", "K4-03", "K4-04",
    "K5-02", "K5-04",
]
