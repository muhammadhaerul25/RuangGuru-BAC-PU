# -*- coding: utf-8 -*-
"""Data Materi Presentasi Interaktif (Minimalist, Calm & Clear Edition):
Penalaran Kuantitatif — Pertemuan ke-09 (XII SMA | SNBT | Brain Academy by Ruangguru).
Slide materi dirancang bersih, lega, dan tidak ramai — fokus pada visual SVG yang jernih,
rumus inti, serta contoh langkah konkret yang tetap detail dan mudah dibaca di layar kelas.
"""
import base64
import pathlib

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
LOGO_PATH = GEN_DIR / "assets" / "ruangguru_logo.png"


def logo_data_uri() -> str:
    b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


DECK_META = {
    "code": "PU · P09",
    "badge": "XII SMA · SNBT · PERTEMUAN 09",
    "brand": "Brain Academy by Ruangguru",
    "subject": "Penalaran Umum",
    "topic": "Penalaran Kuantitatif",
    "title": "Latihan Soal Dasar Penalaran Kuantitatif",
    "subtitle": "Materi Visual Ringkas, Mini Kuis Bertimer & Bank Soal Interaktif",
    "prereq": "Dasar-Dasar Operasi Hitung Bilangan",
    "learning_objective": (
        "Menguasai 5 pilar Penalaran Kuantitatif dasar (LO1–LO6): operasi hitung campuran, "
        "rasio & persentase, pemodelan soal cerita (persamaan, rata-rata, waktu, untung), "
        "membaca & mengolah data tabel/nilai berbobot, serta mengenali pola bilangan dasar."
    ),
    "total_questions": 30,
    "kuis_breakdown": [
        ("Kuis 1 · Operasi Hitung", "1–9", 9),
        ("Kuis 2 · Rasio & Persen", "1–6", 6),
        ("Kuis 3 · Soal Cerita", "1–6", 6),
        ("Kuis 4 · Data Tabel", "1–5", 5),
        ("Kuis 5 · Pola Bilangan", "1–4", 4),
    ],
    "total_stars": 30,
}


def svg_urutan_operasi() -> str:
    """Diagram hierarki prioritas operasi hitung (KaBaTaKu) yang tenang dan bersih."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 96" class="min-svg" role="img" aria-label="Urutan Prioritas Operasi Hitung">
  <rect x="4" y="8" width="98" height="80" rx="11" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.6"/>
  <text x="53" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#0E7490">1 · KURUNG</text>
  <text x="53" y="55" text-anchor="middle" font-size="17" font-weight="800" fill="#0F172A">( ... )</text>
  <text x="53" y="75" text-anchor="middle" font-size="9.5" fill="#475569">Paling dulu</text>

  <path d="M106 48 H119" stroke="#CBD5E1" stroke-width="1.8" stroke-linecap="round"/>
  <polygon points="117,44 123,48 117,52" fill="#94A3B8"/>

  <rect x="125" y="8" width="98" height="80" rx="11" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="174" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#64748B">2 · AKAR/PANGKAT</text>
  <text x="174" y="55" text-anchor="middle" font-size="16.5" font-weight="800" fill="#0F172A">√a , a²</text>
  <text x="174" y="75" text-anchor="middle" font-size="9.5" fill="#64748B">Ubah nilainya</text>

  <path d="M227 48 H240" stroke="#CBD5E1" stroke-width="1.8" stroke-linecap="round"/>
  <polygon points="238,44 244,48 238,52" fill="#94A3B8"/>

  <rect x="246" y="8" width="98" height="80" rx="11" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="295" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#64748B">3 · KALI / BAGI</text>
  <text x="295" y="55" text-anchor="middle" font-size="17" font-weight="800" fill="#0F172A">× , ÷</text>
  <text x="295" y="75" text-anchor="middle" font-size="9.5" fill="#64748B">Kiri → kanan</text>

  <path d="M348 48 H361" stroke="#CBD5E1" stroke-width="1.8" stroke-linecap="round"/>
  <polygon points="359,44 365,48 359,52" fill="#94A3B8"/>

  <rect x="367" y="8" width="89" height="80" rx="11" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="411" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#64748B">4 · TAMBAH/KURANG</text>
  <text x="411" y="55" text-anchor="middle" font-size="17" font-weight="800" fill="#0F172A">+ , −</text>
  <text x="411" y="75" text-anchor="middle" font-size="9.5" fill="#64748B">Terakhir</text>
</svg>"""


