# -*- coding: utf-8 -*-
"""Data lengkap 29 soal, opsi A-E, profil jawaban, dan pembahasan dari download.pdf
(TS-0X4L6GF1 - UTBK/SNBT Reg 3 Penalaran Umum 2026/2027).
"""
import base64
import html as html_lib
import pathlib
import re

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
LOGO_PATH = GEN_DIR / "assets" / "ruangguru_logo.png"

DECK_META = {
    "code": "TS-0X4L6GF1",
    "title": "UTBK/SNBT Reg 3 Penalaran Umum 2026/2027",
    "subtitle": "Pembahasan Bank Soal",
    "description": "29 Soal Pilihan Ganda (A–E) · Terurut Easy → Medium → Hard",
    "total_questions": 29,
}

SESSION_FLOW = [
    {
        "step": "01",
        "title": "Siswa Mencoba Mandiri Sesuai Timer",
        "desc": "Setiap soal dilengkapi waktu pengerjaan adaptif (35 detik – 3 menit). Kerjakan semampunya sebelum waktu habis.",
        "accent": "teal",
    },
    {
        "step": "02",
        "title": "Berusaha Menjawab — Salah atau Benar Aman!",
        "desc": "Setelah waktu selesai, siswa cukup berusaha menjawab (mencatat atau menyebutkan pilihannya di kelas). Salah atau benar tidak berpengaruh — fokus utama kita adalah membahas bersama.",
        "accent": "blue",
    },
    {
        "step": "03",
        "title": "Mentor Jelaskan Cara Mengerjakan",
        "desc": "Mentor membedah pola soal, pemetaan premis, atau strategi hitung langkah demi langkah hingga seluruh konsep benar-benar dipahami.",
        "accent": "amber",
    },
    {
        "step": "04",
        "title": "Reveal Kunci Jawaban & Cek Pemahaman",
        "desc": "Setelah paham alurnya, kunci jawaban dibuka (reveal) bersama untuk mengecek apakah hasil dan pemahaman kita sudah tepat.",
        "accent": "green",
    },
]

TRANSITIONS = {
    1:  ("Apakah sudah siap untuk Soal 01?", "Kita mulai dari level Easy — pemanasan logika cepat dalam 35 detik!"),
    2:  ("Mantap! Bersiap untuk Soal 02", "Masih di zona Easy. Cermati fakta bacaan, jangan terburu-buru menarik asumsi."),
    3:  ("Lanjut ke Soal 03 — Tetap Fokus!", "Uji ketelitian literasi data. Temukan langkah paling objektif."),
    4:  ("Sudah panas? Mari masuk Soal 04", "Bandingkan dua kondisi dan cari penjelasan yang paling masuk akal."),
    5:  ("Siap menaklukkan Soal 05?", "Hati-hati dengan arah pertanyaan: cari pernyataan yang paling mungkin salah."),
    6:  ("Setengah jalan di Easy! Bersiap Soal 06", "Kali ini ada rantai syarat berurutan — ikuti arah panahnya dengan rapi."),
    7:  ("Ayo lanjut ke Soal 07!", "Satu lagi silogisme berantai. Jaga arah implikasi agar tidak terbalik."),
    8:  ("Waktunya berhitung cepat di Soal 08!", "Pecahan campuran dan persen bertemu. Ubah ke satu bentuk yang paling nyaman."),
    9:  ("Bersiap untuk Soal 09 — Hitung Harga Awal", "Bayangkan belanja dengan diskon 30%. Jangan terkecoh menghitung dari harga akhir!"),
    10: ("Penutup Level Easy: Soal 10!", "Tantangan estimasi pecahan cepat sebelum kita naik tingkat ke Medium."),
    11: ("Level Naik! Selamat Datang di Medium — Soal 11", "Pemanasan Easy tuntas! Sekarang kita bedah pola deret pengunjung perpustakaan."),
    12: ("Siap berpikir deduktif di Soal 12?", "Dua aturan terpisah digabung dengan 'atau'. Cermati logika penggabungannya!"),
    13: ("Lanjut ke Soal 13 — Cek Setiap Kuantor", "Ada detail tambahan di tengah teks; pisahkan premis inti dari konteks pengecoh."),
    14: ("Bersiap untuk Soal 14!", "Dua syarat sekaligus harus terpenuhi agar hasil tercapai. Petakan dengan cermat."),
    15: ("Tetap tajam! Saatnya Soal 15", "Pola serupa di konteks Pasar Tani — pastikan konjungsi tidak terpotong."),
    16: ("Masuk ke Data Tabel di Soal 16!", "Baca aturan skor prioritas dengan teliti sebelum menentukan pilihan terbaik."),
    17: ("Siap membandingkan dua sudut pandang? Soal 17", "Temukan irisan mendasar antara Pandangan X dan Pandangan Y."),
    18: ("Fokus pada hubungan argumen di Soal 18", "Tentukan fungsi pernyataan kedua terhadap gagasan utama pernyataan pertama."),
    19: ("Hati-hati jebakan logika di Soal 19!", "Perhatikan kata kunci 'hanya'. Apakah arah implikasinya boleh dibalik?"),
    20: ("Studi Kasus Nyata di Soal 20!", "Temukan akar keluhan terbesar sekaligus patuhi batasan kapasitas di lapangan."),
    21: ("Detektif Angka di Soal 21!", "Ada satu data yang salah catat di dalam deret. Temukan anomali polanya!"),
    22: ("Penutup Level Medium: Soal 22!", "Rasio 4 bahan minuman kesehatan. Kunci utamanya ada pada perbandingan volume air."),
    23: ("Level Puncak! Masuk Zona Hard — Soal 23", "Semua soal Easy & Medium beres! Sekarang uji kecukupan data dari 4 informasi."),
    24: ("Tantangan Silogisme Kompleks: Soal 24", "Gabungkan kuantor 'beberapa', 'semua', dan 'tidak seorang pun' dengan presisi."),
    25: ("Siap melengkapi premis yang hilang? Soal 25", "Cari satu syarat krusial agar kesimpulan petugas perpustakaan menjadi pasti benar."),
    26: ("Baca Grafik dengan Teliti di Soal 26!", "Bandingkan 5 hari produksi untuk menemukan persentase cacat yang paling kecil."),
    27: ("Analisis Kausal Mendalam di Soal 27", "Jangan langsung menyimpulkan sebab-akibat jika ada variabel pembeda lain!"),
    28: ("Satu langkah lagi! Bersiap untuk Soal 28", "Gabungan grafik batang dan garis 5 tahun. Hitung selisihnya dengan cermat."),
    29: ("Tantangan Terakhir: Soal 29 (Boss Level!)", "Waspadai jebakan data agregat vs subkelompok. Gunakan 3 menitmu sebaik mungkin!"),
}


def chart_q20_svg():
    """Grafik batang 2D bersih: Jumlah Produk Lolos QC dan Tidak Lolos QC (Soal 20)."""
    data = [
        ("Senin", 460, 40),
        ("Selasa", 594, 30),
        ("Rabu", 540, 60),
        ("Kamis", 700, 63),
        ("Jumat", 693, 77),
    ]
    W, H = 560, 255
    ox, oy = 56, 200
    gw, gh = 474, 155
    max_v = 700
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" style="width:100%;max-width:520px;height:auto;display:block;margin:0 auto">',
        '<rect x="0" y="0" width="560" height="255" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.2"/>',
        f'<text x="{W/2}" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">Jumlah Produk Lolos QC dan Tidak Lolos QC</text>',
        '<text x="18" y="125" text-anchor="middle" font-size="10.5" font-weight="600" fill="#64748b" transform="rotate(-90 18 125)">Unit</text>',
    ]
    for v in range(0, 701, 100):
        y = oy - (v / max_v) * gh
        lines.append(f'<line x1="{ox}" y1="{y:.1f}" x2="{ox+gw}" y2="{y:.1f}" stroke="{"#94a3b8" if v==0 else "#e2e8f0"}" stroke-width="{"1.2" if v==0 else "0.9"}"/>')
        lines.append(f'<text x="{ox-8}" y="{y+3.5:.1f}" text-anchor="end" font-size="10" fill="#64748b">{v}</text>')

    step = gw / len(data)
    bw = 28
    for i, (day, ok, bad) in enumerate(data):
        cx = ox + step * (i + 0.5)
        h_ok = (ok / max_v) * gh
        h_bad = (bad / max_v) * gh
        x1 = cx - bw - 3
        x2 = cx + 3
        y1 = oy - h_ok
        y2 = oy - h_bad
        lines.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{bw}" height="{h_ok:.1f}" rx="3" fill="#638cd9"/>')
        lines.append(f'<text x="{x1+bw/2:.1f}" y="{y1+14:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">{ok}</text>')
        lines.append(f'<rect x="{x2:.1f}" y="{y2:.1f}" width="{bw}" height="{h_bad:.1f}" rx="3" fill="#d99694"/>')
        lines.append(f'<text x="{x2+bw/2:.1f}" y="{y2-5:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#7f1d1d">{bad}</text>')
        lines.append(f'<text x="{cx:.1f}" y="{oy+16}" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">{day}</text>')

    # Legend
    lines.append('<rect x="148" y="232" width="11" height="11" rx="2" fill="#638cd9"/>')
    lines.append('<text x="164" y="241" font-size="10.5" fill="#334155">Produk Lolos QC</text>')
    lines.append('<rect x="285" y="232" width="11" height="11" rx="2" fill="#d99694"/>')
    lines.append('<text x="301" y="241" font-size="10.5" fill="#334155">Produk TIDAK Lolos QC</text>')
    lines.append('</svg>')
    return "".join(lines)


def chart_q23_svg():
    """Grafik batang + garis bersih: Pendapatan & Biaya Operasional Perusahaan X (Soal 23)."""
    data = [
        ("2019", 180, 150),
        ("2020", 170, 140),
        ("2021", 210, 175),
        ("2022", 240, 215),
        ("2023", 250, 220),
    ]
    W, H = 560, 255
    ox, oy = 56, 205
    gw, gh = 474, 148
    max_v = 250
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" style="width:100%;max-width:520px;height:auto;display:block;margin:0 auto">',
        '<rect x="0" y="0" width="560" height="255" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.2"/>',
        f'<text x="{W/2}" y="22" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0f172a">Data Pendapatan dan Biaya Operasional Perusahaan X (5 Tahun)</text>',
        '<rect x="190" y="32" width="10" height="10" rx="2" fill="#9fb8f0"/>',
        '<text x="204" y="41" font-size="10" fill="#334155">Pendapatan</text>',
        '<circle cx="288" cy="37" r="4" fill="#b91c1c"/>',
        '<text x="296" y="41" font-size="10" fill="#334155">Biaya Operasional</text>',
        '<text x="18" y="130" text-anchor="middle" font-size="10.5" font-weight="600" fill="#64748b" transform="rotate(-90 18 130)">Juta Rupiah</text>',
    ]
    for v in range(0, 251, 10):
        y = oy - (v / max_v) * gh
        is_maj = (v % 50 == 0)
        lines.append(f'<line x1="{ox}" y1="{y:.1f}" x2="{ox+gw}" y2="{y:.1f}" stroke="{"#94a3b8" if v==0 else ("#cbd5e1" if is_maj else "#f1f5f9")}" stroke-width="{"1.2" if v==0 else "0.8"}"/>')
        if is_maj:
            lines.append(f'<text x="{ox-8}" y="{y+3.5:.1f}" text-anchor="end" font-size="10" fill="#64748b">{v}</text>')

    step = gw / len(data)
    bw = 44
    pts = []
    for i, (yr, rev, cost) in enumerate(data):
        cx = ox + step * (i + 0.5)
        h_rev = (rev / max_v) * gh
        y_rev = oy - h_rev
        y_cost = oy - (cost / max_v) * gh
        pts.append((cx, y_cost, cost))
        lines.append(f'<rect x="{cx-bw/2:.1f}" y="{y_rev:.1f}" width="{bw}" height="{h_rev:.1f}" rx="2.5" fill="#9fb8f0"/>')
        lines.append(f'<text x="{cx:.1f}" y="{oy+16}" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">{yr}</text>')

    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    lines.append(f'<polyline points="{poly}" fill="none" stroke="#b91c1c" stroke-width="2.4"/>')
    for x, y, c in pts:
        lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="#b91c1c" stroke="#ffffff" stroke-width="1.2"/>')
        lines.append(f'<text x="{x:.1f}" y="{y+15:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#b91c1c">{c}</text>')
    lines.append('</svg>')
    return "".join(lines)


