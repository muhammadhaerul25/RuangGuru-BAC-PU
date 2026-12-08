# -*- coding: utf-8 -*-
"""Data Lengkap 30 Soal (Kuis 1–5 · 1 ⭐/soal = 30 ⭐) — Penalaran Induktif Pertemuan ke-08.
Sumber: Bank Aktivitas Siswa & Panduan Mengajar — Brain Academy by Ruangguru.
Setiap soal dilengkapi timer adaptif, kunci jawaban, inti konsep, langkah pembahasan, dan analisis opsi A–E.
"""

QUESTIONS = {
    # =========================================================================
    # KUIS 1 — SIMPULAN PALING MUNGKIN DAN DIDUKUNG TEKS (6 SOAL · 1 ⭐)
    # =========================================================================
    "K1-01": {
        "id": "K1-01",
        "source_quiz": "Kuis 1",
        "source_num": 1,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Simpulan Paling Mungkin · Pola (A ∨ B) → C",
        "stem": (
            "Ketika lokakarya mural diadakan di Balai Seni Nusa, jumlah pengunjung meningkat. "
            "Hal serupa terjadi ketika pameran fotografi diadakan di balai tersebut. Namun, ketika "
            "pemutaran film dokumenter diadakan, jumlah pengunjung tidak mengalami peningkatan."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah pernyataan yang PALING MUNGKIN BENAR?",
        "options": {
            "A": "Pameran fotografi di tempat lain menaikkan pengunjung Balai Seni Nusa.",
            "B": "Pengunjung balai menurun ketika pameran fotografi tidak diadakan.",
            "C": "Lokakarya mural atau pameran fotografi menaikkan pengunjung balai.",
            "D": "Pemutaran film dokumenter selalu menaikkan pengunjung balai.",
            "E": "Semua kegiatan seni pasti menaikkan pengunjung Balai Seni Nusa.",
        },
        "answer": "C",
        "key_concept": "Jika A → C dan B → C sedangkan D → ~C, maka simpulan paling kuat dan aman adalah (A ∨ B) → C.",
        "steps": [
            ("Buat Singkatan Peristiwa", "<code>LM</code> = lokakarya mural, <code>PF</code> = pameran fotografi, <code>FD</code> = film dokumenter, <code>PM</code> = pengunjung meningkat."),
            ("Petakan Hubungan dari Teks", "<code>LM → PM</code>, <code>PF → PM</code>, dan <code>FD → ~PM</code>."),
            ("Tarik Simpulan Terkuat", "Gabungan dua penyebab yang menaikkan pengunjung adalah <code>(LM ∨ PF) → PM</code>: <b>Lokakarya mural atau pameran fotografi menaikkan pengunjung balai (Opsi C)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Mengubah lokasi ('di tempat lain') yang tidak didukung teks."),
            "B": ("salah", "Terlalu jauh / menyimpulkan penurunan saat pameran tidak ada tanpa data teks."),
            "C": ("benar", "Sesuai langsung dengan peta hubungan (LM ∨ PF) → PM dan paling hemat asumsi."),
            "D": ("salah", "Bertentangan langsung dengan teks bahwa pemutaran film dokumenter tidak meningkatkan pengunjung."),
            "E": ("salah", "Terlalu luas dan mutlak ('semua kegiatan seni pasti'), padahal film dokumenter tidak menaikkan pengunjung."),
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
        "category": "Simpulan Paling Mungkin · Pola (A ∨ B) → C",
        "stem": (
            "Ketika kelas membuat ringkasan bersama, sebagian besar siswa lebih cepat memahami bacaan. "
            "Ketika guru memberikan peta konsep, sebagian besar siswa juga lebih cepat memahami bacaan. "
            "Namun, ketika guru hanya membacakan ulang teks, kecepatan pemahaman siswa tidak berubah."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah pernyataan yang PALING MUNGKIN BENAR?",
        "options": {
            "A": "Membacakan ulang teks selalu membuat siswa lebih paham.",
            "B": "Ringkasan bersama atau peta konsep membantu pemahaman bacaan.",
            "C": "Peta konsep tidak berhubungan dengan pemahaman bacaan siswa.",
            "D": "Siswa memahami bacaan hanya jika membuat ringkasan bersama.",
            "E": "Semua cara belajar pasti mempercepat pemahaman bacaan.",
        },
        "answer": "B",
        "key_concept": "Satukan dua kondisi yang terbukti berhasil (RB → PB dan PK → PB) menjadi (RB ∨ PK) → PB tanpa kata mutlak 'semua' atau 'hanya jika'.",
        "steps": [
            ("Buat Singkatan Peristiwa", "<code>RB</code> = ringkasan bersama, <code>PK</code> = peta konsep, <code>BU</code> = baca ulang, <code>PB</code> = pemahaman lebih cepat."),
            ("Petakan Hubungan", "<code>RB → PB</code>, <code>PK → PB</code>, dan <code>BU → ~PB</code>."),
            ("Pilih Opsi Paling Kuat", "Simpulan paling kuat: <code>(RB ∨ PK) → PB</code> → <b>Ringkasan bersama atau peta konsep membantu pemahaman bacaan (Opsi B)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Bertentangan dengan teks: membacakan ulang teks tidak mengubah kecepatan pemahaman."),
            "B": ("benar", "Merangkum tepat pola (RB ∨ PK) → PB secara proporsional dan dekat dengan teks."),
            "C": ("salah", "Bertentangan dengan teks yang menyebut peta konsep mempercepat pemahaman sebagian besar siswa."),
            "D": ("salah", "Terlalu mutlak ('hanya jika'), mengabaikan peta konsep yang juga terbukti membantu."),
            "E": ("salah", "Terlalu luas & mutlak ('semua cara belajar pasti'), padahal membacakan ulang teks tidak mengubah pemahaman."),
        },
    },
    "K1-03": {
        "id": "K1-03",
        "source_quiz": "Kuis 1",
        "source_num": 3,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Pernyataan Paling Didukung Teks",
        "stem": (
            "Sebuah komunitas menanam sayuran di lahan kosong. Setelah pengurus membagikan panduan "
            "perawatan tanaman, lebih banyak anggota datang menyiram tanaman pada sore hari. "
            "Belum ada data yang menunjukkan bahwa hasil panen meningkat."
        ),
        "prompt": "Pernyataan yang PALING DIDUKUNG oleh teks adalah ....",
        "options": {
            "A": "Panduan perawatan pasti meningkatkan hasil panen komunitas.",
            "B": "Semua anggota komunitas mulai menyiram tanaman setiap sore.",
            "C": "Setelah panduan dibagikan, lebih banyak anggota menyiram tanaman.",
            "D": "Anggota yang tidak membaca panduan tidak pernah menyiram tanaman.",
            "E": "Hasil panen meningkat karena anggota menyiram tanaman sore hari.",
        },
        "answer": "C",
        "key_concept": "Patuhi batas data teks! Jika teks menyatakan 'belum ada data tentang hasil panen', langsung eliminasi semua opsi yang mengklaim hasil panen meningkat.",
        "steps": [
            ("Ambil Informasi Utama", "Fakta 1: Panduan perawatan dibagikan → lebih banyak anggota menyiram tanaman sore hari. Fakta 2: <b>Belum ada data</b> hasil panen meningkat."),
            ("Uji Opsi Terhadap Batas Teks", "Opsi A &amp; E melanggar batas data (membahas hasil panen). Opsi B terlalu luas ('semua anggota'). Opsi D menambah asumsi baru."),
            ("Simpulan Paling Aman", "<b>Setelah panduan dibagikan, lebih banyak anggota menyiram tanaman (Opsi C)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Terlalu jauh dan mutlak ('pasti meningkatkan hasil panen'), padahal belum ada data hasil panen."),
            "B": ("salah", "Terlalu luas: teks hanya menyebut 'lebih banyak anggota', bukan 'semua anggota'."),
            "C": ("benar", "Langsung didukung teks secara persis tanpa menambah asumsi apa pun."),
            "D": ("salah", "Menambah informasi di luar teks mengenai anggota yang tidak membaca panduan."),
            "E": ("salah", "Bertentangan dengan pernyataan bahwa belum ada data hasil panen meningkat."),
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
        "category": "Pernyataan Paling Didukung Teks",
        "stem": (
            "Sebuah kantin sekolah menambah menu buah potong. Setelah menu tersebut tersedia, "
            "beberapa siswa yang biasanya tidak membeli buah mulai membelinya saat jam istirahat. "
            "Sekolah belum mencatat apakah kebiasaan makan sehat siswa secara umum berubah."
        ),
        "prompt": "Pernyataan yang PALING DIDUKUNG oleh teks adalah ....",
        "options": {
            "A": "Menu buah potong membuat semua siswa makan lebih sehat.",
            "B": "Beberapa siswa mulai membeli buah setelah menu itu tersedia.",
            "C": "Siswa yang tidak membeli buah pasti tidak suka makanan sehat.",
            "D": "Kebiasaan makan sehat seluruh siswa berubah karena menu baru.",
            "E": "Menu buah potong selalu lebih disukai daripada menu lain.",
        },
        "answer": "B",
        "key_concept": "Jaga cakupan kuantor ('beberapa siswa') dan jangan menyimpulkan dampak umum yang secara eksplisit disebut belum dicatat.",
        "steps": [
            ("Ambil Informasi Utama", "Setelah menu buah potong tersedia, <b>beberapa siswa</b> yang biasanya tidak membeli buah mulai membelinya. Kebiasaan makan sehat umum belum dicatat."),
            ("Eliminasi Jebakan Cakupan & Mutlak", "Opsi A &amp; D meluas ke 'semua/seluruh siswa' &amp; 'kebiasaan makan sehat'. Opsi C &amp; E memakai kata mutlak ('pasti', 'selalu') tanpa bukti."),
            ("Simpulan Paling Didukung", "<b>Beberapa siswa mulai membeli buah setelah menu itu tersedia (Opsi B)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Terlalu luas ('semua siswa') dan melampaui catatan sekolah soal kebiasaan makan sehat."),
            "B": ("benar", "Sesuai tepat dengan fakta teks, menjaga cakupan 'beberapa siswa', dan hemat asumsi."),
            "C": ("salah", "Menambah asumsi liar mengenai alasan siswa yang tidak membeli buah."),
            "D": ("salah", "Bertentangan dengan teks bahwa sekolah belum mencatat perubahan kebiasaan makan sehat umum."),
            "E": ("salah", "Terlalu mutlak ('selalu lebih disukai') dan tidak ada perbandingan kesukaan menu lain di teks."),
        },
    },
    "K1-05": {
        "id": "K1-05",
        "source_quiz": "Kuis 1",
        "source_num": 5,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Simpulan Kuantor Sebagian (Counterexample)",
        "stem": (
            "Beberapa peserta yang jarang bertanya saat pelatihan tetap mampu menyelesaikan tugas "
            "praktik dengan benar. Sebagian peserta yang sering bertanya justru masih keliru saat "
            "mengerjakan tugas praktik."
        ),
        "prompt": "Kesimpulan yang PALING TEPAT berdasarkan informasi tersebut adalah ....",
        "options": {
            "A": "Peserta yang sering bertanya selalu keliru saat praktik.",
            "B": "Peserta yang jarang bertanya pasti lebih memahami materi.",
            "C": "Bertanya saat pelatihan tidak selalu menjamin tugas benar.",
            "D": "Peserta yang tidak bertanya tidak memahami tugas praktik.",
            "E": "Semua peserta yang jarang bertanya mampu mengerjakan tugas.",
        },
        "answer": "C",
        "key_concept": "Data 'sebagian A mengalami ~B' cukup untuk menyimpulkan secara aman bahwa 'A tidak selalu menjamin B', bukan untuk menggeneralisasi 'semua/selalu'.",
        "steps": [
            ("Identifikasi Dua Fakta Sebagian", "(1) Ada peserta jarang bertanya tetapi tugas benar. (2) Ada peserta sering bertanya tetapi masih keliru."),
            ("Uji Opsi Terlalu Luas/Pasti", "Opsi A ('selalu'), B ('pasti'), D (menyeluruh), dan E ('semua') semuanya over-generalization."),
            ("Pilih Simpulan Teraman", "Karena sebagian yang sering bertanya masih keliru, maka <b>bertanya saat pelatihan tidak selalu menjamin tugas benar (Opsi C)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Terlalu mutlak ('selalu keliru'), teks hanya menyebut 'sebagian peserta'."),
            "B": ("salah", "Terlalu pasti ('pasti lebih memahami') tanpa data seluruh peserta."),
            "C": ("benar", "Simpulan paling aman & tepat: keberadaan peserta yang sering bertanya namun keliru membuktikan bertanya tidak selalu menjamin benar."),
            "D": ("salah", "Bertentangan dengan fakta pertama bahwa beberapa yang jarang bertanya mampu menyelesaikan tugas benar."),
            "E": ("salah", "Terlalu luas ('semua peserta'), padahal teks hanya menyebut 'beberapa peserta'."),
        },
    },
    "K1-06": {
        "id": "K1-06",
        "source_quiz": "Kuis 1",
        "source_num": 6,
        "stars": 1,
        "section": 1,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Simpulan Paling Kuat & Proporsional",
        "stem": (
            "Sebuah sekolah mengadakan sesi refleksi belajar setiap Jumat. Setelah beberapa minggu, "
            "sebagian siswa menyatakan bahwa mereka lebih mudah mengetahui kelemahan belajar masing-masing. "
            "Belum ada data yang menunjukkan bahwa nilai ujian semua siswa meningkat."
        ),
        "prompt": "Simpulan yang PALING KUAT berdasarkan informasi tersebut adalah ....",
        "options": {
            "A": "Sesi refleksi belajar adalah satu-satunya cara mengenali kelemahan belajar.",
            "B": "Sesi refleksi belajar pasti meningkatkan nilai ujian seluruh siswa.",
            "C": "Siswa yang tidak ikut sesi refleksi tidak akan mengetahui kelemahannya.",
            "D": "Nilai ujian semua siswa meningkat setelah sesi refleksi belajar.",
            "E": "Sesi refleksi belajar berkaitan dengan kesadaran sebagian siswa terhadap kelemahannya.",
        },
        "answer": "E",
        "key_concept": "Dalam Penalaran Induktif, kata yang proporsional ('berkaitan dengan', 'sebagian siswa') jauh lebih kuat daripada kata ekstrem ('satu-satunya', 'pasti', 'tidak akan').",
        "steps": [
            ("Saring Fakta Utama", "Sesi refleksi berjalan → <b>sebagian siswa</b> lebih mudah tahu kelemahan belajarnya. Nilai ujian semua siswa <b>belum ada datanya</b>."),
            ("Singkirkan Opsi Mutlak & Terlalu Jauh", "Opsi B &amp; D melompat ke nilai ujian semua siswa. Opsi A ('satu-satunya') &amp; C ('tidak akan') terlalu mutlak."),
            ("Pilih Opsi Terkuat", "<b>Sesi refleksi belajar berkaitan dengan kesadaran sebagian siswa terhadap kelemahannya (Opsi E)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Terlalu mutlak ('satu-satunya cara'), tidak pernah dinyatakan dalam teks."),
            "B": ("salah", "Terlalu jauh & bertentangan dengan pernyataan belum ada data kenaikan nilai ujian."),
            "C": ("salah", "Terlalu mutlak ('tidak akan mengetahui') dan menambah asumsi di luar teks."),
            "D": ("salah", "Bertentangan langsung dengan kalimat terakhir teks."),
            "E": ("benar", "Proporsional, menjaga batasan 'sebagian siswa', dan selaras penuh dengan isi teks."),
        },
    },

    # =========================================================================
    # KUIS 2 — MENJELASKAN PERBEDAAN DAN FENOMENA (6 SOAL · 1 ⭐)
    # =========================================================================
    "K2-01": {
        "id": "K2-01",
        "source_quiz": "Kuis 2",
        "source_num": 1,
        "stars": 1,
        "section": 2,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Menjelaskan Perubahan Kondisi (TLA → AK)",
        "stem": (
            "Sebuah ruang baca warga awalnya ramai dikunjungi anak-anak setiap sore. Setelah jadwal "
            "penjaga ruang baca dikurangi, ruang baca sering tutup lebih awal. Dalam dua bulan terakhir, "
            "jumlah anak yang datang semakin sedikit."
        ),
        "prompt": "Manakah pernyataan yang PALING MUNGKIN menjelaskan perubahan tersebut?",
        "options": {
            "A": "Anak-anak mulai memiliki lebih banyak tugas sekolah.",
            "B": "Ruang baca sering tutup sebelum anak-anak sempat datang.",
            "C": "Warga sekitar mulai membangun taman kecil di dekat ruang baca.",
            "D": "Buku cerita di ruang baca memiliki sampul yang beragam.",
            "E": "Beberapa anak lebih suka membaca di rumah masing-masing.",
        },
        "answer": "B",
        "key_concept": "Hubungkan langsung kondisi pemicu yang disebut teks (tutup lebih awal) dengan kondisi akhir (anak berkurang) tanpa mencari faktor luar teks.",
        "steps": [
            ("Buat Singkatan & Peta Perubahan", "<code>TLA</code> = tutup lebih awal, <code>AK</code> = anak yang datang berkurang. Peta hubungan: <code>TLA → AK</code>."),
            ("Cek Kedekatan dengan Teks", "Perubahan drastis terjadi <b>setelah jadwal penjaga dikurangi dan ruang baca sering tutup lebih awal</b>."),
            ("Pilih Penjelasan Paling Langsung", "<b>Ruang baca sering tutup sebelum anak-anak sempat datang (Opsi B)</b> — paling dekat dengan teks dan hemat asumsi."),
        ],
        "option_analysis": {
            "A": ("salah", "Dugaan di luar teks; tidak terhubung langsung dengan fakta jadwal penjaga dikurangi."),
            "B": ("benar", "Langsung menjembatani pemicu di teks (tutup lebih awal) dengan akibatnya (jumlah anak menurun)."),
            "C": ("salah", "Menambah faktor eksternal (taman kecil) yang tidak ada di teks."),
            "D": ("salah", "Tidak relevan menjelaskan penurunan pengunjung."),
            "E": ("salah", "Dugaan umum yang tidak menjelaskan mengapa terjadi perubahan setelah jadwal penjaga dikurangi."),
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
        "category": "Menjelaskan Perbedaan Dua Kelompok (BM → SB)",
        "stem": (
            "Dua kelas mengikuti kegiatan membaca mandiri selama satu bulan. Kelas A diberi daftar bacaan "
            "yang sesuai minat siswa, sedangkan Kelas B diberi daftar bacaan yang sama untuk semua siswa. "
            "Setelah satu bulan, siswa Kelas A lebih banyak menyelesaikan bacaan dibandingkan siswa Kelas B."
        ),
        "prompt": "Manakah pernyataan yang PALING MUNGKIN menjelaskan perbedaan tersebut?",
        "options": {
            "A": "Guru Kelas B tidak pernah memeriksa kegiatan membaca.",
            "B": "Siswa Kelas B memiliki lebih banyak waktu luang.",
            "C": "Semua siswa Kelas A pasti lebih rajin daripada Kelas B.",
            "D": "Siswa Kelas A mendapat bacaan yang lebih sesuai minatnya.",
            "E": "Bacaan yang sama selalu membuat siswa cepat bosan.",
        },
        "answer": "D",
        "key_concept": "Untuk menjelaskan perbedaan hasil dua kelompok, pilih variabel perbedaan perlakuan yang secara eksplisit tertulis di teks dan searah dengan hasil.",
        "steps": [
            ("Bandingkan Perlakuan Kelas A vs B", "Variabel pembeda utama di teks: Kelas A mendapat <b>bacaan sesuai minat</b> (<code>BM</code>), sedangkan Kelas B seragam."),
            ("Petakan Hubungan", "<code>BM → SB</code> (bacaan sesuai minat → siswa menyelesaikan bacaan lebih banyak)."),
            ("Uji Opsi", "Opsi D paling langsung dan hemat asumsi. Opsi C &amp; E terlalu mutlak, Opsi B berlawanan arah, Opsi A menambah info baru."),
        ],
        "option_analysis": {
            "A": ("salah", "Menambah asumsi baru tentang guru Kelas B yang tidak disebutkan teks."),
            "B": ("salah", "Berlawanan arah: jika Kelas B punya waktu luang lebih banyak, seharusnya Kelas B yang unggul."),
            "C": ("salah", "Terlalu mutlak ('semua siswa pasti lebih rajin') tanpa dasar data."),
            "D": ("benar", "Langsung mengacu pada perbedaan perlakuan yang tertulis di teks (BM → SB)."),
            "E": ("salah", "Terlalu mutlak dengan kata 'selalu'."),
        },
    },
    "K2-03": {
        "id": "K2-03",
        "source_quiz": "Kuis 2",
        "source_num": 3,
        "stars": 1,
        "section": 2,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Menjelaskan Fenomena Penurunan (ST → JS)",
        "stem": (
            "Sebuah koperasi sekolah menyediakan kotak saran untuk menampung masukan siswa. Pada bulan "
            "pertama, banyak siswa menulis saran. Namun, pada bulan berikutnya jumlah saran menurun tajam "
            "meskipun kotak saran tetap tersedia di tempat yang sama."
        ),
        "prompt": "Manakah pernyataan yang PALING MUNGKIN menjelaskan penurunan jumlah saran tersebut?",
        "options": {
            "A": "Siswa tidak lagi melihat kotak saran di sekolah.",
            "B": "Banyak saran sebelumnya tidak mendapat tanggapan.",
            "C": "Kotak saran diletakkan di dekat papan pengumuman.",
            "D": "Siswa kelas akhir sedang menghadapi ujian praktik.",
            "E": "Koperasi sekolah menjual alat tulis yang lebih beragam.",
        },
        "answer": "B",
        "key_concept": "Jika fasilitas tetap tersedia di tempat yang sama namun partisipasi anjlok setelah bulan pertama, penyebab paling langsung adalah hilangnya umpan balik/tanggapan.",
        "steps": [
            ("Identifikasi Kontras Fenomena", "Bulan 1 ramai saran → Bulan 2 turun tajam, <b>padahal kotak saran tetap di tempat yang sama</b>."),
            ("Petakan Hubungan", "<code>ST</code> = saran tidak ditanggapi, <code>JS</code> = jumlah saran menurun → <code>ST → JS</code>."),
            ("Bandingkan Kekuatan Opsi", "Opsi B menjelaskan penurunan motivasi menulis saran secara paling langsung. Opsi A bertentangan dengan fakta lokasi tetap; D hanya menyasar sebagian kecil siswa (kelas akhir)."),
        ],
        "option_analysis": {
            "A": ("salah", "Bertentangan dengan teks karena kotak saran tetap tersedia di tempat yang sama."),
            "B": ("benar", "Penyebab paling langsung mengapa siswa yang awalnya antusias menulis saran berhenti melakukannya."),
            "C": ("salah", "Lokasi dekat papan pengumuman justru strategis, tidak menjelaskan penurunan."),
            "D": ("salah", "Hanya berdampak pada siswa kelas akhir (sebagian kecil), tidak sekuat Opsi B untuk penurunan tajam keseluruhan."),
            "E": ("salah", "Tidak menjelaskan mengapa jumlah saran turun tajam."),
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
        "category": "Menjelaskan Fenomena (TMP → PM)",
        "stem": (
            "Sebuah sekolah membuat pengumuman lomba poster melalui papan informasi. Namun, hanya sedikit "
            "siswa yang mendaftar. Setelah ditelusuri, banyak siswa mengatakan mereka jarang melewati area "
            "papan informasi tersebut."
        ),
        "prompt": "Manakah pernyataan yang PALING MUNGKIN menjelaskan sedikitnya pendaftar lomba?",
        "options": {
            "A": "Tema lomba poster terlalu mudah bagi sebagian siswa.",
            "B": "Banyak siswa tidak melihat pengumuman lomba poster.",
            "C": "Hadiah lomba poster pasti kurang menarik bagi siswa.",
            "D": "Semua siswa lebih suka lomba pidato daripada poster.",
            "E": "Papan informasi sekolah selalu berisi pengumuman lama.",
        },
        "answer": "B",
        "key_concept": "Gunakan hasil penelusuran langsung dari teks ('jarang melewati area papan informasi') sebagai jembatan terpendek menuju fenomena.",
        "steps": [
            ("Ambil Hasil Penelusuran Teks", "Pengumuman dipasang di papan informasi → banyak siswa <b>jarang melewati area papan tersebut</b> → pendaftar sedikit."),
            ("Petakan Hubungan", "<code>TMP</code> = tidak melihat pengumuman, <code>PM</code> = pendaftar sedikit → <code>TMP → PM</code>."),
            ("Pilih Opsi Terdekat", "<b>Banyak siswa tidak melihat pengumuman lomba poster (Opsi B)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Tidak menjelaskan mengapa sedikit yang mendaftar dan tidak didukung teks."),
            "B": ("benar", "Konsekuensi paling langsung dari fakta bahwa banyak siswa jarang melewati papan informasi."),
            "C": ("salah", "Terlalu pasti ('pasti kurang menarik') dan menambah asumsi luar teks."),
            "D": ("salah", "Terlalu luas ('semua siswa') dan tidak disebut di teks."),
            "E": ("salah", "Terlalu mutlak ('selalu') dan mengabaikan fakta utama bahwa siswa jarang lewat."),
        },
    },
    "K2-05": {
        "id": "K2-05",
        "source_quiz": "Kuis 2",
        "source_num": 5,
        "stars": 1,
        "section": 2,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Simpulan Induktif dari Gabungan Indikator",
        "stem": (
            "Seorang siswa biasanya masuk kelas tepat waktu. Dalam beberapa hari terakhir, ia beberapa "
            "kali terlambat masuk pelajaran pertama dan terlihat membawa alat musik. Pada minggu yang sama, "
            "sekolah sedang menyiapkan pentas seni, dan beberapa siswa diminta berlatih sebelum jam pelajaran dimulai."
        ),
        "prompt": "Berdasarkan informasi tersebut, simpulan yang PALING MUNGKIN BENAR adalah ....",
        "options": {
            "A": "Alat musik membuat semua siswa datang terlambat.",
            "B": "Siswa tersebut selalu terlambat setiap ada kegiatan sekolah.",
            "C": "Siswa tersebut tidak lagi peduli pada aturan sekolah.",
            "D": "Siswa tersebut terlambat karena mengikuti latihan pentas seni.",
            "E": "Pentas seni pasti mengganggu seluruh kegiatan belajar.",
        },
        "answer": "D",
        "key_concept": "Satukan seluruh petunjuk (indikator) yang terjadi pada waktu bersamaan: membawa alat musik + minggu persiapan pentas seni + latihan sebelum jam pelajaran.",
        "steps": [
            ("Kumpulkan Indikator Teks", "<code>AM</code> = membawa alat musik, <code>LPS</code> = latihan pentas seni sebelum jam pelajaran, <code>TL</code> = terlambat masuk pelajaran pertama."),
            ("Petakan Dugaan Terkuat", "<code>AM + info pentas seni → LPS → TL</code>."),
            ("Uji Opsi Lain", "Opsi A, B, E terlalu luas/mutlak ('semua', 'selalu', 'pasti seluruh'). Opsi C menghakimi sikap siswa tanpa bukti. Jadi <b>Opsi D</b> paling kuat."),
        ],
        "option_analysis": {
            "A": ("salah", "Terlalu luas ('semua siswa') dan tidak akurat."),
            "B": ("salah", "Terlalu mutlak ('selalu terlambat setiap ada kegiatan'), padahal biasanya ia tepat waktu."),
            "C": ("salah", "Lompatan penilaian sikap tanpa dukungan bukti yang cukup."),
            "D": ("benar", "Menggabungkan semua indikator teks secara langsung, logis, dan paling hemat asumsi."),
            "E": ("salah", "Terlalu luas dan mutlak ('pasti mengganggu seluruh kegiatan belajar')."),
        },
    },
    "K2-06": {
        "id": "K2-06",
        "source_quiz": "Kuis 2",
        "source_num": 6,
        "stars": 1,
        "section": 2,
        "difficulty": "Dasar",
        "duration_sec": 40,
        "category": "Menjelaskan Fenomena Tersurat (BMD → SP)",
        "stem": (
            "Sebuah kelas membuat aturan belajar berpasangan agar siswa lebih aktif berdiskusi. "
            "Setelah aturan itu diterapkan, beberapa siswa memang lebih sering berdiskusi. Namun, "
            "sebagian siswa tetap pasif karena mereka belum memahami materi dasar yang sedang dibahas."
        ),
        "prompt": "Manakah pernyataan yang PALING MUNGKIN menjelaskan mengapa sebagian siswa tetap pasif?",
        "options": {
            "A": "Aturan belajar berpasangan hanya cocok untuk pelajaran seni.",
            "B": "Belajar berpasangan selalu membuat siswa pasif.",
            "C": "Semua siswa lebih nyaman belajar sendiri.",
            "D": "Diskusi kelas tidak pernah membantu pemahaman siswa.",
            "E": "Mereka belum memahami materi dasar yang dibahas.",
        },
        "answer": "E",
        "key_concept": "Jika teks sudah menyebutkan faktor penyebab secara tersurat ('karena mereka belum memahami materi dasar'), jangan mencari-cari asumsi lain!",
        "steps": [
            ("Temukan Penyebab Tersurat", "Teks langsung menulis: <i>'sebagian siswa tetap pasif <b>karena mereka belum memahami materi dasar yang sedang dibahas</b>'</i>."),
            ("Petakan Hubungan", "<code>BMD</code> = belum memahami materi dasar, <code>SP</code> = siswa tetap pasif → <code>BMD → SP</code>."),
            ("Pilih Jawaban", "<b>Mereka belum memahami materi dasar yang dibahas (Opsi E)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Menambah informasi luar teks dan terlalu sempit ('hanya cocok untuk seni')."),
            "B": ("salah", "Terlalu mutlak ('selalu') dan bertentangan dengan fakta bahwa beberapa siswa lebih aktif."),
            "C": ("salah", "Terlalu luas ('semua siswa') dan tidak didukung teks."),
            "D": ("salah", "Terlalu mutlak ('tidak pernah') serta tidak didukung teks."),
            "E": ("benar", "Sesuai 100% dengan faktor penyebab yang langsung disebutkan di dalam teks."),
        },
    },

    # =========================================================================
    # KUIS 3 — ARGUMEN, ASUMSI, PENGUAT, PELEMAH & FAKTA (8 SOAL · 1 ⭐)
    # =========================================================================
    "K3-01": {
        "id": "K3-01",
        "source_quiz": "Kuis 3",
        "source_num": 1,
        "stars": 1,
        "section": 3,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Asumsi Dasar Argumen (Alasan + Asumsi → Klaim)",
        "stem": (
            "Banyak siswa kelas XI mulai membawa botol minum sendiri ke sekolah. Pengurus OSIS "
            "menyimpulkan bahwa kebiasaan tersebut dapat mengurangi sampah plastik di lingkungan sekolah."
        ),
        "prompt": "Pernyataan yang PALING MENDASARI argumen OSIS adalah ....",
        "options": {
            "A": "Botol minum sendiri biasanya dapat digunakan berulang kali.",
            "B": "Siswa kelas XI lebih sering mengikuti kegiatan OSIS.",
            "C": "Sampah plastik di sekolah hanya berasal dari kantin.",
            "D": "Semua siswa kelas XI selalu membawa botol minum.",
            "E": "Sekolah sudah lama memiliki tempat sampah terpisah.",
        },
        "answer": "A",
        "key_concept": "Asumsi adalah jembatan logis antara Alasan (BM) dan Klaim (SPB). Uji dengan negasi: jika botol minum sendiri tidak bisa dipakai ulang, klaim OSIS langsung runtuh!",
        "steps": [
            ("Pisahkan Alasan & Klaim", "Alasan: <code>BM</code> = membawa botol minum sendiri. Klaim OSIS: <code>SPB</code> = sampah plastik berkurang (<code>BM → SPB</code>)."),
            ("Cari Jembatan Asumsi", "Mengapa membawa botol sendiri bisa mengurangi sampah plastik? Karena botol itu <b>dapat digunakan berulang kali</b> (menggantikan botol plastik sekali pakai)."),
            ("Verifikasi Uji Negasi", "Jika botol minum sendiri tidak bisa dipakai berulang kali, kebiasaan itu tidak akan mengurangi sampah plastik → <b>Opsi A</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Menjadi jembatan logis utama yang menghubungkan kebiasaan membawa botol sendiri dengan berkurangnya sampah plastik."),
            "B": ("salah", "Tidak relevan dengan pengurangan sampah plastik."),
            "C": ("salah", "Terlalu mutlak ('hanya berasal dari kantin') dan tidak diperlukan untuk argumen OSIS."),
            "D": ("salah", "Bertentangan dengan teks yang menyebut 'banyak siswa', bukan 'semua siswa selalu'."),
            "E": ("salah", "Tempat sampah terpisah tidak menjembatani alasan membawa botol minum dengan berkurangnya sampah plastik."),
        },
    },
    "K3-02": {
        "id": "K3-02",
        "source_quiz": "Kuis 3",
        "source_num": 2,
        "stars": 1,
        "section": 3,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Asumsi Dasar Argumen (DS → MJ + Asumsi → P)",
        "stem": (
            "Sebuah komunitas belajar menyatakan bahwa diskusi singkat sebelum mengerjakan latihan "
            "dapat meningkatkan pemahaman anggota. Alasannya, setelah diskusi singkat dilakukan, "
            "anggota lebih mudah menjelaskan alasan dari jawaban yang mereka pilih."
        ),
        "prompt": "Pernyataan yang PALING MENDASARI argumen tersebut adalah ....",
        "options": {
            "A": "Kemampuan menjelaskan alasan jawaban menunjukkan pemahaman yang lebih baik.",
            "B": "Semua anggota komunitas selalu hadir dalam diskusi singkat.",
            "C": "Latihan yang diberikan komunitas selalu mudah dikerjakan.",
            "D": "Diskusi singkat membuat anggota tidak perlu belajar mandiri.",
            "E": "Anggota komunitas lebih menyukai diskusi daripada latihan.",
        },
        "answer": "A",
        "key_concept": "Saat argumen melompat dari indikator bukti (MJ) menuju klaim hasil (P), asumsi dasarnya pasti berbunyi: indikator bukti (MJ) menandakan hasil (P)!",
        "steps": [
            ("Petakan Struktur Argumen", "<code>DS</code> = diskusi singkat, <code>MJ</code> = mampu menjelaskan alasan jawaban, <code>P</code> = pemahaman meningkat."),
            ("Temukan Celah Argumen", "Teks menyebut <code>DS → MJ</code>, lalu menyimpulkan <code>DS → P</code>. Celah yang harus dijembatani: <code>MJ + asumsi → P</code>."),
            ("Simpulkan Asumsi Wajib", "Harus diasumsikan bahwa <b>kemampuan menjelaskan alasan jawaban menunjukkan pemahaman yang lebih baik (Opsi A)</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Tepat menjembatani alasan (MJ) menuju klaim (P)."),
            "B": ("salah", "Terlalu mutlak ('semua selalu hadir') dan tidak menjembatani MJ ke P."),
            "C": ("salah", "Justru melemahkan argumen jika latihan selalu mudah, bukan mendasarinya."),
            "D": ("salah", "Berlebihan dan tidak diperlukan untuk menghubungkan diskusi dengan pemahaman."),
            "E": ("salah", "Preferensi menyukai diskusi tidak menghubungkan penjelasan alasan jawaban dengan pemahaman."),
        },
    },
    "K3-03": {
        "id": "K3-03",
        "source_quiz": "Kuis 3",
        "source_num": 3,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Memperkuat Argumen · Bukti Sejalan (AR → PM)",
        "stem": (
            "Pemilik toko roti menyatakan bahwa aroma roti yang keluar dari dapur membuat lebih banyak "
            "orang masuk ke toko. Ia melihat jumlah pengunjung meningkat setelah pintu dapur dibuka pada pagi hari."
        ),
        "prompt": "Pernyataan yang PALING MEMPERKUAT argumen pemilik toko adalah ....",
        "options": {
            "A": "Pengunjung paling banyak datang saat aroma roti baru tercium.",
            "B": "Toko roti tersebut menjual banyak jenis minuman dingin.",
            "C": "Pintu dapur biasanya ditutup kembali pada siang hari.",
            "D": "Beberapa pelanggan membeli roti untuk keluarga mereka.",
            "E": "Toko roti lain juga buka pada pagi hari.",
        },
        "answer": "A",
        "key_concept": "Penguat yang baik menunjukkan bukti tambahan yang secara langsung mengokohkan korelasi tepat waktu antara penyebab (AR) dan akibat (PM).",
        "steps": [
            ("Identifikasi Klaim Utama", "<code>AR</code> = aroma roti tercium, <code>PM</code> = pengunjung masuk meningkat. Klaim pemilik toko: <code>AR → PM</code>."),
            ("Cari Opsi yang Mengokohkan AR → PM", "Opsi A menunjukkan bahwa lonjakan pengunjung memang memuncak <b>tepat saat aroma roti baru tercium</b>."),
            ("Singkirkan Detail Netral", "Opsi B, C, D, dan E hanya detail latar yang tidak membuktikan aroma roti menarik pengunjung → <b>Opsi A</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Memperkuat langsung hubungan sebab-akibat antara terciumnya aroma roti dan lonjakan pengunjung."),
            "B": ("salah", "Tidak relevan (justru bisa jadi faktor lain, bukan penguat aroma roti)."),
            "C": ("salah", "Fakta operasional siang hari tanpa informasi apakah pengunjung ikut turun."),
            "D": ("salah", "Tujuan pembelian pelanggan tidak memperkuat peran aroma roti."),
            "E": ("salah", "Jam buka toko lain tidak mendukung klaim aroma roti toko ini."),
        },
    },
    "K3-04": {
        "id": "K3-04",
        "source_quiz": "Kuis 3",
        "source_num": 4,
        "stars": 1,
        "section": 4,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Memperkuat Argumen · Bukti Pembanding (~A → ~B)",
        "stem": (
            "Seorang pelatih menyatakan bahwa latihan peregangan sebelum olahraga membuat peserta lebih "
            "siap mengikuti sesi utama. Ia melihat peserta yang melakukan peregangan tampak lebih mudah "
            "mengikuti gerakan awal."
        ),
        "prompt": "Pernyataan yang PALING MEMPERKUAT argumen pelatih adalah ....",
        "options": {
            "A": "Peserta yang tidak melakukan peregangan lebih sering kesulitan mengikuti gerakan awal.",
            "B": "Sesi utama olahraga dilakukan di lapangan sekolah.",
            "C": "Beberapa peserta membawa perlengkapan olahraga sendiri.",
            "D": "Latihan peregangan dilakukan selama lima menit.",
            "E": "Pelatih menggunakan peluit saat memulai latihan.",
        },
        "answer": "A",
        "key_concept": "Salah satu cara terkuat untuk memperkuat klaim A → B adalah bukti kelompok pembanding (kontrol): saat ~A terjadi, hasil B juga menurun (~B)!",
        "steps": [
            ("Identifikasi Klaim Pelatih", "<code>LP</code> = latihan peregangan, <code>SM</code> = siap mengikuti sesi utama. Argumen pelatih: <code>LP → SM</code>."),
            ("Cari Bukti Kontrol (~LP → ~SM)", "Opsi A menunjukkan pembanding: ketika peserta <b>tidak</b> peregangan (<code>~LP</code>), mereka lebih sering kesulitan gerak awal (kesiapan rendah)."),
            ("Singkirkan Detail Latar", "Opsi B–E hanya detail teknis (lokasi, perlengkapan, durasi, peluit) yang netral → <b>Opsi A</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Memberi bukti perbandingan kontrol (~LP → lebih sering kesulitan) yang sangat mengokohkan klaim LP → SM."),
            "B": ("salah", "Detail lokasi tidak berkaitan dengan efektivitas peregangan."),
            "C": ("salah", "Perlengkapan pribadi tidak mendukung klaim hubungan peregangan dan kesiapan."),
            "D": ("salah", "Durasi peregangan saja tidak membuktikan peregangan meningkatkan kesiapan."),
            "E": ("salah", "Penggunaan peluit tidak relevan dengan efek latihan peregangan."),
        },
    },
    "K3-05": {
        "id": "K3-05",
        "source_quiz": "Kuis 3",
        "source_num": 5,
        "stars": 1,
        "section": 4,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Memperlemah Argumen · Penyebab Alternatif",
        "stem": (
            "Pengurus perpustakaan menyatakan bahwa papan rekomendasi buku membuat peminjaman buku meningkat. "
            "Alasannya, setelah papan rekomendasi dipasang, jumlah buku yang dipinjam siswa bertambah."
        ),
        "prompt": "Pernyataan yang PALING MEMPERLEMAH argumen tersebut adalah ....",
        "options": {
            "A": "Pada minggu yang sama, guru memberi tugas membaca buku bebas.",
            "B": "Papan rekomendasi ditempatkan di dekat pintu masuk.",
            "C": "Beberapa siswa membaca rekomendasi sebelum memilih buku.",
            "D": "Buku yang direkomendasikan berasal dari berbagai genre.",
            "E": "Perpustakaan buka pada jam istirahat pertama dan kedua.",
        },
        "answer": "A",
        "key_concept": "Pelemah paling ampuh untuk argumen sebab-akibat A → B adalah hadirnya PENYEBAB ALTERNATIF (X) pada waktu yang sama!",
        "steps": [
            ("Identifikasi Klaim Pengurus", "<code>PR</code> = papan rekomendasi, <code>PBM</code> = peminjaman buku meningkat. Klaim: <code>PR → PBM</code>."),
            ("Cari Penyebab Alternatif", "Opsi A menghadirkan faktor lain di minggu yang sama: <b>guru memberi tugas membaca buku bebas</b>."),
            ("Dampak pada Argumen", "Peningkatan peminjaman buku bisa saja disebabkan tugas guru, bukan papan rekomendasi → <b>Opsi A paling memperlemah</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Memberikan penyebab alternatif kuat (tugas guru di minggu yang sama) yang menggoyahkan klaim PR → PBM."),
            "B": ("salah", "Lokasi strategis dekat pintu masuk justru cenderung mendukung visibilitas papan."),
            "C": ("salah", "Justru memperkuat argumen bahwa papan rekomendasi memang dipakai siswa."),
            "D": ("salah", "Variasi genre buku bersifat netral/cenderung positif terhadap papan rekomendasi."),
            "E": ("salah", "Jam buka perpustakaan tidak melemahkan hubungan papan rekomendasi dengan kenaikan peminjaman."),
        },
    },
    "K3-06": {
        "id": "K3-06",
        "source_quiz": "Kuis 3",
        "source_num": 6,
        "stars": 1,
        "section": 4,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Memperlemah Argumen · Penyebab Alternatif",
        "stem": (
            "Ketua klub sains berpendapat bahwa poster ajakan mengikuti eksperimen membuat anggota "
            "lebih tertarik hadir. Ia menyimpulkan hal itu karena kehadiran anggota meningkat setelah "
            "poster ditempel di kelas."
        ),
        "prompt": "Pernyataan yang PALING MEMPERLEMAH pendapat ketua klub adalah ....",
        "options": {
            "A": "Pada hari yang sama, klub sains membagikan alat percobaan gratis.",
            "B": "Poster ajakan ditempel di beberapa kelas yang berbeda.",
            "C": "Beberapa anggota membaca poster sebelum datang ke klub.",
            "D": "Eksperimen dilakukan setelah jam pelajaran selesai.",
            "E": "Poster tersebut memuat gambar alat laboratorium.",
        },
        "answer": "A",
        "key_concept": "Waspadai kesalahan 'terjadi setelah A berarti disebabkan A'! Kehadiran penyebab alternatif di hari yang sama langsung melemahkan klaim tersebut.",
        "steps": [
            ("Identifikasi Pendapat Ketua Klub", "<code>PA</code> = poster ajakan, <code>KH</code> = kehadiran meningkat. Klaim: <code>PA → KH</code>."),
            ("Temukan Penyebab Alternatif", "Opsi A menyebut pada hari yang sama klub <b>membagikan alat percobaan gratis</b>."),
            ("Simpulan Pelemah", "Anggota mungkin hadir karena alat gratis, bukan karena poster ajakan → <b>Opsi A paling memperlemah</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Menghadirkan penyebab alternatif (alat percobaan gratis pada hari yang sama) yang melemahkan klaim poster."),
            "B": ("salah", "Jangkauan penempelan poster bersifat netral/mendukung."),
            "C": ("salah", "Justru memperkuat bahwa poster dibaca sebelum kehadiran."),
            "D": ("salah", "Detail waktu pelaksanaan eksperimen tidak melemahkan peran poster."),
            "E": ("salah", "Isi visual poster tidak melemahkan argumen ketua klub."),
        },
    },
    "K3-07": {
        "id": "K3-07",
        "source_quiz": "Kuis 3",
        "source_num": 7,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Evaluasi Hubungan Fakta vs Klaim (LO4)",
        "stem": (
            '<b>Pernyataan Ketua RT:</b> <i>"Program ronda malam membuat warga lebih peduli terhadap keamanan lingkungan."</i><br>'
            '<div class="quote-stem"><b>Fakta:</b> Setelah program ronda malam berjalan, beberapa warga mulai melaporkan lampu jalan yang rusak dan gerbang yang tidak terkunci.</div>'
        ),
        "prompt": "Berdasarkan fakta tersebut, manakah pernyataan yang PALING TEPAT?",
        "options": {
            "A": "Fakta tersebut memperkuat pernyataan Ketua RT.",
            "B": "Fakta tersebut memperlemah pernyataan Ketua RT.",
            "C": "Fakta tersebut tidak berkaitan dengan keamanan lingkungan.",
            "D": "Fakta tersebut membuktikan semua warga ikut ronda malam.",
            "E": "Fakta tersebut menunjukkan ronda malam tidak diperlukan.",
        },
        "answer": "A",
        "key_concept": "Jika fakta lapangan menunjukkan indikator nyata yang sejalan dengan akibat pada klaim (RM → PK), maka fakta tersebut MEMPERKUAT (bukan 'membuktikan semua').",
        "steps": [
            ("Petakan Klaim Ketua RT", "<code>RM</code> = ronda malam, <code>PK</code> = warga peduli keamanan → <code>RM → PK</code>."),
            ("Cocokkan dengan Fakta", "Melaporkan lampu jalan rusak &amp; gerbang tidak terkunci adalah <b>wujud nyata kepedulian terhadap keamanan lingkungan</b>."),
            ("Pilih Vonis Proporsional", "Fakta tersebut sejalan dengan klaim, namun hanya dari 'beberapa warga' (tidak membuktikan semua ikut ronda) → <b>Memperkuat pernyataan Ketua RT (Opsi A)</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Perilaku melaporkan lampu rusak & gerbang tak terkunci merupakan bukti kepedulian keamanan yang memperkuat klaim."),
            "B": ("salah", "Arahnya terbalik; fakta ini justru mendukung klaim Ketua RT."),
            "C": ("salah", "Lampu jalan & gerbang jelas berkaitan langsung dengan keamanan lingkungan."),
            "D": ("salah", "Terlalu luas & mutlak ('membuktikan semua warga ikut ronda'), padahal fakta hanya menyebut 'beberapa warga'."),
            "E": ("salah", "Bertentangan dengan arah fakta yang menunjukkan dampak positif."),
        },
    },
    "K3-08": {
        "id": "K3-08",
        "source_quiz": "Kuis 3",
        "source_num": 8,
        "stars": 1,
        "section": 4,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Evaluasi Hubungan Fakta vs Klaim (LO4)",
        "stem": (
            '<b>Pernyataan Pengelola Taman:</b> <i>"Pemasangan papan petunjuk membuat pengunjung lebih mudah menemukan area bermain anak."</i><br>'
            '<div class="quote-stem"><b>Fakta:</b> Setelah papan petunjuk dipasang, banyak pengunjung tetap bertanya kepada petugas karena arah pada papan sulit dibaca dari jauh.</div>'
        ),
        "prompt": "Berdasarkan fakta tersebut, manakah pernyataan yang PALING TEPAT?",
        "options": {
            "A": "Fakta tersebut memperlemah pernyataan pengelola taman.",
            "B": "Fakta tersebut memperkuat pernyataan pengelola taman.",
            "C": "Fakta tersebut tidak berkaitan dengan papan petunjuk.",
            "D": "Fakta tersebut membuktikan semua pengunjung tersesat.",
            "E": "Fakta tersebut menunjukkan area bermain anak ditutup.",
        },
        "answer": "A",
        "key_concept": "Jika fakta menunjukkan akibat yang dijanjikan (MAB) gagal terwujud walau tindakan (PP) sudah dilakukan, maka fakta tersebut MEMPERLEMAH klaim.",
        "steps": [
            ("Petakan Klaim Pengelola", "<code>PP</code> = papan petunjuk dipasang, <code>MAB</code> = mudah menemukan area bermain → <code>PP → MAB</code>."),
            ("Cocokkan dengan Fakta", "Papan sudah dipasang (<code>PP</code>), tetapi banyak pengunjung <b>tetap bertanya karena papan sulit dibaca</b> (<code>~MAB</code>)."),
            ("Pilih Vonis Proporsional", "Fakta ini langsung menggoyang klaim kemudahan dari papan petunjuk → <b>Memperlemah pernyataan pengelola taman (Opsi A)</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Fakta bahwa banyak pengunjung masih harus bertanya karena papan sulit dibaca langsung memperlemah klaim pengelola."),
            "B": ("salah", "Arahnya terbalik; fakta ini menunjukkan papan belum bekerja efektif."),
            "C": ("salah", "Fakta secara eksplisit membahas keterbacaan papan petunjuk."),
            "D": ("salah", "Terlalu ekstrem ('membuktikan semua pengunjung tersesat'); teks hanya menyebut 'banyak pengunjung tetap bertanya'."),
            "E": ("salah", "Menambah asumsi liar yang sama sekali tidak disebut fakta."),
        },
    },

    # =========================================================================
    # KUIS 4 — DEFINISI, KONSEP, DAN ANALOGI (5 SOAL · 1 ⭐)
    # =========================================================================
    "K4-01": {
        "id": "K4-01",
        "source_quiz": "Kuis 4",
        "source_num": 1,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Kesesuaian Definisi (KB = MW ∧ RB ∧ TJ)",
        "stem": (
            "Kedisiplinan belajar adalah kebiasaan mengatur waktu, mengikuti rencana belajar, "
            "dan menyelesaikan tugas sesuai jadwal."
        ),
        "prompt": "Manakah pernyataan yang PALING SESUAI dengan definisi kedisiplinan belajar?",
        "options": {
            "A": "Raka belajar ketika ada ujian dan memilih tugas yang mudah saja.",
            "B": "Sinta membuat jadwal belajar dan mengerjakan tugas sesuai waktunya.",
            "C": "Deni sering membaca buku, tetapi jarang menyelesaikan tugas sekolah.",
            "D": "Lala belajar lama setiap malam tanpa menentukan target belajar.",
            "E": "Bima mengerjakan tugas jika diingatkan oleh teman sekelasnya.",
        },
        "answer": "B",
        "key_concept": "Pecah definisi menjadi unsur wajib: KB = MW ∧ RB ∧ TJ. Opsi paling sesuai adalah yang mencerminkan seluruh unsur inti keteraturan belajar!",
        "steps": [
            ("Pecah 3 Unsur Definisi", "<code>MW</code> = mengatur waktu, <code>RB</code> = mengikuti rencana belajar, <code>TJ</code> = menyelesaikan tugas sesuai jadwal. Peta konsep: <code>KB = MW ∧ RB ∧ TJ</code>."),
            ("Uji Opsi A–E terhadap 3 Unsur", "Raka hanya saat ujian; Deni jarang selesaikan tugas; Lala tanpa target/rencana; Bima menunggu diingatkan."),
            ("Pilih yang Lengkap", "<b>Sinta membuat jadwal belajar dan mengerjakan tugas sesuai waktunya (Opsi B)</b> memenuhi unsur keteraturan dan penyelesaian tugas tepat jadwal."),
        ],
        "option_analysis": {
            "A": ("salah", "Tidak teratur (hanya belajar saat ujian) dan memilih-milih tugas."),
            "B": ("benar", "Memenuhi unsur mengatur waktu/rencana (membuat jadwal) dan menyelesaikan tugas sesuai jadwal."),
            "C": ("salah", "Melanggar unsur ketiga (jarang menyelesaikan tugas sekolah)."),
            "D": ("salah", "Tidak memiliki rencana/target belajar yang terstruktur."),
            "E": ("salah", "Bukan kebiasaan mandiri; bergantung pada pengingat teman."),
        },
    },
    "K4-02": {
        "id": "K4-02",
        "source_quiz": "Kuis 4",
        "source_num": 2,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Kesesuaian Definisi (TG = MP ∧ MB ∧ TK)",
        "stem": (
            "Tanggung jawab kelompok adalah kesediaan anggota untuk menjalankan peran, membantu "
            "pekerjaan bersama, dan menyelesaikan tugas demi tujuan kelompok."
        ),
        "prompt": "Manakah pernyataan yang PALING SESUAI dengan definisi tanggung jawab kelompok?",
        "options": {
            "A": "Dita menunggu arahan teman sebelum mulai bekerja.",
            "B": "Rani memilih tugas paling mudah agar cepat selesai sendiri.",
            "C": "Fajar memberi saran, tetapi tidak mengerjakan perannya.",
            "D": "Niko menyelesaikan bagiannya dan membantu teman yang kesulitan.",
            "E": "Yoga menyelesaikan tugas pribadi tanpa melihat target kelompok.",
        },
        "answer": "D",
        "key_concept": "Cek ketiga unsur definisi tanggung jawab kelompok: menjalankan peran (MP), membantu bersama (MB), dan berorientasi tujuan kelompok (TK).",
        "steps": [
            ("Pecah 3 Unsur Definisi", "<code>MP</code> = menjalankan peran, <code>MB</code> = membantu pekerjaan bersama, <code>TK</code> = demi tujuan kelompok → <code>TG = MP ∧ MB ∧ TK</code>."),
            ("Cek Unsur pada Setiap Opsi", "Dita pasif; Rani mementingkan diri sendiri; Fajar abai perannya; Yoga abai target kelompok."),
            ("Pilih Opsi Lengkap", "<b>Niko menyelesaikan bagiannya dan membantu teman yang kesulitan (Opsi D)</b> mencerminkan unsur <code>TG</code> secara lengkap."),
        ],
        "option_analysis": {
            "A": ("salah", "Bersifat pasif, tidak menunjukkan inisiatif membantu bersama dan menuntaskan target."),
            "B": ("salah", "Hanya mementingkan kenyamanan sendiri, bukan tujuan bersama."),
            "C": ("salah", "Melanggar unsur utama 'menjalankan peran'."),
            "D": ("benar", "Menjalankan perannya sekaligus membantu pekerjaan bersama demi keberhasilan kelompok."),
            "E": ("salah", "Melanggar unsur 'demi tujuan kelompok'."),
        },
    },
    "K4-03": {
        "id": "K4-03",
        "source_quiz": "Kuis 4",
        "source_num": 3,
        "stars": 1,
        "section": 5,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Irisan Dua Pendapat / Konsep (A ∩ B = I)",
        "stem": (
            "Menurut Andi, kemandirian belajar berarti mampu menentukan target belajar dan mengevaluasi "
            "hasilnya tanpa selalu menunggu arahan guru. Menurut Bela, kemandirian belajar berarti mampu "
            "mencari cara belajar yang sesuai dan memperbaiki kekurangan tanpa bergantung sepenuhnya pada orang lain."
        ),
        "prompt": "Apa kesamaan mendasar dari pendapat Andi dan Bela?",
        "options": {
            "A": "Kemandirian belajar hanya dapat dilakukan tanpa bantuan guru.",
            "B": "Kemandirian belajar membuat siswa tidak perlu belajar bersama.",
            "C": "Kemandirian belajar menekankan kemampuan mengatur proses belajar sendiri.",
            "D": "Kemandirian belajar hanya berkaitan dengan menentukan target belajar.",
            "E": "Kemandirian belajar berarti menolak semua masukan dari orang lain.",
        },
        "answer": "C",
        "key_concept": "Irisan dua pendapat (A ∩ B) adalah payung inti yang menaungi keduanya — hindari opsi terlalu sempit ('hanya target') atau terlalu ekstrem ('menolak semua masukan').",
        "steps": [
            ("Ringkas Pendapat A & B", "<code>A</code> (Andi) = target belajar + evaluasi mandiri (tanpa selalu tunggu guru). <code>B</code> (Bela) = cari cara belajar + perbaiki kekurangan (tanpa bergantung penuh)."),
            ("Cari Irisan (A ∩ B)", "Keduanya sama-sama menekankan <code>I</code> = <b>mengatur proses belajar sendiri</b> (<code>A ∩ B = I</code>)."),
            ("Eliminasi Ekstrem & Sempit", "Opsi A, B, E terlalu mutlak (Andi &amp; Bela menulis 'tanpa <i>selalu</i>' / 'tanpa bergantung <i>sepenuhnya</i>', bukan menolak total!). Opsi D terlalu sempit → <b>Opsi C</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Terlalu mutlak ('hanya tanpa bantuan guru'); teks menulis 'tanpa selalu menunggu arahan'."),
            "B": ("salah", "Tidak ada larangan belajar bersama dalam pendapat Andi maupun Bela."),
            "C": ("benar", "Menangkap tepat irisan inti (A ∩ B) dari kedua pendapat secara proporsional."),
            "D": ("salah", "Terlalu sempit: hanya mengambil sebagian kecil dari pendapat Andi."),
            "E": ("salah", "Terlalu ekstrem ('menolak semua masukan'); teks hanya menyebut tidak bergantung sepenuhnya."),
        },
    },
    "K4-04": {
        "id": "K4-04",
        "source_quiz": "Kuis 4",
        "source_num": 4,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Penalaran Analogi · Kesamaan Fungsi",
        "stem": (
            'Dalam sebuah komunitas, perpustakaan kecil diibaratkan sebagai "mata air pengetahuan". '
            "Perpustakaan itu menyediakan buku dan bahan bacaan yang membantu warga memperoleh informasi baru. "
            "Seperti mata air yang menyediakan sumber air bagi lingkungan sekitarnya, perpustakaan menyediakan "
            "sumber pengetahuan bagi warga."
        ),
        "prompt": "Jika perpustakaan kecil disamakan dengan mata air, simpulan yang PALING MUNGKIN BENAR adalah ....",
        "options": {
            "A": "Mata air yang kering membuat semua warga berhenti membaca.",
            "B": "Perpustakaan kecil menjadi sumber pengetahuan bagi warga.",
            "C": "Semua warga pasti membaca buku di perpustakaan kecil.",
            "D": "Perpustakaan kecil hanya berguna jika berada dekat mata air.",
            "E": "Warga yang tidak datang ke perpustakaan tidak memiliki pengetahuan.",
        },
        "answer": "B",
        "key_concept": "Dalam analogi (X dan Y sama-sama Z), pilih simpulan yang menangkap KESAMAAN FUNGSI utamanya, jangan memaknai secara fisik/harfiah!",
        "steps": [
            ("Identifikasi Pemetaan Analogi", "<code>PK</code> = perpustakaan kecil, <code>MA</code> = mata air, <code>SP</code> = sumber pengetahuan / sumber kebutuhan."),
            ("Petakan Kesamaan Fungsi", "<code>PK dan MA sama-sama SP</code> (keduanya berfungsi sebagai sumber penting bagi warga sekitar)."),
            ("Pilih Simpulan Terkuat", "<b>Perpustakaan kecil menjadi sumber pengetahuan bagi warga (Opsi B)</b>. Opsi lain memaknai harfiah (A, D) atau terlalu mutlak (C, E)."),
        ],
        "option_analysis": {
            "A": ("salah", "Memaknai analogi secara harfiah dan tidak logis."),
            "B": ("benar", "Menangkap tepat kesamaan fungsi antara perpustakaan kecil dan mata air."),
            "C": ("salah", "Terlalu luas & mutlak ('semua warga pasti membaca')."),
            "D": ("salah", "Salah kaprah harfiah mengira perpustakaan harus dekat mata air fisik."),
            "E": ("salah", "Terlalu ekstrem: warga tetap bisa memperoleh pengetahuan dari sumber lain."),
        },
    },
    "K4-05": {
        "id": "K4-05",
        "source_quiz": "Kuis 4",
        "source_num": 5,
        "stars": 1,
        "section": 5,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Penalaran Analogi · Kesamaan Fungsi",
        "stem": (
            'Seorang pelatih menyebut latihan dasar sebagai "pondasi bangunan" bagi atlet pemula. '
            "Latihan dasar membantu atlet menguasai gerakan utama sebelum mempelajari teknik yang lebih sulit. "
            "Seperti pondasi yang membuat bangunan berdiri kokoh, latihan dasar membuat kemampuan atlet menjadi lebih siap."
        ),
        "prompt": "Berdasarkan analogi tersebut, simpulan yang PALING MUNGKIN BENAR adalah ....",
        "options": {
            "A": "Teknik sulit tidak berguna bagi atlet yang sudah mahir.",
            "B": "Atlet pemula tidak boleh mempelajari teknik apa pun.",
            "C": "Bangunan yang kokoh pasti dibuat oleh atlet yang berlatih.",
            "D": "Semua atlet yang latihan dasar pasti menjadi juara.",
            "E": "Latihan dasar berfungsi sebagai dasar bagi kemampuan atlet.",
        },
        "answer": "E",
        "key_concept": "Peta analogi LD dan PB sama-sama DF (dasar/fondasi): pilih opsi yang mengekspresikan fungsi fondasi tersebut secara langsung!",
        "steps": [
            ("Identifikasi Unsur Analogi", "<code>LD</code> = latihan dasar, <code>PB</code> = pondasi bangunan, <code>DF</code> = dasar/fondasi pengokoh."),
            ("Petakan Kesamaan Fungsi", "<code>LD dan PB sama-sama DF</code> (menjadi dasar sebelum tahap lanjutan)."),
            ("Pilih Jawaban Paling Kuat", "<b>Latihan dasar berfungsi sebagai dasar bagi kemampuan atlet (Opsi E)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Bertentangan dengan teks dan terlalu mutlak."),
            "B": ("salah", "Terlalu mutlak; atlet pemula justru mempelajari gerakan utama dulu sebelum teknik sulit."),
            "C": ("salah", "Tidak relevan / mencampuradukkan objek analogi secara harfiah."),
            "D": ("salah", "Terlalu luas dan mutlak ('semua pasti menjadi juara')."),
            "E": ("benar", "Menangkap langsung inti fungsi analogi 'pondasi bangunan' bagi kemampuan atlet."),
        },
    },

    # =========================================================================
    # KUIS 5 — STRATEGI ATAU TINDAKAN PALING EFEKTIF (5 SOAL · 1 ⭐)
    # =========================================================================
    "K5-01": {
        "id": "K5-01",
        "source_quiz": "Kuis 5",
        "source_num": 1,
        "stars": 1,
        "section": 6,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Strategi Efektif · Memutus Akar Masalah",
        "stem": (
            "Sebuah kelas sering terlambat memulai diskusi kelompok karena anggota kelompok belum "
            "memahami pembagian tugas. Akibatnya, waktu diskusi banyak habis untuk bertanya siapa "
            "yang harus mengerjakan bagian tertentu."
        ),
        "prompt": "Strategi yang PALING EFEKTIF untuk mengatasi masalah tersebut adalah ....",
        "options": {
            "A": "Menambah durasi diskusi kelompok setiap pertemuan.",
            "B": "Mengganti seluruh anggota kelompok setiap minggu.",
            "C": "Meminta semua siswa membaca materi lebih lama di rumah.",
            "D": "Membuat pembagian tugas tertulis sebelum diskusi dimulai.",
            "E": "Memberi nilai tambahan kepada kelompok yang paling cepat selesai.",
        },
        "answer": "D",
        "key_concept": "Peta masalah: PTJ → DT → WTH. Strategi efektif wajib memutus akar masalah (PTJ = pembagian tugas tidak jelas), bukan sekadar menambah durasi diskusi!",
        "steps": [
            ("Petakan Rantai Masalah", "<code>PTJ</code> = pembagian tugas tidak jelas → <code>DT</code> = diskusi terlambat dimulai → <code>WTH</code> = waktu diskusi habis."),
            ("Tentukan Target Intervensi", "Akar masalahnya adalah <code>PTJ</code> (belum memahami pembagian tugas sebelum diskusi berjalan)."),
            ("Pilih Strategi Paling Langsung", "<b>Membuat pembagian tugas tertulis sebelum diskusi dimulai (Opsi D)</b> langsung menyasar <code>PTJ</code>!"),
        ],
        "option_analysis": {
            "A": ("salah", "Hanya menambal gejala (menambah waktu), tidak menyelesaikan akar ketidakjelasan tugas."),
            "B": ("salah", "Justru menambah kebingungan baru karena kelompok selalu berganti."),
            "C": ("salah", "Tidak menyelesaikan masalah pembagian peran di dalam kelompok."),
            "D": ("benar", "Langsung memutus akar masalah (PTJ) sebelum diskusi dimulai sehingga waktu tidak terbuang."),
            "E": ("salah", "Insentif kecepatan tidak otomatis membuat pembagian tugas menjadi jelas."),
        },
    },
    "K5-02": {
        "id": "K5-02",
        "source_quiz": "Kuis 5",
        "source_num": 2,
        "stars": 1,
        "section": 6,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Strategi Efektif · Akar Masalah + Kendala",
        "stem": (
            "Sebuah klub bahasa ingin meningkatkan keaktifan anggota saat latihan berbicara. Namun, "
            "banyak anggota enggan berbicara karena takut salah di depan teman-temannya. Pengurus klub "
            "ingin membuat anggota lebih berani tanpa membuat mereka merasa dipaksa."
        ),
        "prompt": "Strategi yang PALING EFEKTIF adalah ....",
        "options": {
            "A": "Meminta anggota berbicara panjang di depan seluruh klub.",
            "B": "Memberi hukuman ringan kepada anggota yang tidak berbicara.",
            "C": "Memulai latihan berbicara dalam pasangan kecil terlebih dahulu.",
            "D": "Mengurangi jumlah latihan berbicara dalam setiap pertemuan.",
            "E": "Mengganti topik latihan dengan materi tata bahasa tertulis.",
        },
        "answer": "C",
        "key_concept": "Perhatikan KENDALA soal ('tanpa membuat mereka merasa dipaksa') serta akar masalah ('takut salah di depan banyak teman').",
        "steps": [
            ("Petakan Masalah & Kendala", "Akar masalah: <code>TS</code> = takut salah → <code>EB</code> = enggan berbicara. Kendala: <b>tanpa memaksa</b>."),
            ("Rumuskan Strategi Bertahap", "<code>LK</code> (latihan dalam pasangan kecil) → <code>TS</code> berkurang → <code>EB</code> berkurang tanpa tekanan berlebih."),
            ("Singkirkan Opsi Berlawanan", "Opsi A &amp; B menambah tekanan/memaksa; Opsi D &amp; E malah menghindari latihan berbicara → <b>Opsi C</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Justru memperparah rasa takut salah di depan seluruh klub."),
            "B": ("salah", "Melanggar kendala soal karena bersifat memaksa dengan hukuman."),
            "C": ("benar", "Mengurangi tekanan audiens besar secara bertahap dan aman, patuh kendala tanpa paksaan."),
            "D": ("salah", "Bertentangan dengan tujuan meningkatkan keaktifan berbicara."),
            "E": ("salah", "Menghindari masalah latihan berbicara, bukan menyelesaikannya."),
        },
    },
    "K5-03": {
        "id": "K5-03",
        "source_quiz": "Kuis 5",
        "source_num": 3,
        "stars": 1,
        "section": 6,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Strategi Efektif · Memutus Akar (LRJ → SB → PB)",
        "stem": (
            "Sebuah toko alat tulis sering mendapat keluhan karena pelanggan sulit menemukan barang "
            "yang dicari. Barang-barang diletakkan tanpa label rak yang jelas. Pemilik toko ingin "
            "mengurangi pertanyaan berulang dari pelanggan kepada kasir."
        ),
        "prompt": "Strategi yang PALING EFEKTIF adalah ....",
        "options": {
            "A": "Menambah jumlah kasir pada jam ramai.",
            "B": "Menyusun ulang barang dan memberi label pada setiap rak.",
            "C": "Mengurangi jenis barang yang dijual di toko.",
            "D": "Meminta pelanggan mencari barang dengan lebih teliti.",
            "E": "Menutup toko lebih awal agar kasir tidak kewalahan.",
        },
        "answer": "B",
        "key_concept": "Peta masalah: LRJ (label rak tidak jelas) → SB (sulit cari barang) → PB (pertanyaan berulang). Selesaikan LRJ agar pelanggan mandiri!",
        "steps": [
            ("Petakan Rantai Masalah", "<code>LRJ</code> = label rak tidak jelas → <code>SB</code> = sulit menemukan barang → <code>PB</code> = pertanyaan berulang ke kasir."),
            ("Fokus ke Akar Masalah", "Akar masalahnya adalah <code>LRJ</code> (tidak ada label rak jelas)."),
            ("Pilih Strategi Paling Efektif", "<b>Menyusun ulang barang dan memberi label pada setiap rak (Opsi B)</b> langsung mengatasi <code>LRJ</code>."),
        ],
        "option_analysis": {
            "A": ("salah", "Hanya membantu menjawab pertanyaan di hilir, tidak mengurangi penyebab pertanyaan berulang."),
            "B": ("benar", "Langsung memutus akar masalah (LRJ) sehingga pelanggan mudah menemukan barang sendiri."),
            "C": ("salah", "Merugikan bisnis dan tidak mengatasi ketidakjelasan penataan rak."),
            "D": ("salah", "Menyalahkan pelanggan tanpa memperbaiki sistem label toko."),
            "E": ("salah", "Ekstrem dan merugikan operasional toko tanpa menyelesaikan masalah."),
        },
    },
    "K5-04": {
        "id": "K5-04",
        "source_quiz": "Kuis 5",
        "source_num": 4,
        "stars": 1,
        "section": 6,
        "difficulty": "Menengah",
        "duration_sec": 50,
        "category": "Strategi Efektif · Manajemen Waktu (TSS → SLT)",
        "stem": (
            "Sebuah kelompok belajar sering gagal menyelesaikan latihan tepat waktu. Setelah diamati, "
            "anggota kelompok terlalu lama membahas soal yang sulit dan tidak sempat mengerjakan soal "
            "yang lebih mudah. Ketua kelompok ingin agar latihan tetap berjalan lebih merata."
        ),
        "prompt": "Strategi yang PALING EFEKTIF adalah ....",
        "options": {
            "A": "Membahas semua soal sulit sampai benar-benar selesai.",
            "B": "Menghapus semua soal sulit dari daftar latihan kelompok.",
            "C": "Menentukan batas waktu untuk setiap soal sebelum latihan dimulai.",
            "D": "Meminta anggota mengerjakan soal tanpa berdiskusi.",
            "E": "Mengurangi jumlah anggota dalam kelompok belajar.",
        },
        "answer": "C",
        "key_concept": "Masalah manajemen waktu (terlalu lama di satu soal sulit) diselesaikan dengan batas waktu tiap soal (BW), bukan menghapus semua soal sulit atau membatalkan diskusi!",
        "steps": [
            ("Petakan Masalah", "<code>TSS</code> = terlalu lama pada soal sulit → <code>SLT</code> = soal lain tidak terselesaikan."),
            ("Susun Intervensi", "<code>BW</code> (batas waktu tiap soal) → <code>TSS</code> berkurang → latihan berjalan lebih merata &amp; selesai tepat waktu."),
            ("Uji Opsi Lain", "Opsi A memperparah masalah; B terlalu ekstrem; D menghilangkan esensi diskusi kelompok; E tidak menyasar manajemen waktu → <b>Opsi C</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Justru memperparah masalah kehabisan waktu pada soal sulit."),
            "B": ("salah", "Terlalu ekstrem dan mengurangi kualitas latihan karena soal sulit juga penting dipelajari."),
            "C": ("benar", "Langsung menyelesaikan akar masalah alokasi waktu sehingga seluruh soal dibahas lebih merata."),
            "D": ("salah", "Menghilangkan esensi kerja sama dalam kelompok belajar."),
            "E": ("salah", "Tidak langsung menyasar penyebab utama berupa pengaturan durasi per soal."),
        },
    },
    "K5-05": {
        "id": "K5-05",
        "source_quiz": "Kuis 5",
        "source_num": 5,
        "stars": 1,
        "section": 6,
        "difficulty": "Dasar",
        "duration_sec": 45,
        "category": "Strategi Efektif · Patuh Kendala (TDB → TK)",
        "stem": (
            "Sebuah sekolah ingin mengurangi keterlambatan siswa masuk kelas setelah istirahat. "
            "Dari pengamatan guru, banyak siswa terlambat karena tidak mendengar bel saat berada "
            "di area kantin yang cukup ramai. Sekolah ingin mengatasi masalah tersebut tanpa "
            "memperpendek waktu istirahat."
        ),
        "prompt": "Strategi yang PALING EFEKTIF adalah ....",
        "options": {
            "A": "Memperpendek waktu istirahat agar siswa cepat kembali.",
            "B": "Meminta guru menunggu lebih lama sebelum mulai mengajar.",
            "C": "Memberi hukuman kepada semua siswa setelah istirahat.",
            "D": "Menutup kantin sekolah selama jam istirahat berlangsung.",
            "E": "Menambah pengeras suara di area kantin dan koridor.",
        },
        "answer": "E",
        "key_concept": "Selalu kunci dua hal sekaligus: (1) Akar masalah (tidak mendengar bel di kantin ramai) dan (2) Kendala tegas ('tanpa memperpendek waktu istirahat').",
        "steps": [
            ("Petakan Masalah & Syarat", "<code>TDB</code> = tidak dengar bel di kantin ramai → <code>TK</code> = terlambat masuk kelas. Syarat wajib: <b>tanpa memperpendek waktu istirahat</b>."),
            ("Pilih Intervensi Tepat Akar", "<code>PS</code> (pengeras suara tambahan di area kantin &amp; koridor) langsung mengatasi <code>TDB</code> sekaligus mematuhi syarat!"),
            ("Eliminasi Opsi Lain", "Opsi A melanggar syarat tegas soal; B tidak mengurangi keterlambatan; C terlalu umum/tidak adil; D terlalu ekstrem → <b>Opsi E</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Melanggar syarat tegas soal ('tanpa memperpendek waktu istirahat')."),
            "B": ("salah", "Hanya menunda jam mengajar, tidak menyelesaikan keterlambatan siswa."),
            "C": ("salah", "Tidak menyasar akar masalah (bel tak terdengar) dan menghukum siswa yang tidak terlambat."),
            "D": ("salah", "Solusi ekstrem yang merugikan kebutuhan makan siswa saat istirahat."),
            "E": ("benar", "Langsung menyelesaikan akar masalah (suara bel tidak terdengar di kantin) dan mematuhi syarat soal."),
        },
    },
}

# 17 Soal Sisa (di luar 13 Mini Kuis) untuk sesi Bank Soal Interaktif setelah 6 Bagian Materi tuntas
# Paket A (8 Soal): Sisa Kuis 1 (Simpulan) & Kuis 2 (Perbedaan & Fenomena)
BANK_PAKET_A_IDS = [
    "K1-02", "K1-04", "K1-05", "K1-06",
    "K2-03", "K2-04", "K2-05", "K2-06",
]

# Paket B (9 Soal): Sisa Kuis 3 (Penguat, Pelemah & Fakta), Kuis 4 (Definisi, Konsep & Analogi), Kuis 5 (Strategi)
BANK_PAKET_B_IDS = [
    "K3-04", "K3-06", "K3-08",
    "K4-02", "K4-03", "K4-05",
    "K5-03", "K5-04", "K5-05",
]