def svg_rasio_bar() -> str:
    """Visualisasi model blok rasio 2 : 3 dengan total 50 buah -> 1 blok = 10."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 108" class="min-svg" role="img" aria-label="Ilustrasi Model Blok Rasio 2 banding 3">
  <rect x="2" y="2" width="456" height="104" rx="12" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>
  <text x="16" y="22" font-size="9.5" font-weight="800" fill="#64748B">CONTOH MODEL BLOK · APEL : JERUK = 2 : 3 (TOTAL = 50)</text>

  <text x="16" y="49" font-size="10.5" font-weight="700" fill="#0F172A">Apel (2)</text>
  <rect x="86" y="33" width="60" height="24" rx="6" fill="#00A8B5"/>
  <text x="116" y="49" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">10</text>
  <rect x="150" y="33" width="60" height="24" rx="6" fill="#00A8B5"/>
  <text x="180" y="49" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">10</text>
  <text x="222" y="49" font-size="11" font-weight="700" fill="#0E7490">= 20</text>

  <text x="16" y="83" font-size="10.5" font-weight="700" fill="#0F172A">Jeruk (3)</text>
  <rect x="86" y="67" width="60" height="24" rx="6" fill="#0F172A"/>
  <text x="116" y="83" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">10</text>
  <rect x="150" y="67" width="60" height="24" rx="6" fill="#0F172A"/>
  <text x="180" y="83" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">10</text>
  <rect x="214" y="67" width="60" height="24" rx="6" fill="#0F172A"/>
  <text x="244" y="83" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">10</text>
  <text x="286" y="83" font-size="11" font-weight="700" fill="#0F172A">= 30</text>

  <rect x="328" y="33" width="116" height="58" rx="9" fill="#FFFFFF" stroke="#99F6E4" stroke-width="1.4"/>
  <text x="386" y="51" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">Total = 2 + 3 = 5</text>
  <text x="386" y="68" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0E7490">1 blok = 50 ÷ 5</text>
  <text x="386" y="83" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">= 10 buah</text>
</svg>"""


def svg_cerita_model() -> str:
    """Alur pemodelan soal cerita yang ringkas dan tenang."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 88" class="min-svg" role="img" aria-label="Alur Pemodelan Soal Cerita">
  <rect x="4" y="8" width="100" height="72" rx="10" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.3"/>
  <text x="54" y="28" text-anchor="middle" font-size="9" font-weight="800" fill="#64748B">1 · BACA</text>
  <text x="54" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">Kunci angka</text>
  <text x="54" y="64" text-anchor="middle" font-size="9.5" fill="#64748B">&amp; target</text>

  <path d="M108 44 H121" stroke="#CBD5E1" stroke-width="1.8"/>
  <polygon points="119,40 125,44 119,48" fill="#94A3B8"/>

  <rect x="127" y="8" width="116" height="72" rx="10" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.6"/>
  <text x="185" y="28" text-anchor="middle" font-size="9" font-weight="800" fill="#0E7490">2 · MODEL</text>
  <text x="185" y="48" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">2x + 5rb = 21rb</text>
  <text x="185" y="64" text-anchor="middle" font-size="9.5" fill="#0E7490">Ubah jadi kalimat</text>

  <path d="M247 44 H260" stroke="#CBD5E1" stroke-width="1.8"/>
  <polygon points="258,40 264,44 258,48" fill="#94A3B8"/>

  <rect x="266" y="8" width="90" height="72" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <text x="311" y="28" text-anchor="middle" font-size="9" font-weight="800" fill="#64748B">3 · HITUNG</text>
  <text x="311" y="48" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">x = 8rb</text>
  <text x="311" y="64" text-anchor="middle" font-size="9.5" fill="#64748B">Bertahap</text>

  <path d="M360 44 H373" stroke="#CBD5E1" stroke-width="1.8"/>
  <polygon points="371,40 377,44 371,48" fill="#94A3B8"/>

  <rect x="379" y="8" width="77" height="72" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.4"/>
  <text x="417" y="28" text-anchor="middle" font-size="9" font-weight="800" fill="#047857">4 · CEK</text>
  <text x="417" y="48" text-anchor="middle" font-size="11" font-weight="800" fill="#065F46">2(8)+5</text>
  <text x="417" y="64" text-anchor="middle" font-size="9.5" fill="#047857">= 21 ✓</text>
</svg>"""