def table_q24_html():
    return """
    <table class="q-tbl">
      <thead><tr><th>Cabang</th><th>Indeks Keluhan</th><th>Jumlah Responden</th></tr></thead>
      <tbody>
        <tr><td><b>A</b></td><td>72</td><td>80</td></tr>
        <tr><td><b>B</b></td><td>65</td><td>180</td></tr>
        <tr><td><b>C</b></td><td>58</td><td>160</td></tr>
      </tbody>
    </table>
    """


def frac(n, d):
    return f'<span class="frac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'


def logo_data_uri():
    """Mengembalikan data URI base64 dari logo Ruangguru."""
    b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def render_visual(key):
    """Merender visual SVG/HTML berdasarkan kunci visual soal."""
    if key == "chart_q20":
        return chart_q20_svg()
    if key == "chart_q23":
        return chart_q23_svg()
    if key == "table_q24":
        return table_q24_html()
    return ""


def plain_text(html_str):
    """Mengonversi markup soal/pembahasan menjadi teks polos yang bersih."""
    txt = re.sub(r'<span class="frac"><span class="fn">(.*?)</span><span class="fd">(.*?)</span></span>', r'\1/\2', html_str)
    txt = re.sub(r"<br\s*/?>", " ", txt)
    txt = re.sub(r"<[^>]+>", "", txt)
    return html_lib.unescape(" ".join(txt.split()))