def svg_tabel_anatomi() -> str:
    """Visualisasi tabel beranotasi yang bersih: Judul, Baris Target, dan Nilai."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 120" class="min-svg" role="img" aria-label="Anatomi Membaca Data Tabel Tanpa Salah Baris">
  <rect x="4" y="4" width="224" height="112" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="4" y="4" width="224" height="26" rx="10" fill="#0F172A"/>
  <rect x="4" y="18" width="224" height="12" fill="#0F172A"/>
  <text x="68" y="21" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">Cabang Lomba</text>
  <text x="178" y="21" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">Peserta</text>

  <line x1="128" y1="4" x2="128" y2="116" stroke="#EAECEF" stroke-width="1.2"/>
  <text x="68" y="48" text-anchor="middle" font-size="10.5" fill="#475569">Catur</text>
  <text x="178" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F172A">20</text>
  <line x1="4" y1="56" x2="228" y2="56" stroke="#F1F5F9" stroke-width="1.2"/>

  <rect x="5" y="57" width="222" height="28" fill="#F0FDFA"/>
  <text x="68" y="75" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0E7490">Voli (Target)</text>
  <text x="178" y="75" text-anchor="middle" font-size="11" font-weight="800" fill="#0E7490">32</text>
  <line x1="4" y1="86" x2="228" y2="86" stroke="#99F6E4" stroke-width="1.2"/>

  <text x="68" y="104" text-anchor="middle" font-size="10.5" fill="#475569">Badminton</text>
  <text x="178" y="104" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F172A">28</text>

  <line x1="232" y1="18" x2="256" y2="18" stroke="#94A3B8" stroke-width="1.4"/>
  <text x="264" y="22" font-size="10.5" font-weight="700" fill="#0F172A">1. Cek judul &amp; satuan kolom</text>

  <line x1="232" y1="71" x2="256" y2="71" stroke="#00A8B5" stroke-width="1.8"/>
  <text x="264" y="69" font-size="10.5" font-weight="800" fill="#0E7490">2. Kunci tepat baris yang ditanya</text>
  <text x="264" y="83" font-size="9.8" fill="#64748B">Hindari tertukar baris di atas/bawahnya</text>

  <text x="264" y="106" font-size="10" font-weight="700" fill="#047857">3. Baru hitung: Maks 32 · Selisih 12 · Total 80</text>
</svg>"""