QUESTIONS = [
    {
        "num": 1,
        "orig_num": 14,
        "category": "Penalaran Deduktif · Modus Ponens",
        "difficulty": "Easy",
        "duration_sec": 35,
        "stem": (
            "Koordinator Transportasi kampus menjelaskan bahwa peserta yang mengaktifkan kartu shuttle akan memilih "
            "jadwal keberangkatan. Jordi sudah tercatat mengaktifkan kartu shuttle."
        ),
        "prompt": "Manakah simpulan berikut yang BENAR?",
        "options": {
            "A": "Jordi tidak memilih jadwal keberangkatan.",
            "B": "Jordi mendapat kode kursi.",
            "C": "Jordi memilih jadwal keberangkatan.",
            "D": "Jordi belum mengaktifkan kartu shuttle.",
            "E": "Jordi hanya mengaktifkan kartu shuttle.",
        },
        "answer": "C",
        "key_concept": "Modus Ponens langsung: dari P → Q dan fakta P, pasti disimpulkan Q.",
        "steps": [
            ("Langkah 1 · Uraikan hubungan yang diberikan",
             "Misalkan <b>P</b> = Jordi mengaktifkan kartu shuttle; <b>Q</b> = Jordi memilih jadwal keberangkatan.<br>"
             "Diperoleh aturan <b>P → Q</b> dan fakta <b>P</b>."),
            ("Langkah 2 · Tarik simpulan dengan Modus Ponens",
             "Karena <b>P → Q</b> dan <b>P</b> benar, maka pasti diperoleh <b>Q</b>: Jordi memilih jadwal keberangkatan."),
        ],
        "option_analysis": {
            "A": ("salah", "Bertentangan langsung dengan hasil Modus Ponens bahwa Jordi memenuhi Q."),
            "B": ("salah", "Stimulus tidak memberi informasi apa pun tentang kode kursi."),
            "C": ("benar", "Mengikuti Modus Ponens secara langsung dari P → Q dan fakta P."),
            "D": ("salah", "Bertentangan langsung dengan fakta bahwa Jordi sudah mengaktifkan kartu shuttle."),
            "E": ("salah", "Kata 'hanya' meniadakan tahap lanjutan, padahal setelah P ia pasti memilih jadwal keberangkatan (Q)."),
        },
    },
    {
        "num": 2,
        "orig_num": 15,
        "category": "Penalaran Umum · Kesesuaian Fakta Teks",
        "difficulty": "Easy",
        "duration_sec": 40,
        "stem": (
            "Klinik remaja menyediakan kotak pertanyaan anonim di ruang tunggu. Pengunjung dapat menuliskan "
            "pertanyaan kesehatan tanpa mencantumkan nama. Konselor memilih pertanyaan yang sesuai dengan tema "
            "sesi edukasi. Pertanyaan terpilih dibahas setelah pemaparan materi selesai."
        ),
        "prompt": "Manakah pernyataan berikut yang PASTI BENAR berdasarkan informasi tersebut?",
        "options": {
            "A": "Konselor membahas pertanyaan sebelum pemaparan materi.",
            "B": "Pengunjung mencantumkan nama pada pertanyaan anonim.",
            "C": "Kotak pertanyaan memungkinkan pengunjung bertanya tanpa identitas.",
            "D": "Pertanyaan yang tidak sesuai tema sesi tetap dibahas setelah materi selesai.",
            "E": "Konselor memilih pertanyaan tanpa menyesuaikannya dengan tema sesi.",
        },
        "answer": "C",
        "key_concept": "Pernyataan pasti benar didukung langsung oleh fakta eksplisit dalam stimulus tanpa asumsi tambahan.",
        "steps": [
            ("Langkah 1 · Identifikasi fakta eksplisit pada stimulus",
             "Fakta bacaan: (1) kotak pertanyaan anonim tersedia di ruang tunggu; (2) pengunjung menulis pertanyaan tanpa mencantumkan nama; (3) konselor memilih pertanyaan sesuai tema sesi; (4) pertanyaan terpilih dibahas setelah pemaparan materi."),
            ("Langkah 2 · Cocokkan opsi dengan fakta bacaan",
             "Opsi benar harus sejalan penuh dengan fakta teks, sedangkan empat opsi lainnya membalik atau menentang fakta eksplisit."),
        ],
        "option_analysis": {
            "A": ("salah", "Membalik fakta: pertanyaan terpilih dibahas <i>setelah</i> pemaparan materi selesai."),
            "B": ("salah", "Bertentangan dengan fakta: pengunjung menuliskan pertanyaan <i>tanpa</i> mencantumkan nama."),
            "C": ("benar", "Sesuai langsung dengan fakta bahwa pengunjung dapat menuliskan pertanyaan tanpa mencantumkan nama (anonim)."),
            "D": ("salah", "Bertentangan dengan teks: hanya pertanyaan terpilih (yang sesuai tema) yang dibahas."),
            "E": ("salah", "Bertentangan dengan teks: konselor memilih pertanyaan yang sesuai dengan tema sesi edukasi."),
        },
    },
    {
        "num": 3,
        "orig_num": 6,
        "category": "Penalaran Umum · Literasi Data",
        "difficulty": "Easy",
        "duration_sec": 45,
        "stem": (
            "Seorang guru mengingatkan siswa bahwa membaca data tidak cukup hanya melihat angka. Siswa perlu "
            "mengetahui sumber data, batas informasi yang tersedia, membandingkan data yang relevan, lalu membuat "
            "kesimpulan sesuai bukti."
        ),
        "prompt": "Tindakan yang PALING TEPAT menggambarkan literasi data adalah ...",
        "options": {
            "A": "Raka memilih grafik yang tampilannya menarik karena lebih mudah dipakai dalam presentasi.",
            "B": "Raka memeriksa sumber data, membandingkan tabel terkait, lalu menyebut batas kesimpulannya.",
            "C": "Raka memakai angka terbesar dalam laporan karena angka itu tampak paling meyakinkan.",
            "D": "Raka mengabaikan data yang berbeda agar kesimpulan tetap sesuai pendapat awalnya.",
            "E": "Raka memakai pengalaman satu teman untuk menggantikan pembacaan data survei kelas.",
        },
        "answer": "B",
        "key_concept": "Literasi data mencakup pemeriksaan sumber, pemahaman batas informasi, perbandingan data relevan, dan simpulan berbasis bukti.",
        "steps": [
            ("Langkah 1 · Identifikasi unsur literasi data pada stimulus",
             "Berdasarkan penjelasan guru, tindakan yang mencerminkan literasi data meliputi:<br>"
             "1) memeriksa sumber data; 2) memahami batas informasi yang tersedia; 3) membandingkan data yang relevan; dan 4) membuat kesimpulan sesuai bukti."),
            ("Langkah 2 · Cocokkan dengan opsi",
             "Opsi yang tepat harus menggambarkan evaluasi data secara menyeluruh dan objektif, bukan sekadar tampilan atau preferensi pribadi."),
        ],
        "option_analysis": {
            "A": ("salah", "Grafik menarik membantu penyajian, tetapi tidak menunjukkan pemeriksaan sumber atau batas informasi."),
            "B": ("benar", "Mencerminkan unsur utama literasi data sekaligus: memeriksa sumber, membandingkan tabel, dan menyebut batas kesimpulan."),
            "C": ("salah", "Memilih angka paling menonjol tanpa perbandingan dapat menghasilkan simpulan yang tidak mewakili keseluruhan."),
            "D": ("salah", "Mengabaikan data berbeda menimbulkan bias dan bertentangan dengan prinsip penggunaan bukti objektif."),
            "E": ("salah", "Pengalaman satu orang tidak dapat menggantikan data survei kelas yang lebih luas."),
        },
    },
    {
        "num": 4,
        "orig_num": 8,
        "category": "Penalaran Induktif · Menjelaskan Fenomena",
        "difficulty": "Easy",
        "duration_sec": 45,
        "stem": (
            "Lokakarya menulis di sekolah hanya diikuti sedikit siswa ketika jadwalnya diumumkan melalui mading. Setelah "
            "jadwal lokakarya dikirim melalui grup kelas dan kalender digital, jumlah pendaftar bertambah."
        ),
        "prompt": "Manakah pernyataan berikut yang PALING MUNGKIN menjelaskan perbedaan kedua kondisi tersebut?",
        "options": {
            "A": "Informasi jadwal lebih mudah diterima siswa setelah dikirim melalui media yang sering mereka gunakan.",
            "B": "Materi lokakarya menulis menjadi lebih menarik setelah diumumkan secara digital.",
            "C": "Siswa yang mendaftar lokakarya menulis memiliki kemampuan menulis yang lebih baik.",
            "D": "Lokakarya menulis selalu lebih diminati jika diselenggarakan oleh sekolah.",
            "E": "Pengumuman di mading biasanya hanya dibaca oleh siswa yang aktif mengikuti lomba.",
        },
        "answer": "A",
        "key_concept": "Perubahan utama antar kondisi adalah saluran penyampaian jadwal dari mading ke media digital yang lebih sering diakses siswa.",
        "steps": [
            ("Langkah 1 · Identifikasi dua kondisi yang dibandingkan",
             "<b>Kondisi 1:</b> jadwal diumumkan lewat mading → pendaftar sedikit.<br>"
             "<b>Kondisi 2:</b> jadwal dikirim lewat grup kelas dan kalender digital → pendaftar bertambah. Perbedaan utamanya adalah <b>saluran penyampaian informasi</b>."),
            ("Langkah 2 · Tentukan penjelasan paling masuk akal",
             "Grup kelas dan kalender digital lebih sering diakses siswa sehingga informasi jadwal lebih mudah diterima dan peluang siswa mendaftar meningkat."),
        ],
        "option_analysis": {
            "A": ("benar", "Langsung menjelaskan dampak perubahan saluran pengumuman ke media yang lebih sering digunakan siswa."),
            "B": ("salah", "Stimulus tidak menyebut perubahan isi/materi lokakarya, hanya cara penyampaian jadwal."),
            "C": ("salah", "Membahas karakteristik kemampuan siswa, bukan alasan naiknya pendaftar setelah saluran pengumuman berubah."),
            "D": ("salah", "Stimulus hanya membahas satu kasus dan tidak memberi dasar klaim 'selalu lebih diminati'."),
            "E": ("salah", "Menambahkan informasi spesifik tanpa bukti bahwa mading hanya dibaca peserta lomba."),
        },
    },
    {
        "num": 5,
        "orig_num": 11,
        "category": "Penalaran Umum · Konsistensi Pernyataan",
        "difficulty": "Easy",
        "duration_sec": 45,
        "stem": (
            "Klub debat menambah sesi latihan argumen singkat. Setelah itu, anggota baru lebih sering berani berbicara, "
            "tetapi mereka masih jarang menjadi pembicara utama saat simulasi lomba."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah pernyataan yang PALING MUNGKIN SALAH?",
        "options": {
            "A": "Anggota baru langsung mendominasi peran pembicara utama dalam simulasi lomba.",
            "B": "Anggota baru masih memerlukan latihan sebelum sering menjadi pembicara utama.",
            "C": "Sesi argumen singkat dapat membantu anggota baru lebih berani berbicara.",
            "D": "Format latihan singkat dapat digunakan untuk melatih keberanian berbicara.",
            "E": "Anggota lama kemungkinan masih memegang peran penting dalam simulasi debat.",
        },
        "answer": "A",
        "key_concept": "Pernyataan paling mungkin salah adalah pernyataan yang bertentangan langsung dengan fakta bahwa anggota baru masih jarang menjadi pembicara utama.",
        "steps": [
            ("Langkah 1 · Identifikasi perubahan dan batasnya",
             "<b>Perubahan:</b> setelah sesi argumen singkat, anggota baru lebih sering berani berbicara.<br>"
             "<b>Batas:</b> mereka <b>masih jarang</b> menjadi pembicara utama saat simulasi lomba."),
            ("Langkah 2 · Pahami arah pertanyaan",
             "Pilih opsi yang paling bertentangan langsung dengan informasi stimulus, bukan sekadar hal yang tidak disebut secara eksplisit."),
        ],
        "option_analysis": {
            "A": ("benar", "Paling mungkin salah karena bertentangan langsung dengan fakta bahwa anggota baru masih jarang menjadi pembicara utama."),
            "B": ("salah", "Masih mungkin benar: meski lebih berani, kesiapan menjadi pembicara utama masih perlu dikembangkan."),
            "C": ("salah", "Masih mungkin benar: sesuai dengan peningkatan keberanian berbicara setelah sesi ditambahkan."),
            "D": ("salah", "Masih mungkin benar: sejalan dengan efek positif latihan singkat terhadap keberanian berbicara."),
            "E": ("salah", "Masih mungkin benar: karena anggota baru jarang jadi pembicara utama, anggota lama berpeluang mengisi peran itu."),
        },
    },
    {
        "num": 6,
        "orig_num": 9,
        "category": "Penalaran Deduktif · Silogisme Implikasi",
        "difficulty": "Easy",
        "duration_sec": 60,
        "stem": (
            "Dalam aturan Museum, setiap peserta yang mengikuti pelatihan pemandu akan lulus uji cerita koleksi. Setiap "
            "peserta yang lulus uji cerita koleksi akan mendapat kartu relawan."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah simpulan yang PALING TEPAT?",
        "options": {
            "A": "Setiap peserta yang mendapat kartu relawan akan mengikuti pelatihan pemandu.",
            "B": "Peserta yang tidak mengikuti pelatihan pemandu tidak akan mendapat kartu relawan.",
            "C": "Peserta yang lulus uji cerita koleksi tidak akan mendapat kartu relawan.",
            "D": "Peserta yang mengikuti pelatihan pemandu berhenti sebelum lulus uji cerita koleksi.",
            "E": "Setiap peserta yang mengikuti pelatihan pemandu akan mendapat kartu relawan.",
        },
        "answer": "E",
        "key_concept": "Silogisme hipotetis: dari P → Q dan Q → R diperoleh simpulan sah P → R.",
        "steps": [
            ("Langkah 1 · Uraikan hubungan pada soal",
             "Misalkan: <b>P</b> = mengikuti pelatihan pemandu; <b>Q</b> = lulus uji cerita koleksi; <b>R</b> = mendapat kartu relawan.<br>"
             "Diperoleh: <b>P → Q</b> dan <b>Q → R</b>."),
            ("Langkah 2 · Gabungkan kedua hubungan",
             "Dari <b>P → Q</b> dan <b>Q → R</b>, maka berlaku <b>P → R</b>: setiap peserta yang mengikuti pelatihan pemandu akan mendapat kartu relawan."),
        ],
        "option_analysis": {
            "A": ("salah", "Berbentuk R → P; membalik arah implikasi tidak sah."),
            "B": ("salah", "Berbentuk ¬P → ¬R (invers dari P → R), tidak dapat dipastikan benar."),
            "C": ("salah", "Berbentuk Q → ¬R, bertentangan langsung dengan premis kedua Q → R."),
            "D": ("salah", "Bertentangan dengan premis pertama P → Q."),
            "E": ("benar", "Sesuai tepat dengan penyambungan silogisme P → Q → R menjadi P → R."),
        },
    },
    {
        "num": 7,
        "orig_num": 17,
        "category": "Penalaran Deduktif · Silogisme Implikasi",
        "difficulty": "Easy",
        "duration_sec": 60,
        "stem": (
            "Dalam aturan Rumah sakit pendidikan, setiap peserta yang mengisi surat izin observasi akan lulus briefing "
            "keselamatan pasien. Setiap peserta yang lulus briefing keselamatan pasien akan mendapat kartu observasi."
        ),
        "prompt": "Berdasarkan informasi di atas, manakah simpulan berikut yang PALING BENAR?",
        "options": {
            "A": "Setiap peserta yang mendapat kartu observasi akan mengisi surat izin observasi.",
            "B": "Peserta yang tidak mengisi surat izin observasi tidak akan mendapat kartu observasi.",
            "C": "Peserta yang lulus briefing keselamatan pasien tidak akan mendapat kartu observasi.",
            "D": "Peserta yang mengisi surat izin observasi berhenti sebelum lulus briefing keselamatan pasien.",
            "E": "Setiap peserta yang mengisi surat izin observasi akan mendapat kartu observasi.",
        },
        "answer": "E",
        "key_concept": "Rantai silogisme P → Q dan Q → R menghasilkan simpulan pasti P → R.",
        "steps": [
            ("Langkah 1 · Uraikan hubungan pada soal",
             "<b>P</b> = mengisi surat izin observasi; <b>Q</b> = lulus briefing keselamatan pasien; <b>R</b> = mendapat kartu observasi.<br>"
             "Premis: <b>P → Q</b> dan <b>Q → R</b>."),
            ("Langkah 2 · Gabungkan kedua hubungan",
             "Dari <b>P → Q</b> dan <b>Q → R</b>, diperoleh <b>P → R</b>: setiap peserta yang mengisi surat izin observasi akan mendapat kartu observasi."),
        ],
        "option_analysis": {
            "A": ("salah", "Berbentuk R → P; membalik arah implikasi tidak sah."),
            "B": ("salah", "Berbentuk ¬P → ¬R (invers dari P → R), tidak ekuivalen dengan premis."),
            "C": ("salah", "Berbentuk Q → ¬R, bertentangan langsung dengan premis kedua Q → R."),
            "D": ("salah", "Bertentangan dengan premis pertama P → Q."),
            "E": ("benar", "Hasil penyambungan sah dari P → Q dan Q → R menjadi P → R."),
        },
    },
    {
        "num": 8,
        "orig_num": 21,
        "category": "Penalaran Kuantitatif · Operasi Bilangan",
        "difficulty": "Easy",
        "duration_sec": 60,
        "stem": (
            f"Agar perhitungan berikut benar, nilai yang harus menggantikan (□) adalah ...."
            f"<div class='eq-box'>1 {frac(3,5)} + □ = 205%</div>"
        ),
        "prompt": "",
        "options": {
            "A": "0,8 − 0,25",
            "B": f"2 {frac(1,10)} − 10%",
            "C": "150% + 0,5",
            "D": f"{frac(3,4)} + 1,2",
            "E": "0,6 − 15%",
        },
        "answer": "E",
        "key_concept": "Konversikan semua bentuk ke desimal: 1 3/5 = 1,6 dan 205% = 2,05, sehingga □ = 2,05 − 1,60 = 0,45.",
        "steps": [
            ("Langkah 1 · Ubah ke bentuk desimal",
             f"1 {frac(3,5)} = 1 + 0,6 = <b>1,60</b> &nbsp;|&nbsp; 205% = {frac(205,100)} = <b>2,05</b>.<br>"
             "<span class='mut-note'>(Catatan: di naskah PDF tertulis 1,06, seharusnya 1,60; hasil akhirnya tetap sama.)</span>"),
            ("Langkah 2 · Hitung nilai □",
             "1,60 + □ = 2,05 &nbsp;⇒&nbsp; □ = 2,05 − 1,60 = <b>0,45</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "0,8 − 0,25 = 0,55 (tidak sama dengan 0,45)."),
            "B": ("salah", f"2 {frac(1,10)} − 10% = 2,1 − 0,1 = 2,0 (tidak sesuai)."),
            "C": ("salah", "150% + 0,5 = 1,5 + 0,5 = 2,0 (tidak sesuai)."),
            "D": ("salah", f"{frac(3,4)} + 1,2 = 0,75 + 1,2 = 1,95 (tidak sesuai)."),
            "E": ("benar", "0,6 − 15% = 0,60 − 0,15 = 0,45 (sesuai dengan nilai □)."),
        },
    },
    {
        "num": 9,
        "orig_num": 27,
        "category": "Penalaran Kuantitatif · Aritmetika Sosial",
        "difficulty": "Easy",
        "duration_sec": 60,
        "stem": (
            "Sebuah toko furnitur memberikan diskon 30% untuk pembelian sebuah meja. Setelah mendapatkan diskon, "
            "harga meja tersebut menjadi Rp2.100.000,00."
        ),
        "prompt": "Berapakah harga meja tersebut sebelum diskon?",
        "options": {
            "A": "Rp2.500.000,00",
            "B": "Rp2.600.000,00",
            "C": "Rp2.800.000,00",
            "D": "Rp3.000.000,00",
            "E": "Rp3.200.000,00",
        },
        "answer": "D",
        "key_concept": "Diskon 30% berarti harga bayar = 70% dari harga awal, sehingga Harga Awal = Rp2.100.000 × (100/70) = Rp3.000.000,00.",
        "steps": [
            ("Langkah 1 · Tentukan hubungan harga sebelum dan sesudah diskon",
             "H<sub>setelah</sub> = H<sub>sebelum</sub> × (1 − 30%) = H<sub>sebelum</sub> × 70%."),
            ("Langkah 2 · Hitung harga sebelum diskon",
             f"2.100.000 = H<sub>sebelum</sub> × {frac(70,100)}<br>"
             f"H<sub>sebelum</sub> = 2.100.000 × {frac(100,70)} = <b>Rp3.000.000,00</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "70% × 2.500.000 = Rp1.750.000 (bukan Rp2.100.000)."),
            "B": ("salah", "70% × 2.600.000 = Rp1.820.000 (bukan Rp2.100.000)."),
            "C": ("salah", "70% × 2.800.000 = Rp1.960.000 (bukan Rp2.100.000)."),
            "D": ("benar", "70% × Rp3.000.000 = Rp2.100.000,00 (tepat sesuai soal)."),
            "E": ("salah", "70% × 3.200.000 = Rp2.240.000 (bukan Rp2.100.000)."),
        },
    },
    {
        "num": 10,
        "orig_num": 28,
        "category": "Penalaran Kuantitatif · Estimasi Pecahan",
        "difficulty": "Easy",
        "duration_sec": 60,
        "stem": "Manakah di antara bilangan berikut ini yang nilainya PALING MENDEKATI hasil dari 0,67 · 30% + 1,05?",
        "prompt": "",
        "options": {
            "A": frac(5, 4),
            "B": frac(5, 3),
            "C": frac(7, 5),
            "D": frac(6, 5),
            "E": frac(3, 2),
        },
        "answer": "A",
        "key_concept": "Gunakan pendekatan 0,67 ≈ 2/3, sehingga (2/3) × 30% + 1,05 = 0,20 + 1,05 = 1,25 = 5/4.",
        "steps": [
            ("Langkah 1 · Gunakan pendekatan pecahan istimewa",
             f"Perhatikan bahwa 0,67 ≈ 0,6666... = {frac(2,3)}."),
            ("Langkah 2 · Hitung hasil pendekatan",
             f"0,67 · 30% + 1,05 ≈ {frac(2,3)} · {frac(30,100)} + 1,05 = {frac(10,50)} + 1,05 = 0,2 + 1,05 = <b>1,25</b> = <b>{frac(5,4)}</b>."),
        ],
        "option_analysis": {
            "A": ("benar", f"{frac(5,4)} = 1,25, paling mendekati hasil perhitungan (0,67 × 0,30 + 1,05 = 1,251)."),
            "B": ("salah", f"{frac(5,3)} ≈ 1,67 (terlalu jauh di atas 1,25)."),
            "C": ("salah", f"{frac(7,5)} = 1,40 (lebih besar dari 1,25)."),
            "D": ("salah", f"{frac(6,5)} = 1,20 (selisih lebih besar dibanding 1,25)."),
            "E": ("salah", f"{frac(3,2)} = 1,50 (terlalu jauh dari 1,25)."),
        },
    },
    {
        "num": 11,
        "orig_num": 26,
        "category": "Penalaran Kuantitatif · Pola Bilangan",
        "difficulty": "Medium",
        "duration_sec": 75,
        "stem": (
            "Sebuah perpustakaan mencatat jumlah pengunjung harian. Jumlah pengunjung pada hari kedua hingga hari "
            "ketujuh berturut-turut adalah <b>62, 60, 65, 63, 68, dan 66</b> orang."
        ),
        "prompt": "Jika jumlah pengunjung perpustakaan tersebut mengikuti tren tertentu, berapakah jumlah pengunjung pada hari pertama?",
        "options": {
            "A": "70",
            "B": "67",
            "C": "64",
            "D": "60",
            "E": "57",
        },
        "answer": "B",
        "key_concept": "Selisih hari ke-2 hingga ke-7 bergantian −2, +5, −2, +5, −2; mengacu pada pembahasan PDF, hari pertama diperoleh dari 62 + 5 = 67.",
        "steps": [
            ("Langkah 1 · Amati selisih deret hari ke-2 hingga ke-7",
             "Deret: <b>..., 62, 60, 65, 63, 68, 66</b>.<br>"
             "Selisihnya bergantian: <b>−2, +5, −2, +5, −2</b> (62−2=60, 60+5=65, 65−2=63, 63+5=68, 68−2=66)."),
            ("Langkah 2 · Hitung hari pertama",
             "Mengikuti pembahasan pada naskah PDF: pola selisih hari ke-2 hingga ke-7 adalah −2, +5, −2, +5, −2, dan dari hari kedua (62) ditarik mundur +5 (karena setelah +5 selalu diikuti −2), sehingga diperoleh <b>hari pertama = 62 + 5 = 67</b> (Opsi B)."),
        ],
        "option_analysis": {
            "A": ("salah", "Jika hari ke-1 = 70, selisih ke 62 adalah −8 (tidak mengikuti pola ±2 / ±5)."),
            "B": ("benar", "Sesuai pembahasan PDF: dari 62 ditarik mundur +5 menghasilkan 67 (catatan: selisih maju 67→62 adalah −5, diikuti −2, +5, −2, +5, −2)."),
            "C": ("salah", "Jika hari ke-1 = 64, selisihnya −2 ke 62 lalu −2 lagi ke 60 (tidak bergantian)."),
            "D": ("salah", "Jika hari ke-1 = 60, selisih ke 62 adalah +2, lalu −2, +5, ... (tidak seragam dengan +5)."),
            "E": ("salah", "Jika hari ke-1 = 57, selisih ke 62 adalah +5 (57+5=62, 62−2=60, 60+5=65), namun kunci PDF menetapkan 67 (B)."),
        },
    },
    {
        "num": 12,
        "orig_num": 2,
        "category": "Penalaran Deduktif · Logika Implikasi",
        "difficulty": "Medium",
        "duration_sec": 75,
        "stem": (
            "Dalam alur Bank Sampah, setiap peserta yang memilah sampah sejak rumah akan menyetor sampah sesuai "
            "jadwal. Setiap peserta yang mendapat poin hijau akan diperbolehkan menukar poin tersebut dengan bibit."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah simpulan yang PASTI BENAR?",
        "options": {
            "A": "Peserta yang menyetor sampah sesuai jadwal pasti telah memilah sampah sejak rumah.",
            "B": "Peserta yang tidak memilah sampah sejak rumah tidak akan menyetor sampah sesuai jadwal.",
            "C": "Peserta yang tidak mendapat poin hijau tidak akan boleh menukar poin dengan bibit.",
            "D": "Peserta yang memilah sampah sejak rumah atau mendapat poin hijau akan menyetor sampah sesuai jadwal atau boleh menukar poin dengan bibit.",
            "E": "Peserta yang memilah sampah sejak rumah atau mendapat poin hijau akan menyetor sampah sesuai jadwal dan boleh menukar poin dengan bibit.",
        },
        "answer": "D",
        "key_concept": "Jika P → Q dan R → S, maka secara logis berlaku dilema konstruktif (P ∨ R) → (Q ∨ S).",
        "steps": [
            ("Langkah 1 · Uraikan hubungan pada soal",
             "Misalkan: <b>P</b> = memilah sampah sejak rumah; <b>Q</b> = menyetor sampah sesuai jadwal; <b>R</b> = mendapat poin hijau; <b>S</b> = boleh menukar poin dengan bibit.<br>"
             "Diperoleh dua implikasi: <b>P → Q</b> dan <b>R → S</b>."),
            ("Langkah 2 · Gabungkan kedua hubungan",
             "Jika P terjadi maka Q terjadi, dan jika R terjadi maka S terjadi. Maka: <b>(P ∨ R) → (Q ∨ S)</b>.<br>"
             "Artinya, jika peserta memilah sampah sejak rumah <b>atau</b> mendapat poin hijau, maka peserta akan menyetor sesuai jadwal <b>atau</b> boleh menukar poin dengan bibit."),
        ],
        "option_analysis": {
            "A": ("salah", "Berbentuk Q → P (membalik arah implikasi P → Q), sehingga tidak dapat dipastikan benar."),
            "B": ("salah", "Berbentuk ¬P → ¬Q (invers dari P → Q), tidak ekuivalen dengan premis awal."),
            "C": ("salah", "Berbentuk ¬R → ¬S (invers dari R → S), tidak dapat disimpulkan dari premis."),
            "D": ("benar", "Sesuai dengan penggabungan (P ∨ R) → (Q ∨ S): apabila P atau R terjadi, maka Q atau S pasti terjadi."),
            "E": ("salah", "Berbentuk (P ∨ R) → (Q ∧ S); terlalu kuat karena jika hanya P yang terjadi, hanya Q yang pasti terjadi."),
        },
    },
    {
        "num": 13,
        "orig_num": 4,
        "category": "Penalaran Deduktif · Silogisme",
        "difficulty": "Medium",
        "duration_sec": 75,
        "stem": (
            "Semua peserta Program Selam Ilmiah mengikuti pelatihan identifikasi biota sebelum melakukan survei laut. "
            "Setiap peserta yang telah mengikuti pelatihan identifikasi biota memperoleh izin menggunakan kamera "
            "bawah air milik pusat penelitian. Sebagian kamera hanya dapat digunakan pada kedalaman tertentu."
        ),
        "prompt": "Simpulan yang PALING TEPAT berdasarkan informasi tersebut adalah ...",
        "options": {
            "A": "Semua pengguna kamera bawah air merupakan peserta Program Selam Ilmiah.",
            "B": "Beberapa peserta Program Selam Ilmiah tidak mengikuti pelatihan identifikasi biota.",
            "C": "Semua peserta Program Selam Ilmiah memperoleh izin menggunakan kamera bawah air.",
            "D": "Semua orang yang mengikuti pelatihan identifikasi biota merupakan peserta program tersebut.",
            "E": "Beberapa peserta program menggunakan kamera pada setiap tingkat kedalaman.",
        },
        "answer": "C",
        "key_concept": "Silogisme berantai: SI → IB dan IB → KK menghasilkan simpulan sah SI → KK.",
        "steps": [
            ("Langkah 1 · Identifikasi premis utama & permisalan",
             "<b>SI</b> = peserta Program Selam Ilmiah; <b>IB</b> = mengikuti pelatihan identifikasi biota; <b>KK</b> = memperoleh izin kamera bawah air.<br>"
             "Informasi kedalaman kamera hanyalah konteks tambahan yang tidak terhubung langsung dengan premis logis utama."),
            ("Langkah 2 · Susun peta hubungan",
             "<b>SI → IB</b> dan <b>IB → KK</b>, maka secara transitif diperoleh <b>SI → KK</b> (arah hubungan tidak boleh dibalik)."),
        ],
        "option_analysis": {
            "A": ("salah", "Membalik arah hubungan pada premis (KK → SI tidak sah)."),
            "B": ("salah", "Bertentangan langsung dengan premis bahwa semua peserta SI mengikuti pelatihan IB."),
            "C": ("benar", "Mengikuti rantai logis SI → IB → KK sehingga semua peserta Program Selam Ilmiah memperoleh izin kamera."),
            "D": ("salah", "Membalik arah premis pertama (IB → SI tidak dapat dipastikan)."),
            "E": ("salah", "Tidak ada informasi cukup mengenai penggunaan kamera pada setiap tingkat kedalaman."),
        },
    },
    {
        "num": 14,
        "orig_num": 13,
        "category": "Penalaran Deduktif · Silogisme Konjungsi",
        "difficulty": "Medium",
        "duration_sec": 75,
        "stem": (
            "Dalam prosedur Pelatihan guru, setiap peserta yang menyelesaikan modul asesmen akan mengunggah "
            "rancangan rubric/rubrik dan mendapat umpan balik fasilitator. Setiap peserta yang mengunggah rancangan rubrik "
            "dan mendapat umpan balik fasilitator akan memperoleh sertifikat modul."
        ).replace("rubric/rubrik", "rubrik"),
        "prompt": "Berdasarkan informasi di atas, manakah simpulan berikut yang PALING BENAR?",
        "options": {
            "A": "Setiap peserta yang menyelesaikan modul asesmen akan memperoleh sertifikat modul.",
            "B": "Setiap peserta yang memperoleh sertifikat modul akan menyelesaikan modul asesmen.",
            "C": "Peserta yang menyelesaikan modul asesmen tidak akan mengunggah rancangan rubrik.",
            "D": "Peserta yang hanya mengunggah rancangan rubrik akan memperoleh sertifikat modul.",
            "E": "Peserta yang mendapat umpan balik fasilitator tidak akan memperoleh sertifikat modul.",
        },
        "answer": "A",
        "key_concept": "Dari P → (Q ∧ R) dan (Q ∧ R) → S diperoleh rantai sah P → S.",
        "steps": [
            ("Langkah 1 · Uraikan hubungan pada soal",
             "<b>P</b> = menyelesaikan modul asesmen; <b>Q</b> = mengunggah rancangan rubrik; <b>R</b> = mendapat umpan balik fasilitator; <b>S</b> = memperoleh sertifikat modul.<br>"
             "Premis: <b>P → (Q ∧ R)</b> dan <b>(Q ∧ R) → S</b>."),
            ("Langkah 2 · Gabungkan kedua hubungan",
             "Dengan silogisme berantai: <b>P → (Q ∧ R) → S</b>, sehingga pasti berlaku <b>P → S</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Sesuai langsung dengan rantai implikasi P → (Q ∧ R) → S, yaitu P → S."),
            "B": ("salah", "Berbentuk S → P (membalik arah implikasi yang tidak diperbolehkan)."),
            "C": ("salah", "Bertentangan dengan premis pertama P → (Q ∧ R) yang menjamin P → Q."),
            "D": ("salah", "Mengunggah rubrik (Q) saja belum cukup tanpa umpan balik fasilitator (R) untuk memperoleh sertifikat (S)."),
            "E": ("salah", "Mendapat R saja memang belum menjamin S, namun tidak dapat disimpulkan ¬S."),
        },
    },
    {
        "num": 15,
        "orig_num": 18,
        "category": "Penalaran Deduktif · Silogisme Konjungsi",
        "difficulty": "Medium",
        "duration_sec": 75,
        "stem": (
            "Dalam prosedur Pasar tani, setiap peserta yang mendaftarkan hasil panen akan melampirkan catatan asal "
            "produk dan mendapat nomor lapak. Setiap peserta yang melampirkan catatan asal produk dan mendapat "
            "nomor lapak akan boleh menjual di zona segar."
        ),
        "prompt": "Manakah simpulan berikut yang BENAR?",
        "options": {
            "A": "Setiap peserta yang mendaftarkan hasil panen akan boleh menjual di zona segar.",
            "B": "Setiap peserta yang boleh menjual di zona segar akan mendaftarkan hasil panen.",
            "C": "Peserta yang mendaftarkan hasil panen tidak akan melampirkan catatan asal produk.",
            "D": "Peserta yang hanya melampirkan catatan asal produk akan boleh menjual di zona segar.",
            "E": "Peserta yang mendapat nomor lapak tidak akan boleh menjual di zona segar.",
        },
        "answer": "A",
        "key_concept": "Rantai P → (Q ∧ R) dan (Q ∧ R) → S menyimpulkan P → S.",
        "steps": [
            ("Langkah 1 · Uraikan hubungan pada soal",
             "<b>P</b> = mendaftarkan hasil panen; <b>Q</b> = melampirkan catatan asal produk; <b>R</b> = mendapat nomor lapak; <b>S</b> = boleh menjual di zona segar.<br>"
             "Premis: <b>P → (Q ∧ R)</b> dan <b>(Q ∧ R) → S</b>."),
            ("Langkah 2 · Gabungkan kedua hubungan",
             "Dari <b>P → (Q ∧ R)</b> dan <b>(Q ∧ R) → S</b>, diperoleh <b>P → S</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Sesuai langsung dengan penyambungan P → (Q ∧ R) → S menjadi P → S."),
            "B": ("salah", "Berbentuk S → P; arah implikasi tidak boleh dibalik."),
            "C": ("salah", "Bertentangan dengan premis pertama P → (Q ∧ R) yang menjamin P → Q."),
            "D": ("salah", "Melampirkan catatan asal produk (Q) saja belum memenuhi syarat konjungsi (Q ∧ R)."),
            "E": ("salah", "Mendapat R saja memang belum memastikan S, namun tidak pula memastikan ¬S."),
        },
    },
    {
        "num": 16,
        "orig_num": 24,
        "category": "Penalaran Kuantitatif · Tabel & Perkalian",
        "difficulty": "Medium",
        "duration_sec": 75,
        "stem": (
            "Tim layanan melakukan survei pada tiga cabang. Indeks keluhan berada pada rentang 0 sampai 100 di "
            "mana makin tinggi nilai indeks berarti makin banyak keluhan."
        ),
        "visual": "table_q24",
        "prompt": "Jika skor prioritas evaluasi dihitung dari indeks keluhan dikalikan jumlah responden, cabang mana yang paling layak diprioritaskan?",
        "options": {
            "A": "Cabang A, karena indeks keluhannya paling tinggi.",
            "B": "Cabang B, karena skor prioritasnya paling besar.",
            "C": "Cabang C, karena jumlah respondennya paling besar.",
            "D": "Cabang A dan C, karena salah satunya tertinggi pada tiap indikator.",
            "E": "Semua cabang sama prioritasnya karena indeks dan responden tidak dapat dibandingkan.",
        },
        "answer": "B",
        "key_concept": "Skor prioritas = Indeks Keluhan × Jumlah Responden; Cabang B memiliki skor terbesar yaitu 65 × 180 = 11.700.",
        "steps": [
            ("Langkah 1 · Hitung skor prioritas tiap cabang",
             "<b>Cabang A:</b> 72 × 80 = <b>5.760</b><br>"
             "<b>Cabang B:</b> 65 × 180 = <b>11.700</b><br>"
             "<b>Cabang C:</b> 58 × 160 = <b>9.280</b>"),
            ("Langkah 2 · Tentukan prioritas tertinggi",
             "Skor terbesar adalah <b>Cabang B (11.700)</b>, sehingga Cabang B paling layak diprioritaskan."),
        ],
        "option_analysis": {
            "A": ("salah", "Meskipun indeks keluhan tertinggi (72), skor prioritasnya hanya 5.760 (terendah)."),
            "B": ("benar", "Cabang B memiliki skor prioritas terbesar (11.700) sesuai aturan indeks × jumlah responden."),
            "C": ("salah", "Jumlah responden Cabang C (160) masih lebih kecil daripada Cabang B (180), dan skornya 9.280."),
            "D": ("salah", "Aturan evaluasi memakai hasil perkalian skor prioritas, bukan indikator tertinggi secara terpisah."),
            "E": ("salah", "Indikator sudah didefinisikan dapat dikalikan menjadi skor prioritas yang dapat dibandingkan."),
        },
    },
    {
        "num": 17,
        "orig_num": 1,
        "category": "Penalaran Umum · Pemahaman Bacaan",
        "difficulty": "Medium",
        "duration_sec": 90,
        "stem": (
            "Kepemimpinan dapat dipahami melalui dua pandangan. Pandangan X menyatakan bahwa pemimpin yang baik "
            "membantu anggota tim memahami arah kerja ketika tujuan umum sudah ditetapkan, tetapi langkah "
            "pelaksanaannya belum jelas. Pandangan Y menyatakan bahwa pemimpin yang baik membantu anggota tim "
            "menata ulang prioritas ketika kondisi kerja berubah dan sumber daya tidak lagi cukup untuk menjalankan "
            "seluruh rencana awal."
        ),
        "prompt": "Apa kesamaan mendasar antara Pandangan X dan Pandangan Y?",
        "options": {
            "A": "Keduanya menekankan perlunya mengubah tujuan ketika situasi kerja tidak sesuai rencana.",
            "B": "Keduanya menekankan perlunya pemimpin menetapkan langkah kerja agar rencana tetap berjalan.",
            "C": "Keduanya menekankan perlunya mengarahkan langkah kerja sesuai situasi yang dihadapi.",
            "D": "Keduanya menekankan pentingnya mempertahankan rencana awal agar tim tetap terarah.",
            "E": "Keduanya menekankan keterbatasan sumber daya sebagai dasar utama pengambilan keputusan.",
        },
        "answer": "C",
        "key_concept": "Irisan Pandangan X dan Y adalah penyesuaian arah tindakan pemimpin berdasarkan situasi kerja yang sedang dihadapi.",
        "steps": [
            ("Langkah 1 · Identifikasi inti setiap pandangan",
             "<b>Pandangan X:</b> tujuan umum sudah jelas, tetapi langkah pelaksanaan belum jelas; pemimpin membantu menentukan arah kerja.<br>"
             "<b>Pandangan Y:</b> situasi berubah dan sumber daya terbatas; pemimpin membantu menata ulang prioritas agar tindakan sesuai keadaan baru."),
            ("Langkah 2 · Temukan kesamaan keduanya",
             "Meskipun menghadapi masalah berbeda, kedua pandangan sama-sama menunjukkan bahwa pemimpin tidak sekadar mempertahankan rencana awal, melainkan <b>menentukan atau mengarahkan langkah kerja berdasarkan situasi yang sedang dihadapi</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Pada Pandangan X tujuan umum justru sudah ditetapkan; Pandangan Y membahas perubahan prioritas, bukan tujuan."),
            "B": ("salah", "Pandangan Y tidak menekankan agar seluruh rencana awal tetap berjalan, melainkan menata ulang sebagian prioritas."),
            "C": ("benar", "Pandangan X mengarahkan langkah pelaksanaan saat belum jelas, sedangkan Pandangan Y menata ulang prioritas saat keadaan berubah."),
            "D": ("salah", "Pandangan Y justru menunjukkan rencana atau prioritas perlu disesuaikan ketika kondisi berubah."),
            "E": ("salah", "Keterbatasan sumber daya hanya disebutkan pada Pandangan Y, tidak pada Pandangan X."),
        },
    },
    {
        "num": 18,
        "orig_num": 5,
        "category": "Penalaran Induktif · Fungsi Pernyataan",
        "difficulty": "Medium",
        "duration_sec": 90,
        "stem": (
            "<b>Pernyataan pertama:</b> Penambahan vegetasi pada halaman sekolah dapat menurunkan suhu permukaan halaman.<br><br>"
            "<b>Pernyataan kedua:</b> Pengukuran pada beberapa titik halaman dengan bahan permukaan yang sama "
            "menunjukkan bahwa titik yang lebih lama mendapat naungan vegetasi pada siang hari cenderung memiliki suhu "
            "permukaan lebih rendah, meskipun besar perbedaannya tidak sama pada setiap titik."
        ),
        "prompt": "Apa fungsi pernyataan kedua terhadap pernyataan pertama?",
        "options": {
            "A": "Mempersempit pernyataan pertama dengan menunjukkan bahwa lama naungan menjadi syarat penting bagi penurunan suhu.",
            "B": "Memberikan bukti empiris yang sejalan dengan pernyataan pertama, meskipun besar penurunan suhu berbeda antartitik.",
            "C": "Menjelaskan pola pada pernyataan pertama dengan menempatkan lama naungan sebagai faktor utama penurunan suhu.",
            "D": "Menunjukkan bahwa kesamaan bahan permukaan cukup untuk mengaitkan perbedaan suhu dengan pengaruh vegetasi.",
            "E": "Menunjukkan bahwa variasi hasil antartitik membatasi keberlakuan pernyataan pertama pada kondisi tertentu.",
        },
        "answer": "B",
        "key_concept": "Pernyataan kedua menyajikan hasil pengukuran konkret yang mendukung gagasan umum pernyataan pertama sekaligus menunjukkan variasi efek.",
        "steps": [
            ("Langkah 1 · Identifikasi isi kedua pernyataan",
             "<b>Pernyataan 1:</b> gagasan umum bahwa penambahan vegetasi dapat menurunkan suhu permukaan.<br>"
             "<b>Pernyataan 2:</b> hasil pengukuran konkret bahwa titik yang lebih lama ternaungi vegetasi cenderung bersuhu lebih rendah, dengan besar perbedaan bervariasi."),
            ("Langkah 2 · Tentukan fungsi pernyataan kedua",
             "Pernyataan kedua tidak membuktikan vegetasi sebagai faktor tunggal ataupun membatasi berlakunya klaim awal, melainkan memberikan <b>bukti empiris pendukung</b> yang sejalan dengan pernyataan pertama."),
        ],
        "option_analysis": {
            "A": ("salah", "Tidak menyatakan bahwa lama naungan tertentu merupakan syarat wajib agar vegetasi menurunkan suhu."),
            "B": ("benar", "Pengukuran menunjukkan pola penurunan suhu oleh naungan vegetasi, sekaligus mencatat variasi besar penurunan antartitik."),
            "C": ("salah", "Data tidak cukup untuk menyimpulkan lama naungan sebagai faktor utama; faktor lain masih mungkin berperan."),
            "D": ("salah", "Mengendalikan satu variabel (bahan permukaan) belum cukup memastikan seluruh perbedaan suhu berasal dari vegetasi."),
            "E": ("salah", "Pernyataan pertama hanya menyebut vegetasi <i>dapat</i> menurunkan suhu, bukan bahwa efeknya harus seragam."),
        },
    },
    {
        "num": 19,
        "orig_num": 16,
        "category": "Penalaran Deduktif · Syarat Perlu vs Cukup",
        "difficulty": "Medium",
        "duration_sec": 90,
        "stem": (
            "Aturan Komunitas Baca menyebutkan bahwa setiap peserta yang mengikuti latihan membaca nyaring akan "
            "menyiapkan daftar buku. Selain itu, hanya peserta yang telah menyiapkan daftar buku yang dapat mengikuti sesi "
            "kurasi bacaan. Data menunjukkan bahwa Nesa mengikuti sesi kurasi bacaan."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah simpulan yang PALING TEPAT?",
        "options": {
            "A": "Nesa mengikuti latihan membaca nyaring.",
            "B": "Nesa tidak mengikuti latihan membaca nyaring.",
            "C": "Nesa telah menyiapkan daftar buku, tetapi belum tentu mengikuti latihan membaca nyaring.",
            "D": "Nesa hanya dapat menyiapkan daftar buku jika telah mengikuti latihan membaca nyaring.",
            "E": "Nesa mengikuti latihan membaca nyaring jika dan hanya jika mengikuti sesi kurasi bacaan.",
        },
        "answer": "C",
        "key_concept": "Dari R → Q dan fakta R disimpulkan Q; namun dari P → Q dan Q tidak boleh disimpulkan P (fallacy affirming the consequent).",
        "steps": [
            ("Langkah 1 · Identifikasi hubungan logis",
             "<b>P</b> = mengikuti latihan membaca nyaring; <b>Q</b> = menyiapkan daftar buku; <b>R</b> = mengikuti sesi kurasi bacaan.<br>"
             "Aturan 1: <b>P → Q</b>. Aturan 2 ('hanya Q yang dapat R'): <b>R → Q</b>."),
            ("Langkah 2 · Terapkan fakta R dan cek status P",
             "Karena Nesa mengikuti sesi kurasi bacaan (<b>R</b>) dan <b>R → Q</b>, maka pasti diperoleh <b>Q</b> (Nesa telah menyiapkan daftar buku). Namun dari <b>P → Q</b> dan <b>Q</b>, <b>P belum tentu terjadi</b> karena daftar buku dapat disiapkan lewat cara lain."),
        ],
        "option_analysis": {
            "A": ("salah", "Melakukan pembalikan implikasi dari P → Q dan Q menjadi P."),
            "B": ("salah", "Tidak ada informasi yang memastikan Nesa tidak mengikuti latihan membaca nyaring."),
            "C": ("benar", "Sesuai penuh: Nesa pasti menyiapkan daftar buku (Q), tetapi keikutsertaannya di latihan membaca nyaring (P) belum dapat dipastikan."),
            "D": ("salah", "Mengartikan hubungan menjadi Q → P, padahal yang diketahui adalah P → Q."),
            "E": ("salah", "Hubungan biimplikasi 'jika dan hanya jika' antara P dan R tidak diberikan dalam soal."),
        },
    },
    {
        "num": 20,
        "orig_num": 19,
        "category": "Penalaran Umum · Pemecahan Masalah",
        "difficulty": "Medium",
        "duration_sec": 90,
        "stem": (
            "Selama satu bulan, layanan pengiriman menerima berbagai keluhan dari pelanggan. Sebanyak 12% keluhan "
            "berkaitan dengan paket rusak, 18% berkaitan dengan paket terlambat, dan 70% berisi pernyataan bahwa "
            "pelanggan tidak mengetahui paketnya sudah sampai tahap mana. Kurir menyatakan bahwa rute pengiriman "
            "harian mereka sudah penuh, sehingga penambahan laporan manual dari kurir akan memperlambat pengiriman."
        ),
        "prompt": "Tindakan yang paling tepat untuk menurunkan keluhan terbanyak adalah ...",
        "options": {
            "A": "Memberikan potongan ongkos kirim kepada pelanggan yang paketnya terlambat.",
            "B": "Menugaskan kurir mengirim pesan manual kepada pelanggan setiap selesai mengantar beberapa paket.",
            "C": "Menambah petugas layanan pelanggan untuk menjawab pertanyaan status paket melalui telepon.",
            "D": "Meminta pelanggan memeriksa nomor resi secara berkala melalui halaman pelacakan yang sudah ada.",
            "E": "Memperbaiki sistem pembaruan status paket secara otomatis pada titik-titik perjalanan penting.",
        },
        "answer": "E",
        "key_concept": "Solusi harus menyasar keluhan dominan (70% ketidakjelasan posisi paket) tanpa melanggar batasan kapasitas kurir.",
        "steps": [
            ("Langkah 1 · Identifikasi masalah utama & batasan",
             "<b>Keluhan terbesar (70%):</b> pelanggan tidak mengetahui posisi paket.<br>"
             "<b>Batasan:</b> rute harian kurir sudah penuh; laporan manual dari kurir akan memperlambat pengiriman."),
            ("Langkah 2 · Pilih solusi yang tepat sasaran dan efisien",
             "Pembaruan status otomatis pada titik perjalanan penting mengatasi akar masalah keterbukaan status paket tanpa menambah beban kerja manual kurir."),
        ],
        "option_analysis": {
            "A": ("salah", "Menyasar keterlambatan (18%), bukan keluhan terbanyak tentang posisi paket (70%)."),
            "B": ("salah", "Pesan manual oleh kurir menambah beban kurir yang sudah penuh dan memperlambat pengiriman."),
            "C": ("salah", "Bersifat reaktif karena pelanggan masih harus menelepon layanan pelanggan akibat status belum jelas."),
            "D": ("salah", "Membebankan pengecekan ke pelanggan padahal masalahnya adalah sistem pembaruan yang belum memadai."),
            "E": ("benar", "Pembaruan status otomatis langsung menargetkan keluhan 70% tanpa menambah beban manual kurir."),
        },
    },
    {
        "num": 21,
        "orig_num": 22,
        "category": "Penalaran Kuantitatif · Pola Bilangan",
        "difficulty": "Medium",
        "duration_sec": 90,
        "stem": (
            "Sebuah apotek mencatat jumlah persediaan obat X setiap hari selama tujuh hari berturut-turut. Tercatat "
            "jumlah obat dari hari pertama hingga hari ketujuh berturut-turut adalah <b>18, 23, 25, 30, 29, 37, 39</b> kotak.<br><br>"
            "Diketahui terdapat satu hari dengan pencatatan keliru sehingga jumlah persediaan obat pada hari tersebut "
            "tidak sesuai dengan yang sebenarnya."
        ),
        "prompt": "Jika perubahan jumlah persediaan mengikuti pola tertentu, pada hari ke berapakah kesalahan pencatatan tersebut?",
        "options": {
            "A": "Hari ke-2",
            "B": "Hari ke-3",
            "C": "Hari ke-4",
            "D": "Hari ke-5",
            "E": "Hari ke-6",
        },
        "answer": "D",
        "key_concept": "Barisan mengikuti pola selisih bergantian +5, +2, +5, +2, ... sehingga suku ke-5 seharusnya 30 + 2 = 32 (bukan 29).",
        "steps": [
            ("Langkah 1 · Amati selisih antarsuku",
             "23 − 18 = <b>+5</b> &nbsp;|&nbsp; 25 − 23 = <b>+2</b> &nbsp;|&nbsp; 30 − 25 = <b>+5</b><br>"
             "29 − 30 = −1 (tidak konsisten) &nbsp;|&nbsp; 37 − 29 = +8 (tidak konsisten) &nbsp;|&nbsp; 39 − 37 = <b>+2</b>."),
            ("Langkah 2 · Tentukan suku yang salah",
             "Pola konsistennya adalah <b>+5, +2, +5, +2, +5, +2</b>.<br>"
             "Hari ke-5 seharusnya bernilai 30 + 2 = <b>32</b> (lalu 32 + 5 = 37, dan 37 + 2 = 39). Maka yang keliru adalah hari ke-5."),
        ],
        "option_analysis": {
            "A": ("salah", "Hari ke-2 bernilai 23 (18 + 5), sudah sesuai pola +5."),
            "B": ("salah", "Hari ke-3 bernilai 25 (23 + 2), sudah sesuai pola +2."),
            "C": ("salah", "Hari ke-4 bernilai 30 (25 + 5), sudah sesuai pola +5."),
            "D": ("benar", "Hari ke-5 tercatat 29, padahal seharusnya 30 + 2 = 32 agar deret 18, 23, 25, 30, 32, 37, 39 konsisten."),
            "E": ("salah", "Hari ke-6 bernilai 37 (32 + 5), sudah konsisten dengan hari ke-7 (39 = 37 + 2)."),
        },
    },
    {
        "num": 22,
        "orig_num": 25,
        "category": "Penalaran Kuantitatif · Perbandingan",
        "difficulty": "Medium",
        "duration_sec": 90,
        "stem": (
            "Dalam pembuatan minuman kesehatan, diperlukan bahan berupa air, sari kunyit, larutan jahe, dan madu. Tiga "
            "bahan pertama memiliki perbandingan 5 : 4 : 3. Volume madu adalah 25% dari volume air. Jika madu yang "
            "digunakan adalah 2,5 liter, berapakah volume larutan jahe yang digunakan?"
        ),
        "prompt": "",
        "options": {
            "A": "6 liter",
            "B": "7,5 liter",
            "C": "8 liter",
            "D": "9,5 liter",
            "E": "10 liter",
        },
        "answer": "A",
        "answer_note": "Catatan: Pada halaman 35 dokumen PDF tertulis 'Jadi, jawaban yang tepat adalah B', namun perhitungan PDF sendiri menghasilkan V_jahe = 6 liter yang sesuai dengan Opsi A.",
        "key_concept": "Misalkan air = 5x, kunyit = 4x, jahe = 3x. Karena madu = 25% × 5x = 1,25x = 2,5 L, maka x = 2 dan V_jahe = 3(2) = 6 liter.",
        "steps": [
            ("Langkah 1 · Nyatakan perbandingan dalam variabel x",
             "Air : Sari Kunyit : Larutan Jahe = 5 : 4 : 3 ⇒ <b>V<sub>air</sub> = 5x</b>, <b>V<sub>kunyit</sub> = 4x</b>, <b>V<sub>jahe</sub> = 3x</b>."),
            ("Langkah 2 · Cari nilai x dan volume larutan jahe",
             "V<sub>madu</sub> = 25% × V<sub>air</sub> = 0,25 × 5x = <b>1,25x</b>.<br>"
             "Diketahui V<sub>madu</sub> = 2,5 liter ⇒ 1,25x = 2,5 ⇒ <b>x = 2</b>.<br>"
             "Maka <b>V<sub>jahe</sub> = 3x = 3 × 2 = 6 liter</b> (Opsi A)."),
        ],
        "option_analysis": {
            "A": ("benar", "V_jahe = 3x = 3 × 2 = 6 liter (sesuai hasil perhitungan tepat)."),
            "B": ("salah", "7,5 liter bukan nilai 3x (di PDF ada salah tulis kunci 'B' meski hitungannya mendapat 6 liter)."),
            "C": ("salah", "8 liter merupakan volume sari kunyit (4x = 4 × 2 = 8 liter), bukan larutan jahe."),
            "D": ("salah", "Tidak sesuai dengan hasil 3x = 6 liter."),
            "E": ("salah", "10 liter merupakan volume air (5x = 5 × 2 = 10 liter), bukan larutan jahe."),
        },
    },
    {
        "num": 23,
        "orig_num": 29,
        "category": "Penalaran Kuantitatif · Kecukupan Data",
        "difficulty": "Hard",
        "duration_sec": 105,
        "stem": (
            "Dua dus minuman dibagikan kepada empat kelompok kerja, yaitu A, B, C, dan D. Berikut informasi yang tersedia.<br>"
            "<ol class='q-ol'>"
            "<li>Kelompok B menerima dua kali banyak minuman yang diterima Kelompok C.</li>"
            "<li>Kelompok A menerima setengah dari seluruh minuman.</li>"
            "<li>Kelompok C dan D menerima jumlah minuman yang sama dari sisa minuman setelah Kelompok A menerima bagiannya.</li>"
            "<li>Setiap dus berisi 24 kotak minuman.</li>"
            "</ol>"
        ),
        "prompt": "Informasi manakah yang dapat digunakan untuk menentukan jumlah kotak minuman yang diterima Kelompok A?",
        "options": {
            "A": "I dan II",
            "B": "I dan III",
            "C": "II dan III",
            "D": "II dan IV",
            "E": "III dan IV",
        },
        "answer": "D",
        "key_concept": "Informasi IV memberi total minuman (2 × 24 = 48 kotak) dan Informasi II memberi porsi A (1/2 × 48 = 24 kotak).",
        "steps": [
            ("Langkah 1 · Identifikasi informasi untuk menghitung bagian A",
             "Untuk mengetahui jumlah kotak yang diterima Kelompok A, diperlukan <b>total kotak minuman</b> dan <b>proporsi bagian Kelompok A</b>."),
            ("Langkah 2 · Evaluasi kecukupan tiap pernyataan",
             "<b>Informasi IV:</b> tiap dus berisi 24 kotak ⇒ total 2 dus = 2 × 24 = <b>48 kotak</b>.<br>"
             f"<b>Informasi II:</b> A menerima setengah seluruh minuman ⇒ {frac(1,2)} × 48 = <b>24 kotak</b>.<br>"
             "Jadi, Informasi II dan IV bersama-sama cukup untuk menjawab."),
        ],
        "option_analysis": {
            "A": ("salah", "Informasi I dan II belum memberi tahu isi per dus sehingga jumlah total kotak belum diketahui."),
            "B": ("salah", "Informasi I dan III hanya membahas perbandingan B, C, D tanpa total minuman maupun porsi A."),
            "C": ("salah", "Informasi II dan III tidak memberikan jumlah kotak per dus (total minuman masih abstrak)."),
            "D": ("benar", "Informasi II (setengah bagian) + IV (24 kotak/dus ⇒ total 48 kotak) langsung menghasilkan bagian A = 24 kotak."),
            "E": ("salah", "Informasi III dan IV tidak menyebutkan proporsi bagian yang diterima Kelompok A."),
        },
    },
    {
        "num": 24,
        "orig_num": 7,
        "category": "Penalaran Deduktif · Silogisme Kategorik",
        "difficulty": "Hard",
        "duration_sec": 120,
        "stem": (
            "Beberapa petugas pada giliran malam merupakan teknisi baterai kendaraan listrik. Semua teknisi baterai "
            "kendaraan listrik menangani sistem bertegangan tinggi. Tidak seorang pun yang menangani sistem "
            "bertegangan tinggi ditugaskan secara khusus di area bertegangan rendah. Pusat servis juga menyediakan ruang "
            "istirahat terpisah bagi petugas giliran malam."
        ),
        "prompt": "Manakah simpulan berikut yang BENAR?",
        "options": {
            "A": "Beberapa petugas giliran malam tidak ditugaskan secara khusus di area bertegangan rendah.",
            "B": "Semua petugas giliran malam menangani sistem bertegangan tinggi.",
            "C": "Beberapa teknisi baterai ditugaskan secara khusus di area bertegangan rendah.",
            "D": "Semua teknisi yang tidak bekerja di area bertegangan rendah merupakan teknisi baterai.",
            "E": "Beberapa petugas giliran malam tidak menangani sistem bertegangan tinggi.",
        },
        "answer": "A",
        "key_concept": "Sebagian GM adalah TB, TB → TT, dan TT → ¬AR menghasilkan simpulan sah: Beberapa GM bukan AR.",
        "steps": [
            ("Langkah 1 · Identifikasi premis & permisalan",
             "<b>GM</b> = petugas giliran malam; <b>TB</b> = teknisi baterai; <b>TT</b> = menangani sistem bertegangan tinggi; <b>AR</b> = ditugaskan khusus di area bertegangan rendah.<br>"
             "Kalimat ruang istirahat terpisah tidak relevan untuk penarikan simpulan."),
            ("Langkah 2 · Susun hubungan antarpremis",
             "Diketahui: <b>Beberapa GM adalah TB</b>, <b>TB → TT</b>, dan <b>TT → ¬AR</b>.<br>"
             "Gabungan: <b>TB → TT → ¬AR</b>. Karena beberapa GM merupakan TB, maka <b>Beberapa GM bukan AR</b>."),
        ],
        "option_analysis": {
            "A": ("benar", "Petugas giliran malam yang merupakan teknisi baterai menangani sistem bertegangan tinggi sehingga tidak ditugaskan di area bertegangan rendah."),
            "B": ("salah", "Premis hanya menyebut <i>beberapa</i> petugas giliran malam sebagai teknisi baterai, bukan semua."),
            "C": ("salah", "Bertentangan dengan rantai TB → TT → ¬AR."),
            "D": ("salah", "Membalik TB → ¬AR menjadi ¬AR → TB tidak sah; pihak lain pun bisa tidak bertugas di AR."),
            "E": ("salah", "Premis hanya memastikan sebagian GM menangani TT, tidak memastikan adanya GM yang tidak menangani TT."),
        },
    },
    {
        "num": 25,
        "orig_num": 12,
        "category": "Penalaran Deduktif · Syarat Cukup",
        "difficulty": "Hard",
        "duration_sec": 120,
        "stem": (
            "Di perpustakaan kota, peminjam yang memesan buku melalui katalog digital memperoleh nomor antrean "
            "prioritas. Nomor antrean prioritas membuat peminjam dilayani pada hari yang sama apabila buku yang dipesan "
            "tersedia di rak layanan. Mira memesan buku melalui katalog digital. Petugas menyimpulkan bahwa Mira akan "
            "dilayani pada hari yang sama."
        ),
        "prompt": "Informasi tambahan yang diperlukan agar simpulan petugas tersebut tepat adalah ...",
        "options": {
            "A": "Nomor antrean prioritas Mira masih tercatat aktif hingga akhir jam layanan pada hari itu.",
            "B": "Katalog digital hanya menerima pesanan untuk buku yang terdaftar dalam koleksi perpustakaan kota.",
            "C": "Buku yang dipesan Mira melalui katalog digital tersedia di rak layanan pada hari itu.",
            "D": "Peminjam bernomor antrean prioritas dilayani lebih dulu daripada peminjam antrean biasa ketika loket buka.",
            "E": "Peminjam yang dilayani pada hari yang sama tetap harus menunjukkan kartu anggota perpustakaan.",
        },
        "answer": "C",
        "key_concept": "Dari P → Q dan (Q ∧ R) → S serta fakta P, sudah diperoleh Q; agar S pasti terjadi masih dibutuhkan syarat R.",
        "steps": [
            ("Langkah 1 · Uraikan aturan dalam bentuk logika",
             "<b>P</b> = memesan lewat katalog digital; <b>Q</b> = mendapat nomor antrean prioritas; <b>R</b> = buku tersedia di rak layanan; <b>S</b> = dilayani pada hari yang sama.<br>"
             "Aturan: <b>P → Q</b> dan <b>(Q ∧ R) → S</b>."),
            ("Langkah 2 · Cocokkan dengan fakta tentang Mira",
             "Diketahui <b>P</b> (Mira memesan lewat katalog digital), sehingga pasti diperoleh <b>Q</b>. Agar <b>S</b> dapat disimpulkan, satu-satunya syarat yang masih kurang adalah <b>R</b> (buku tersedia di rak layanan pada hari itu)."),
        ],
        "option_analysis": {
            "A": ("salah", "Stimulus tidak mensyaratkan nomor antrean aktif hingga akhir jam layanan."),
            "B": ("salah", "Buku yang terdaftar di koleksi belum tentu tersedia di rak layanan pada hari tersebut."),
            "C": ("benar", "Melengkapi syarat R sehingga kondisi Q ∧ R terpenuhi dan menjamin Mira dilayani pada hari yang sama (S)."),
            "D": ("salah", "Menjelaskan urutan layanan antrean, tidak memastikan ketersediaan buku di rak layanan."),
            "E": ("salah", "Informasi kartu anggota tidak termasuk dalam syarat aturan pada stimulus."),
        },
    },
    {
        "num": 26,
        "orig_num": 20,
        "category": "Penalaran Kuantitatif · Interpretasi Grafik",
        "difficulty": "Hard",
        "duration_sec": 120,
        "stem": "Diberikan data sebagai berikut.",
        "visual": "chart_q20",
        "prompt": "Pada hari apa persentase produk cacat terhadap total produksi paling kecil?",
        "options": {
            "A": "Senin",
            "B": "Selasa",
            "C": "Rabu",
            "D": "Kamis",
            "E": "Jumat",
        },
        "answer": "B",
        "key_concept": "Bandingkan rasio produk cacat (TIDAK Lolos QC) per hari; Selasa memiliki rasio terkecil (~4,81% terhadap total atau ~5,05% terhadap lolos QC).",
        "steps": [
            ("Langkah 1 · Baca nilai dari grafik",
             "Senin: 460 lolos, 40 cacat (total 500) · Selasa: 594 lolos, 30 cacat (total 624) · Rabu: 540 lolos, 60 cacat (total 600) · Kamis: 700 lolos, 63 cacat (total 763) · Jumat: 693 lolos, 77 cacat (total 770)."),
            ("Langkah 2 · Hitung rasio produk cacat tiap hari",
             "<b>Persentase cacat terhadap total produksi:</b><br>"
             f"Senin = {frac(40,500)} = 8,00% · <b>Selasa = {frac(30,624)} ≈ 4,81%</b> · Rabu = {frac(60,600)} = 10,00% · Kamis = {frac(63,763)} ≈ 8,26% · Jumat = {frac(77,770)} = 10,00%.<br>"
             f"<span class='mut-note'>(Pada pembahasan PDF digunakan rasio cacat/lolos: {frac(30,594)} = {frac(5,99)} ≈ 0,0505 untuk Selasa, yang juga terkecil.)</span>"),
        ],
        "option_analysis": {
            "A": ("salah", f"Senin: {frac(40,500)} = 8,00% (atau rasio cacat/lolos {frac(40,460)} = {frac(2,23)} ≈ 8,70%)."),
            "B": ("benar", f"Selasa: {frac(30,624)} ≈ 4,81% (atau rasio cacat/lolos {frac(30,594)} = {frac(5,99)} ≈ 5,05%) — paling kecil."),
            "C": ("salah", f"Rabu: {frac(60,600)} = 10,00% (atau rasio cacat/lolos {frac(60,540)} = {frac(1,9)} ≈ 11,11%)."),
            "D": ("salah", f"Kamis: {frac(63,763)} ≈ 8,26% (atau rasio cacat/lolos {frac(63,700)} = {frac(9,100)} = 9,00%)."),
            "E": ("salah", f"Jumat: {frac(77,770)} = 10,00% (atau rasio cacat/lolos {frac(77,693)} = {frac(1,9)} ≈ 11,11%)."),
        },
    },
    {
        "num": 27,
        "orig_num": 3,
        "category": "Penalaran Induktif · Evaluasi Bukti",
        "difficulty": "Hard",
        "duration_sec": 135,
        "stem": (
            "Komunitas penerjemah subtitle film pendek menggunakan daftar istilah bersama untuk menjaga konsistensi "
            "terjemahan dialog teknis. Pada enam film sebelum daftar tersebut digunakan, catatan revisi akibat "
            "ketidakkonsistenan istilah lebih banyak dibandingkan pada enam film berikutnya setelah daftar mulai "
            "digunakan dan diperbarui secara rutin. Jumlah penerjemah dan waktu penyuntingan pada kedua kelompok film "
            "relatif sama. Namun, film-film pada periode berikutnya memuat sedikit lebih sedikit istilah teknis yang berbeda."
        ),
        "prompt": "Manakah simpulan yang PALING DIDUKUNG oleh informasi tersebut?",
        "options": {
            "A": "Kesamaan jumlah penerjemah dan waktu penyuntingan menunjukkan bahwa daftar istilah menjadi faktor utama penurunan revisi.",
            "B": "Lebih sedikitnya istilah teknis pada periode berikutnya lebih mungkin menjelaskan penurunan revisi daripada penggunaan daftar istilah.",
            "C": "Penggunaan daftar istilah berkaitan dengan berkurangnya revisi, tetapi perbedaan isi film masih dapat ikut menjelaskan pola tersebut.",
            "D": "Daftar istilah tampak lebih efektif pada film yang memuat lebih sedikit istilah teknis dibandingkan film yang lebih teknis.",
            "E": "Perbedaan jumlah istilah teknis membuat penurunan revisi pada kedua periode tidak dapat dibandingkan secara bermakna.",
        },
        "answer": "C",
        "key_concept": "Ada korelasi antara daftar istilah dan turunnya revisi, tetapi faktor perancu (jumlah istilah teknis lebih sedikit) tetap harus diperhitungkan.",
        "steps": [
            ("Langkah 1 · Identifikasi pola yang ditemukan",
             "Setelah daftar istilah rutin digunakan, revisi inkonsistensi menurun. Jumlah penerjemah dan waktu penyuntingan relatif sama, namun film periode berikutnya memiliki sedikit lebih sedikit istilah teknis."),
            ("Langkah 2 · Tentukan batas simpulan",
             "Terdapat keterkaitan antara penggunaan daftar istilah dan berkurangnya revisi. Namun karena isi film tidak sepenuhnya sebanding, perbedaan jumlah istilah teknis masih dapat ikut berkontribusi terhadap penurunan revisi."),
        ],
        "option_analysis": {
            "A": ("salah", "Kesamaan dua faktor tidak membuktikan daftar istilah sebagai faktor utama karena jumlah istilah teknis berbeda."),
            "B": ("salah", "Tidak ada informasi yang membuktikan jumlah istilah teknis lebih kuat pengaruhnya daripada daftar istilah."),
            "C": ("benar", "Mengakui keterkaitan daftar istilah dengan penurunan revisi sekaligus mempertimbangkan kontribusi perbedaan isi film."),
            "D": ("salah", "Stimulus tidak membandingkan efektivitas daftar istilah antarfilm dengan kadar teknis berbeda."),
            "E": ("salah", "Perbedaan tersebut hanya membatasi kekuatan simpulan kausal, bukan membuat data sama sekali tidak dapat dibandingkan."),
        },
    },
    {
        "num": 28,
        "orig_num": 23,
        "category": "Penalaran Kuantitatif · Grafik & Keuntungan",
        "difficulty": "Hard",
        "duration_sec": 135,
        "stem": "Berikut adalah data mengenai pendapatan dan biaya operasional Perusahaan X dalam 5 tahun.",
        "visual": "chart_q23",
        "prompt": "Manakah pernyataan berikut yang paling tepat berdasarkan data tersebut?",
        "options": {
            "A": "Keuntungan usaha selalu meningkat setiap tahun.",
            "B": "Tahun 2021 memiliki keuntungan tertinggi dibanding tahun lainnya.",
            "C": "Tahun 2022 lebih menguntungkan daripada tahun 2021.",
            "D": "Penurunan pendapatan pada 2020 membuat usaha mengalami kerugian.",
            "E": "Biaya tertinggi selalu menghasilkan keuntungan terendah.",
        },
        "answer": "B",
        "key_concept": "Keuntungan = Pendapatan − Biaya Operasional; nilai tertinggi terjadi pada tahun 2021 sebesar 35 juta.",
        "steps": [
            ("Langkah 1 · Hitung keuntungan tiap tahun (Pendapatan − Biaya)",
             "<b>2019:</b> 180 − 150 = <b>30 juta</b> · <b>2020:</b> 170 − 140 = <b>30 juta</b> · <b>2021:</b> 210 − 175 = <b>35 juta</b>.<br>"
             "<b>2022:</b> 240 − 215 = <b>25 juta</b> (di teks PDF tertulis 230 − 215 = 15 juta) · <b>2023:</b> 250 − 220 = <b>30 juta</b> (di PDF tertulis 240 − 220 = 20 juta)."),
            ("Langkah 2 · Bandingkan keuntungan antartahun",
             "Baik berdasarkan pembacaan grafik maupun catatan perhitungan PDF, keuntungan tertinggi tetap pada <b>tahun 2021 (35 juta)</b>."),
        ],
        "option_analysis": {
            "A": ("salah", "Keuntungan tidak selalu naik (2019→2020 tetap 30 juta; 2021→2022 justru turun)."),
            "B": ("benar", "Keuntungan tahun 2021 adalah 35 juta, tertinggi dibanding tahun 2019, 2020, 2022, dan 2023."),
            "C": ("salah", "Keuntungan tahun 2022 (25 juta / 15 juta di PDF) lebih rendah daripada tahun 2021 (35 juta)."),
            "D": ("salah", "Pada 2020 pendapatan turun dari 180 ke 170, tetapi tetap untung 30 juta (bukan rugi)."),
            "E": ("salah", "Biaya tertinggi terjadi pada 2023 (220 juta), namun keuntungan terendah justru terjadi pada 2022."),
        },
    },
    {
        "num": 29,
        "orig_num": 10,
        "category": "Penalaran Induktif · Paradoks Simpson",
        "difficulty": "Hard",
        "duration_sec": 180,
        "stem": (
            "Studio keramik mencatat kondisi pengeringan dan hasil pembakaran gelas dengan jenis glasir serta suhu "
            "pembakaran yang sama. Dalam ringkasan awal, gelas berbibir tidak rata tampak lebih jarang mengalami "
            "retakan dibandingkan gelas berbibir rata.<br><br>"
            "Ketika catatan dipisahkan berdasarkan proses pengeringan, pola yang berbeda terlihat. Baik pada gelas yang "
            "masuk tungku terlalu cepat maupun pada gelas yang dikeringkan sesuai jadwal, gelas berbibir tidak rata justru "
            "lebih sering mengalami retakan. Catatan produksi juga menunjukkan bahwa gelas berbibir tidak rata lebih "
            "banyak berasal dari kelompok yang dikeringkan sesuai jadwal, sedangkan gelas berbibir rata lebih banyak "
            "berasal dari kelompok yang masuk tungku terlalu cepat."
        ),
        "prompt": "Berdasarkan informasi tersebut, manakah simpulan yang PALING DIDUKUNG?",
        "options": {
            "A": "Ringkasan awal menunjukkan bahwa bentuk bibir tidak rata cenderung melindungi gelas dari retakan.",
            "B": "Waktu pengeringan dapat memengaruhi gambaran hubungan antara bentuk bibir dan retakan.",
            "C": "Bentuk bibir merupakan faktor yang lebih penting daripada proses pengeringan dalam menentukan retakan.",
            "D": "Bentuk bibir mengubah kuat-lemahnya hubungan antara proses pengeringan dan retakan.",
            "E": "Perbedaan proses pengeringan menjelaskan seluruh perbedaan retakan antara kedua bentuk bibir.",
        },
        "answer": "B",
        "key_concept": "Perbedaan komposisi proses pengeringan membalikkan tren agregat dibanding tren di tiap subkelompok (fenomena Simpson).",
        "steps": [
            ("Langkah 1 · Bandingkan pola agregat vs kondisi sebanding",
             "Pada ringkasan awal, gelas berbibir tidak rata tampak lebih jarang retak. Namun di masing-masing kelompok pengeringan (terlalu cepat maupun sesuai jadwal), gelas berbibir tidak rata justru <b>lebih sering</b> retak."),
            ("Langkah 2 · Cari faktor penyebab perbedaan pola",
             "Komposisi proses pengeringan kedua bentuk bibir tidak sama. Karena waktu pengeringan juga memengaruhi retakan, ringkasan awal menjadi bias jika tidak memperhitungkan waktu pengeringan."),
        ],
        "option_analysis": {
            "A": ("salah", "Pola ringkasan awal tidak bertahan ketika proses pengeringan diperhitungkan."),
            "B": ("benar", "Perbedaan komposisi waktu pengeringan membuat gambaran keseluruhan berbeda dari perbandingan pada kondisi sebanding."),
            "C": ("salah", "Data menunjukkan keduanya berkaitan dengan retakan, tanpa dasar menentukan mana yang lebih penting."),
            "D": ("salah", "Tidak ada informasi cukup bahwa bentuk bibir mengubah kekuatan hubungan pengeringan dan retakan."),
            "E": ("salah", "Setelah pengeringan dikendalikan, perbedaan retakan antar bentuk bibir masih terlihat."),
        },
    },
]