def svg_pola_bilangan() -> str:
    """Diagram lompatan busur untuk 3 pola bilangan utama: + tetap, x tetap, dan selang-seling."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 140" class="min-svg" role="img" aria-label="Ilustrasi 3 Pola Bilangan Utama">
  <rect x="2" y="4" width="220" height="60" rx="10" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>
  <text x="14" y="19" font-size="9" font-weight="800" fill="#0E7490">1 · TAMBAH TETAP (+4)</text>
  <text x="22" y="52" font-size="13" font-weight="800" fill="#0F172A">5</text>
  <text x="66" y="52" font-size="13" font-weight="800" fill="#0F172A">9</text>
  <text x="108" y="52" font-size="13" font-weight="800" fill="#0F172A">13</text>
  <text x="152" y="52" font-size="13" font-weight="800" fill="#0F172A">17</text>
  <text x="194" y="52" font-size="13" font-weight="800" fill="#059669">21</text>
  <path d="M30 38 Q48 23 66 38 M74 38 Q92 23 110 38 M120 38 Q138 23 154 38" fill="none" stroke="#00A8B5" stroke-width="1.4"/>
  <path d="M164 38 Q180 23 196 38" fill="none" stroke="#059669" stroke-width="1.5" stroke-dasharray="3 2"/>
  <text x="48" y="30" text-anchor="middle" font-size="8.5" font-weight="700" fill="#0E7490">+4</text>
  <text x="92" y="30" text-anchor="middle" font-size="8.5" font-weight="700" fill="#0E7490">+4</text>
  <text x="138" y="30" text-anchor="middle" font-size="8.5" font-weight="700" fill="#0E7490">+4</text>
  <text x="180" y="30" text-anchor="middle" font-size="8.5" font-weight="800" fill="#059669">+4</text>

  <rect x="234" y="4" width="224" height="60" rx="10" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>
  <text x="246" y="19" font-size="9" font-weight="800" fill="#475569">2 · KALI TETAP (×3)</text>
  <text x="252" y="52" font-size="13" font-weight="800" fill="#0F172A">2</text>
  <text x="296" y="52" font-size="13" font-weight="800" fill="#0F172A">6</text>
  <text x="338" y="52" font-size="13" font-weight="800" fill="#0F172A">18</text>
  <text x="382" y="52" font-size="13" font-weight="800" fill="#0F172A">54</text>
  <text x="424" y="52" font-size="13" font-weight="800" fill="#059669">162</text>
  <path d="M260 38 Q278 23 296 38 M304 38 Q322 23 340 38 M350 38 Q368 23 384 38" fill="none" stroke="#64748B" stroke-width="1.4"/>
  <path d="M396 38 Q412 23 428 38" fill="none" stroke="#059669" stroke-width="1.5" stroke-dasharray="3 2"/>
  <text x="278" y="30" text-anchor="middle" font-size="8.5" font-weight="700" fill="#475569">×3</text>
  <text x="322" y="30" text-anchor="middle" font-size="8.5" font-weight="700" fill="#475569">×3</text>
  <text x="368" y="30" text-anchor="middle" font-size="8.5" font-weight="700" fill="#475569">×3</text>
  <text x="412" y="30" text-anchor="middle" font-size="8.5" font-weight="800" fill="#059669">×3</text>

  <rect x="2" y="72" width="456" height="64" rx="10" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.3"/>
  <text x="14" y="88" font-size="9" font-weight="800" fill="#0E7490">3 · SELANG-SELING (PISAHKAN POSISI GANJIL &amp; GENAP)</text>
  <circle cx="44" cy="113" r="12.5" fill="#00A8B5"/><text x="44" y="117" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">2</text>
  <circle cx="102" cy="113" r="12.5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/><text x="102" y="117" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">10</text>
  <circle cx="160" cy="113" r="12.5" fill="#00A8B5"/><text x="160" y="117" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">5</text>
  <circle cx="218" cy="113" r="12.5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/><text x="218" y="117" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">12</text>
  <circle cx="276" cy="113" r="12.5" fill="#00A8B5"/><text x="276" y="117" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">8</text>
  <circle cx="334" cy="113" r="12.5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/><text x="334" y="117" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">14</text>
  <circle cx="394" cy="113" r="13.5" fill="#059669"/><text x="394" y="117" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">11</text>

  <path d="M52 100 Q102 86 152 100 M168 100 Q218 86 268 100" fill="none" stroke="#00A8B5" stroke-width="1.5"/>
  <path d="M284 100 Q336 86 384 100" fill="none" stroke="#059669" stroke-width="1.6" stroke-dasharray="3 2"/>
  <text x="102" y="94" text-anchor="middle" font-size="8.5" font-weight="800" fill="#0E7490">+3</text>
  <text x="218" y="94" text-anchor="middle" font-size="8.5" font-weight="800" fill="#0E7490">+3</text>
  <text x="334" y="94" text-anchor="middle" font-size="8.5" font-weight="800" fill="#059669">+3</text>
  <text x="435" y="117" text-anchor="middle" font-size="9" font-weight="800" fill="#059669">Ganjil</text>
</svg>"""


SECTIONS = [
    {
        "num": 1,
        "code": "Bagian 1",
        "short_title": "Operasi Hitung Dasar",
        "title": "Fondasi Kuantitatif & Operasi Hitung Dasar (LO1 & LO6)",
        "accent": "teal",
        "summary": "Alur 6 langkah, 6 kesalahan umum, urutan operasi (KaBaTaKu), pecahan–desimal–persen, akar & pangkat.",
        "mini_quiz_ids": ["K1-01", "K1-03"],
        "slides": [
            {
                "sub_badge": "BAGIAN 1 · FONDASI & ALUR KERJA (LO6)",
                "title": "Prinsip Utama, Alur 6 Langkah & Kesalahan Umum",
                "lead": "Kunci Penalaran Kuantitatif bukan hafalan rumus rumit — melainkan membaca target soal dengan jernih lalu menghitung bertahap.",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">ALUR KERJA 6 LANGKAH</div>
    <ol class="calm-steps">
      <li><span class="cs-n">1</span><div><b>Baca pertanyaan dulu</b> — kunci targetnya (hasil akhir, selisih, total, atau persen).</div></li>
      <li><span class="cs-n">2</span><div><b>Ambil data relevan</b> — catat angka &amp; satuan yang dipakai, abaikan info tambahan.</div></li>
      <li><span class="cs-n">3</span><div><b>Tentukan cara hitung</b> — pilih urutan operasi, konversi bentuk, rasio, atau persamaan.</div></li>
      <li><span class="cs-n">4</span><div><b>Hitung bertahap</b> — tulis langkah antara secara rapi agar tidak salah simpan/koma.</div></li>
      <li><span class="cs-n">5</span><div><b>Cek kewajaran</b> — mesin berkurang → waktu <i>lebih lama</i>; diskon → harga <i>turun</i>.</div></li>
      <li class="is-end"><span class="cs-n">6</span><div><b>Pilih jawaban tepat</b> — pastikan hasil akhir menjawab persis pertanyaan soal.</div></li>
    </ol>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">PRINSIP UTAMA</div>
    <blockquote class="hero-quote">“Pahami <b>pertanyaan dulu</b>, ambil <b>data relevan</b>, tentukan <b>operasi tepat</b>, lalu <b>hitung teliti</b>.”</blockquote>
    <div class="m-kicker" style="margin-top:4px">6 KESALAHAN UMUM YANG PERLU DIHINDARI</div>
    <ul class="warn-list">
      <li><b>Salah baca target</b> — ditanya <i>selisih / harga akhir</i>, malah menjawab total / diskonnya.</li>
      <li><b>Salah ambil angka</b> — tertukar data baris atau kelompok di soal cerita &amp; tabel.</li>
      <li><b>Salah urutan operasi</b> — mengerjakan <code>+/−</code> sebelum <code>×/÷</code> atau lupa kurung.</li>
      <li><b>Salah basis persen</b> — lupa memastikan <i>“persen dari apa?”</i> (awal vs sisa).</li>
      <li><b>Salah baca tabel</b> — keliru menyelaraskan nama baris dengan kolom angkanya.</li>
      <li><b>Berhenti di tengah</b> — baru dapat nilai 1 bagian / subtotal, langsung pilih pengecoh.</li>
    </ul>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 1 · OPERASI HITUNG (LO1)",
                "title": "Urutan Operasi (KaBaTaKu) & Konversi Bilangan",
                "lead": "Ikuti prioritas operasi dari kiri ke kanan, lalu samakan bentuk bilangan ke pecahan atau desimal sebelum dihitung.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. PRIORITAS OPERASI HITUNG</div>
    {svg_urutan_operasi()}
    <div class="m-kicker" style="margin-top:4px">2. KONVERSI CEPAT PECAHAN · DESIMAL · PERSEN</div>
    <div class="cmp-tbl-wrap">
      <table class="cmp-tbl conv-tbl">
        <thead><tr><th>Pecahan</th><th>Desimal</th><th>Persen</th><th>Pecahan</th><th>Desimal</th><th>Persen</th></tr></thead>
        <tbody>
          <tr><td><b><span class="frac"><span class="fn">1</span><span class="fd">2</span></span></b></td><td>0,5</td><td>50%</td><td><b><span class="frac"><span class="fn">1</span><span class="fd">5</span></span></b></td><td>0,2</td><td>20%</td></tr>
          <tr><td><b><span class="frac"><span class="fn">1</span><span class="fd">4</span></span></b></td><td>0,25</td><td>25%</td><td><b><span class="frac"><span class="fn">2</span><span class="fd">5</span></span></b></td><td>0,4</td><td>40%</td></tr>
          <tr><td><b><span class="frac"><span class="fn">3</span><span class="fd">4</span></span></b></td><td>0,75</td><td>75%</td><td><b><span class="frac"><span class="fn">3</span><span class="fd">5</span></span></b></td><td>0,6</td><td>60%</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">3. CONTOH PENGERJAAN BERTAHAP</div>
    <div class="work-card">
      <div class="wc-head">A. Urutan Operasi, Akar &amp; Pangkat</div>
      <div class="wc-q">Hitung <code>50 − 12 × 3 + √64 ÷ 2</code></div>
      <div class="wc-line"><span class="tag-ok">✓ Benar</span> <code>√64 = 8</code> · <code>12×3 = 36</code> · <code>8÷2 = 4</code> → <code>50 − 36 + 4 = <b>18</b></code></div>
      <div class="wc-line"><span class="tag-no">✗ Salah</span> Dihitung urut dari kiri <code>(50−12)×3 = 114</code> (melanggar prioritas).</div>
    </div>

    <div class="work-card">
      <div class="wc-head">B. Pembagian Desimal, Persen &amp; Perbandingan</div>
      <div class="wc-line"><b>Bagi desimal:</b> Geser koma sama banyak → <code>1,8 ÷ 0,06 = 180 ÷ 6 = <b>30</b></code>.</div>
      <div class="wc-line"><b>Persen cepat:</b> Ubah ke pecahan → <code>25% × 40 = ¼ × 40 = <b>10</b></code>.</div>
      <div class="wc-line"><b>Bandingkan:</b> Ubah ke desimal → <code>0,62</code> | <code><span class="frac"><span class="fn">5</span><span class="fd">8</span></span> = 0,625</code> | <code>60% = 0,60</code> → terbesar <b><span class="frac"><span class="fn">5</span><span class="fd">8</span></span></b>.</div>
    </div>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 2,
        "code": "Bagian 2",
        "short_title": "Rasio & Persentase",
        "title": "Rasio, Perbandingan & Persentase Bertingkat (LO2)",
        "accent": "blue",
        "summary": "Model blok rasio, bedakan senilai vs berbalik nilai, persentase perubahan, dan diskon/persen bertingkat.",
        "mini_quiz_ids": ["K2-01", "K2-03"],
        "slides": [
            {
                "sub_badge": "BAGIAN 2 · RASIO & PERSENTASE (LO2)",
                "title": "Rasio, Senilai vs Berbalik Nilai & Persentase Bertingkat",
                "lead": "Cari nilai 1 bagian untuk rasio, cek arah hubungan untuk perbandingan, dan selalu kunci basis persentase sebelum menghitung.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. RASIO: TEMUKAN NILAI 1 BAGIAN</div>
    {svg_rasio_bar()}
    <div class="m-kicker" style="margin-top:4px">2. SENILAI vs BERBALIK NILAI</div>
    <div class="cmp-tbl-wrap">
      <table class="cmp-tbl">
        <thead><tr><th>Jenis</th><th>Arah</th><th class="hi">Rumus &amp; Contoh Singkat</th></tr></thead>
        <tbody>
          <tr><td><b>Senilai</b></td><td>↑ ikut ↑</td><td class="hi"><code>A₁/B₁ = A₂/B₂</code> · 3 buku = 24rb → 5 buku = <b>40rb</b></td></tr>
          <tr><td><b>Berbalik</b></td><td>↓ justru ↑</td><td class="hi"><code>A₁ × B₁ = A₂ × B₂</code> · 4 orang × 12 hr = 6 orang × <b>8 hr</b></td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">3. PERSENTASE PERUBAHAN &amp; BERTINGKAT</div>
    <div class="work-card">
      <div class="wc-head">A. Persentase Perubahan (Selalu Bagi Nilai Awal)</div>
      <div class="wc-eq">% Perubahan = (Selisih ÷ Nilai Awal) × 100%</div>
      <div class="wc-q">Harga sepatu naik dari <b>Rp200.000</b> menjadi <b>Rp250.000</b>.</div>
      <div class="wc-line"><span class="tag-ok">✓ Benar</span> <code>50.000 ÷ 200.000 × 100% = <b>25%</b></code> (pakai harga awal).</div>
      <div class="wc-line"><span class="tag-no">✗ Salah</span> <code>50.000 ÷ 250.000 = 20%</code> (keliru pakai harga akhir).</div>
    </div>

    <div class="work-card">
      <div class="wc-head">B. Diskon / Persen Bertingkat (Hitung Bertahap!)</div>
      <div class="wc-q">Harga awal <b>Rp100.000</b>, diskon <b>20%</b> lalu tambahan <b>10%</b>.</div>
      <div class="wc-line"><span class="tag-ok">✓ Bertahap</span> <code>100rb − 20rb = 80rb</code> → <code>80rb − (10%×80rb) = <b>Rp72.000</b></code>.</div>
      <div class="wc-line"><span class="tag-no">✗ Dijumlah</span> Menganggap diskon = <code>20%+10% = 30%</code> → Rp70.000.</div>
    </div>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 3,
        "code": "Bagian 3",
        "short_title": "Soal Cerita & Model",
        "title": "Mengubah Soal Cerita ke Model Matematika (LO3)",
        "accent": "indigo",
        "summary": "Ubah narasi menjadi operasi bertahap, persamaan 1 variabel, aritmetika sosial, durasi waktu, dan rata-rata.",
        "mini_quiz_ids": ["K3-03", "K3-06"],
        "slides": [
            {
                "sub_badge": "BAGIAN 3 · PEMODELAN SOAL CERITA (LO3)",
                "title": "4 Model Utama Soal Cerita: Persamaan, Untung, Waktu & Rata-rata",
                "lead": "Terjemahkan narasi menjadi kalimat matematika pendek terlebih dahulu, baru hitung nilainya dan cek kembali ke cerita.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. ALUR PEMODELAN CERITA</div>
    {svg_cerita_model()}
    <div class="work-card">
      <div class="wc-head">Model 1 · Persamaan &amp; Arus Stok</div>
      <div class="wc-line"><b>Persamaan:</b> 2 buku + 1 pena (Rp5rb) = Rp21rb → <code>2x + 5rb = 21rb → <b>x = Rp8.000</b></code>.</div>
      <div class="wc-line"><b>Arus stok:</b> <i>Dipinjam/terjual</i> = <code>−</code> ; <i>dikembalikan/ditambah</i> = <code>+</code>.</div>
    </div>
    <div class="work-card">
      <div class="wc-head">Model 2 · Keuntungan Total (Aritmetika Sosial)</div>
      <div class="wc-line">Beli 12 roti @Rp6.000, jual @Rp8.500 → untung <code>2.500/roti × 12 = <b>Rp30.000</b></code>.</div>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">2. MODEL WAKTU &amp; RATA-RATA</div>
    <div class="work-card">
      <div class="wc-head">Model 3 · Durasi Waktu (60 Menit = 1 Jam)</div>
      <div class="wc-q">Mulai pukul <b>08.40</b>, berlangsung <b>1 jam 35 menit</b>.</div>
      <div class="wc-line"><span class="tag-ok">✓ Konversi</span> <code>08.40 + 1j = 09.40</code> · <code>40 + 35 = 75 mnt = 1j 15m</code> → selesai <b>10.15</b>.</div>
      <div class="wc-line"><span class="tag-no">✗ Salah</span> Dijumlah seperti desimal 100-an (<code>09.75</code> tidak ada).</div>
    </div>

    <div class="work-card">
      <div class="wc-head">Model 4 · Rata-Rata (Cari Data yang Hilang)</div>
      <div class="wc-eq">Jumlah Data = Rata-Rata × Banyak Data</div>
      <div class="wc-q">Rata-rata 4 siswa = <b>80</b>. Tiga nilai: <code>75, 82, 85</code>. Nilai ke-4?</div>
      <div class="wc-line"><span class="tag-ok">✓ Langkah</span> Total = <code>4 × 80 = 320</code> → <code>320 − (75+82+85) = <b>78</b></code>.</div>
    </div>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 4,
        "code": "Bagian 4",
        "short_title": "Data Tabel & Bobot",
        "title": "Membaca Tabel Tanpa Salah Baris & Nilai Berbobot (LO4)",
        "accent": "emerald",
        "summary": "Anatomi tabel tanpa salah baris, 4 operasi data (maks, selisih, total, persen), dan rumus nilai berbobot.",
        "mini_quiz_ids": ["K4-02", "K4-05"],
        "slides": [
            {
                "sub_badge": "BAGIAN 4 · DATA TABEL & NILAI BERBOBOT (LO4)",
                "title": "Strategi Baca Tabel 3 Detik & Rumus Nilai Berbobot",
                "lead": "Kunci akurasi soal tabel adalah memastikan baris & kolom tidak tertukar, serta mengalikan setiap komponen dengan bobotnya masing-masing.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. ANATOMI BACA TABEL</div>
    {svg_tabel_anatomi()}
    <div class="m-kicker" style="margin-top:4px">2. 4 OPERASI STANDAR DATA TABEL</div>
    <ul class="clean-rows">
      <li><b>Maks / Min</b><span>Bandingkan semua baris satu per satu sebelum memilih.</span></li>
      <li><b>Selisih</b><span><code>Nilai besar − Nilai kecil</code> tepat dari 2 baris target.</span></li>
      <li><b>Total</b><span>Pasangkan angka yang membentuk puluhan bulat agar cepat &amp; teliti.</span></li>
      <li><b>Persentase</b><span>Hitung <code>% × nilai baris target</code> (mis. 25% = bagi 4).</span></li>
    </ul>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">3. NILAI BERBOBOT (RATA-RATA TERTIMBANG)</div>
    <div class="work-card">
      <div class="wc-head">Rumus &amp; Contoh Nilai Berbobot</div>
      <div class="wc-eq">Nilai Akhir = (Bobot₁ × Nilai₁) + (Bobot₂ × Nilai₂)</div>
      <div class="wc-q">Bobot <b>70% Praktik</b> + <b>30% Teori</b>. Siswa dapat Praktik = <b>90</b> dan Teori = <b>70</b>.</div>
      <div class="wc-line"><span class="tag-ok">✓ Benar</span> <code>(70% × 90) + (30% × 70) = 63 + 21 = <b>84</b></code>.</div>
      <div class="wc-line"><span class="tag-no">✗ Salah</span> Rata-rata biasa <code>(90+70) ÷ 2 = 80</code> (mengabaikan bobot!).</div>
    </div>
    <div class="calm-note"><b>Cek kewajaran:</b> Nilai akhir selalu berada di antara nilai terendah &amp; tertinggi, dan lebih dekat ke komponen berbobot lebih besar (84 lebih dekat ke 90 daripada 70 ✓).</div>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 5,
        "code": "Bagian 5",
        "short_title": "Pola Bilangan Dasar",
        "title": "Mengenali Pola Bilangan Dasar & Narasi Barisan (LO5)",
        "accent": "amber",
        "summary": "4 tipe pola bilangan (tambah tetap, kali tetap, selang-seling, narasi baris) dan aturan cek konsistensi.",
        "mini_quiz_ids": ["K5-01", "K5-03"],
        "slides": [
            {
                "sub_badge": "BAGIAN 5 · POLA BILANGAN (LO5)",
                "title": "4 Tipe Pola Bilangan & Aturan Cek Konsistensi",
                "lead": "Uji perubahan antarsuku minimal pada 2–3 lompatan berturut-turut — jangan pernah menebak hanya dari satu selisih pertama.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. 3 POLA BARISAN UTAMA</div>
    {svg_pola_bilangan()}
    <div class="calm-note"><b>Urutan cek cepat:</b> (1) Cek selisih <code>+/−</code> → (2) Cek rasio <code>×/÷</code> → (3) Jika naik–turun, pisahkan posisi <b>ganjil (1,3,5,7)</b> dan <b>genap (2,4,6)</b>.</div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">2. POLA BILANGAN DALAM NARASI (SOAL CERITA)</div>
    <div class="work-card">
      <div class="wc-head">Contoh · Barisan Bertahap dengan Target Posisi</div>
      <div class="wc-q">Rak 1 berisi <b>10</b> buku, Rak 2 = <b>13</b>, Rak 3 = <b>16</b>, Rak 4 = <b>19</b>. Berapa buku di <b>Rak ke-6</b>?</div>
      <div class="wc-line"><span class="tag-ok">✓ Cek beda</span> Konsisten bertambah <code>+3</code> tiap rak (10 → 13 → 16 → 19).</div>
      <div class="wc-line"><span class="tag-ok">✓ Lanjutkan</span> Rak 5 = <code>22</code> → <b>Rak 6 = <code>22 + 3 = 25 buku</code></b>.</div>
      <div class="wc-line"><span class="tag-no">✗ Jebakan</span> Menjawab <code>22</code> (terburu-buru berhenti di Rak ke-5!).</div>
    </div>
    <div class="calm-note"><b>Tips ketelitian:</b> Tuliskan nomor urut (ke-1, ke-2, ..., ke-6) di samping angkanya agar tidak kurang atau lebih 1 langkah.</div>
  </div>
</div>
""",
            },
        ],
    },
]
