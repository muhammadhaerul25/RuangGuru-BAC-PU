# -*- coding: utf-8 -*-
"""Data Materi Presentasi Interaktif (Clean Presentation + Interactive Quiz Edition):
Penalaran Induktif — Pertemuan ke-08 (XII SMA | SNBT | Brain Academy by Ruangguru).
Slide materi fokus murni pada penjelasan jernih, ilustrasi SVG, dan bedah contoh konkret;
seluruh fitur interaktif (pilih opsi, timer, pembahasan, skor) berfokus penuh pada 30 soal kuis.
"""
import base64
import pathlib

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
LOGO_PATH = GEN_DIR / "assets" / "ruangguru_logo.png"


def logo_data_uri() -> str:
    b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


DECK_META = {
    "code": "PU · P08",
    "badge": "XII SMA · SNBT · PERTEMUAN 08",
    "brand": "Brain Academy by Ruangguru",
    "subject": "Penalaran Umum",
    "topic": "Penalaran Induktif",
    "title": "Latihan Soal Dasar Penalaran Induktif",
    "subtitle": "Materi Visual Ringkas, Mini Kuis Bertimer & Bank Soal Interaktif",
    "prereq": "Logika Matematika, Ekuivalensi & Ingkaran, Dasar Penalaran Induktif",
    "learning_objective": (
        "Menguasai alur berpikir induktif (LO1–LO8): menarik simpulan paling didukung teks, "
        "menjelaskan fenomena, membedah argumen (asumsi, penguat, pelemah, fakta), "
        "memahami definisi & analogi, serta memilih strategi paling efektif."
    ),
    "total_questions": 30,
    "kuis_breakdown": [
        ("Kuis 1 · Simpulan Teks", "1–6", 6),
        ("Kuis 2 · Fenomena", "1–6", 6),
        ("Kuis 3 · Argumen & Fakta", "1–8", 8),
        ("Kuis 4 · Definisi & Analogi", "1–5", 5),
        ("Kuis 5 · Strategi Efektif", "1–5", 5),
    ],
    "total_stars": 30,
}


def svg_deduktif_vs_induktif() -> str:
    """Ilustrasi visual arah berpikir: Deduktif (Umum->Khusus) vs Induktif (Khusus->Umum)."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 104" class="min-svg" role="img" aria-label="Ilustrasi Arah Berpikir Deduktif vs Induktif">
  <rect x="4" y="4" width="218" height="96" rx="12" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="113" y="21" text-anchor="middle" font-size="10" font-weight="800" fill="#475569">DEDUKTIF · UMUM → KHUSUS</text>
  <polygon points="34,30 192,30 144,64 82,64" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.4"/>
  <text x="113" y="45" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Aturan Umum (Semua...)</text>
  <text x="113" y="59" text-anchor="middle" font-size="9.5" fill="#475569">↓ diterapkan ke</text>
  <rect x="64" y="68" width="98" height="24" rx="7" fill="#0F172A"/>
  <text x="113" y="84" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">Simpulan Pasti</text>

  <rect x="238" y="4" width="218" height="96" rx="12" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.6"/>
  <text x="347" y="21" text-anchor="middle" font-size="10" font-weight="800" fill="#0E7490">INDUKTIF · KHUSUS → UMUM</text>
  <rect x="256" y="68" width="54" height="22" rx="6" fill="#FFFFFF" stroke="#00A8B5" stroke-width="1.3"/>
  <text x="283" y="83" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0E7490">Fakta 1</text>
  <rect x="320" y="68" width="54" height="22" rx="6" fill="#FFFFFF" stroke="#00A8B5" stroke-width="1.3"/>
  <text x="347" y="83" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0E7490">Fakta 2</text>
  <rect x="384" y="68" width="54" height="22" rx="6" fill="#FFFFFF" stroke="#00A8B5" stroke-width="1.3"/>
  <text x="411" y="83" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0E7490">Fakta 3</text>
  <line x1="283" y1="67" x2="322" y2="54" stroke="#00A8B5" stroke-width="1.4"/>
  <line x1="347" y1="67" x2="347" y2="54" stroke="#00A8B5" stroke-width="1.4"/>
  <line x1="411" y1="67" x2="372" y2="54" stroke="#00A8B5" stroke-width="1.4"/>
  <rect x="274" y="29" width="146" height="24" rx="7" fill="#00A8B5"/>
  <text x="347" y="45" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">Simpulan Paling Kuat</text>
</svg>"""


def svg_pola_simpulan() -> str:
    """Ilustrasi visual konkret pola (RB ∨ PK) -> PB dan BU -> ~PB."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 132" class="min-svg" role="img" aria-label="Ilustrasi Pola Simpulan Gabungan">
  <rect x="4" y="8" width="142" height="34" rx="9" fill="#ECFDF5" stroke="#059669" stroke-width="1.6"/>
  <text x="75" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">Ringkasan (RB) ✓</text>

  <rect x="4" y="49" width="142" height="34" rx="9" fill="#ECFDF5" stroke="#059669" stroke-width="1.6"/>
  <text x="75" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">Peta Konsep (PK) ✓</text>

  <rect x="4" y="90" width="142" height="34" rx="9" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5"/>
  <text x="75" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#B91C1C">Baca Ulang (BU) ✗</text>

  <line x1="148" y1="25" x2="212" y2="42" stroke="#059669" stroke-width="1.8"/>
  <line x1="148" y1="66" x2="212" y2="49" stroke="#059669" stroke-width="1.8"/>
  <polygon points="209,40 218,45 209,50" fill="#059669"/>

  <line x1="148" y1="107" x2="212" y2="107" stroke="#DC2626" stroke-width="1.6" stroke-dasharray="4 3"/>
  <polygon points="209,103 218,107 209,111" fill="#DC2626"/>

  <rect x="220" y="18" width="234" height="58" rx="11" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.8"/>
  <text x="337" y="39" text-anchor="middle" font-size="10" font-weight="800" fill="#0E7490">SIMPULAN KUAT: (RB ∨ PK) → PB</text>
  <text x="337" y="57" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Ringkasan atau peta konsep</text>
  <text x="337" y="70" text-anchor="middle" font-size="10.5" fill="#334155">membantu siswa lebih cepat paham</text>

  <rect x="220" y="90" width="234" height="34" rx="9" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="337" y="111" text-anchor="middle" font-size="11" font-weight="600" fill="#64748B">Kecepatan pemahaman tidak berubah (~PB)</text>
</svg>"""


def svg_fenomena_flow() -> str:
    """Diagram minimalis: Kondisi Awal -> Pemicu Teks -> Kondisi Akhir."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 108" class="min-svg" role="img" aria-label="Alur Perubahan Kondisi">
  <rect x="4" y="12" width="128" height="74" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="68" y="34" text-anchor="middle" font-size="10" font-weight="700" fill="#64748B">1 · AWAL</text>
  <text x="68" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">Ruang baca ramai</text>
  <text x="68" y="72" text-anchor="middle" font-size="10.5" fill="#64748B">tiap sore</text>

  <line x1="136" y1="49" x2="158" y2="49" stroke="#94A3B8" stroke-width="1.8"/>
  <polygon points="156,45 164,49 156,53" fill="#94A3B8"/>

  <rect x="166" y="6" width="132" height="86" rx="12" fill="#F0FDFA" stroke="#00A8B5" stroke-width="2"/>
  <text x="232" y="29" text-anchor="middle" font-size="10" font-weight="800" fill="#0E7490">2 · PEMICU TEKS</text>
  <text x="232" y="51" text-anchor="middle" font-size="12" font-weight="800" fill="#0F172A">Tutup lebih awal</text>
  <text x="232" y="69" text-anchor="middle" font-size="10.5" fill="#0E7490">(jadwal dikurangi)</text>

  <line x1="302" y1="49" x2="324" y2="49" stroke="#00A8B5" stroke-width="1.8"/>
  <polygon points="322,45 330,49 322,53" fill="#00A8B5"/>

  <rect x="332" y="12" width="124" height="74" rx="12" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5"/>
  <text x="394" y="34" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626">3 · AKHIR</text>
  <text x="394" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">Pengunjung turun</text>
  <text x="394" y="72" text-anchor="middle" font-size="10.5" fill="#B91C1C">makin sedikit</text>
</svg>"""


def svg_pelemah_alt() -> str:
    """Diagram ringkas Penyebab Alternatif yang menggoyang A -> B."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 116" class="min-svg" role="img" aria-label="Diagram Penyebab Alternatif">
  <rect x="4" y="6" width="168" height="44" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="88" y="24" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">KLAIM PENYEBAB (A)</text>
  <text x="88" y="40" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Papan rekomendasi</text>

  <rect x="4" y="66" width="168" height="44" rx="10" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.8"/>
  <text x="88" y="84" text-anchor="middle" font-size="9.5" font-weight="800" fill="#DC2626">PENYEBAB LAIN (X)</text>
  <text x="88" y="100" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Tugas baca dari guru</text>

  <line x1="176" y1="28" x2="262" y2="52" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4"/>
  <polygon points="258,48 267,54 256,55" fill="#94A3B8"/>

  <line x1="176" y1="88" x2="262" y2="64" stroke="#DC2626" stroke-width="2.1"/>
  <polygon points="256,61 267,62 259,69" fill="#DC2626"/>

  <rect x="272" y="32" width="164" height="52" rx="11" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.8"/>
  <text x="354" y="52" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0E7490">AKIBAT DI TEKS (B)</text>
  <text x="354" y="70" text-anchor="middle" font-size="12" font-weight="800" fill="#0F172A">Peminjaman naik</text>
</svg>"""


def svg_irisan_dan_analogi() -> str:
    """Dua ilustrasi visual berdampingan: Venn Irisan (A ∩ B) + Peta Fungsi Analogi (X ↔ Z ↔ Y)."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 122" class="min-svg" role="img" aria-label="Ilustrasi Irisan Pendapat dan Fungsi Analogi">
  <rect x="2" y="4" width="222" height="114" rx="11" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="113" y="21" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0369A1">IRISAN 2 PENDAPAT (A ∩ B)</text>
  <circle cx="80" cy="63" r="31" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.6"/>
  <circle cx="146" cy="63" r="31" fill="#F0F9FF" stroke="#0284C7" stroke-width="1.6"/>
  <ellipse cx="113" cy="63" rx="12" ry="23" fill="#00A8B5" fill-opacity="0.22"/>
  <text x="64" y="61" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0E7490">Andi</text>
  <text x="64" y="72" text-anchor="middle" font-size="8.2" fill="#475569">Target</text>
  <text x="162" y="61" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0369A1">Bela</text>
  <text x="162" y="72" text-anchor="middle" font-size="8.2" fill="#475569">Cara</text>
  <text x="113" y="66" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0F172A">∩</text>
  <text x="113" y="109" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F172A">Inti: Atur proses belajar sendiri</text>

  <rect x="236" y="4" width="222" height="114" rx="11" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.4"/>
  <text x="347" y="21" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0E7490">ANALOGI · KESAMAAN FUNGSI</text>
  <rect x="245" y="42" width="60" height="36" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <text x="275" y="58" text-anchor="middle" font-size="9" font-weight="700" fill="#0F172A">Perpus</text>
  <text x="275" y="70" text-anchor="middle" font-size="8.2" fill="#64748B">Objek X</text>

  <rect x="317" y="36" width="60" height="48" rx="9" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.8"/>
  <text x="347" y="56" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0E7490">Sumber</text>
  <text x="347" y="70" text-anchor="middle" font-size="8.5" font-weight="700" fill="#0F172A">Fungsi Z</text>

  <rect x="389" y="42" width="60" height="36" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <text x="419" y="58" text-anchor="middle" font-size="9" font-weight="700" fill="#0F172A">Mata Air</text>
  <text x="419" y="70" text-anchor="middle" font-size="8.2" fill="#64748B">Analogi Y</text>

  <line x1="306" y1="60" x2="315" y2="60" stroke="#00A8B5" stroke-width="1.6"/>
  <line x1="378" y1="60" x2="387" y2="60" stroke="#00A8B5" stroke-width="1.6"/>
  <text x="347" y="109" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F172A">Cari fungsinya — bukan harfiah!</text>
</svg>"""


def svg_strategi_min() -> str:
    """Diagram memotong akar masalah (Kasus Diskusi Kelompok)."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 138" class="min-svg" role="img" aria-label="Intervensi Memutus Akar Masalah Diskusi">
  <rect x="6" y="6" width="184" height="34" rx="9" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
  <text x="98" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#047857">✓ Buat pembagian tugas tertulis</text>

  <line x1="74" y1="41" x2="74" y2="62" stroke="#059669" stroke-width="2.2"/>
  <polygon points="69,59 74,67 79,59" fill="#059669"/>

  <rect x="6" y="70" width="136" height="58" rx="11" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.8"/>
  <text x="74" y="92" text-anchor="middle" font-size="9.5" font-weight="800" fill="#DC2626">AKAR MASALAH</text>
  <text x="74" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">Tugas tak jelas</text>

  <line x1="145" y1="99" x2="164" y2="99" stroke="#94A3B8" stroke-width="1.8"/>
  <polygon points="162,95 170,99 162,103" fill="#94A3B8"/>

  <rect x="172" y="70" width="126" height="58" rx="11" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="235" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">GEJALA</text>
  <text x="235" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">Diskusi telat mulai</text>

  <line x1="301" y1="99" x2="320" y2="99" stroke="#94A3B8" stroke-width="1.8"/>
  <polygon points="318,95 326,99 318,103" fill="#94A3B8"/>

  <rect x="328" y="70" width="116" height="58" rx="11" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="386" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">DAMPAK</text>
  <text x="386" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">Waktu habis</text>
</svg>"""


SECTIONS = [
    {
        "num": 1,
        "code": "Bagian 1",
        "short_title": "Fondasi & Simpulan",
        "title": "Fondasi Induktif & Simpulan Didukung Teks",
        "accent": "teal",
        "summary": "Beda Deduktif vs Induktif, prinsip hemat asumsi, 4 jebakan, alur 6 langkah, dan simpulan teks.",
        "mini_quiz_ids": ["K1-01", "K1-03"],
        "slides": [
            {
                "sub_badge": "BAGIAN 1 · PENGANTAR",
                "title": "Apa Bedanya Penalaran Deduktif vs Penalaran Induktif?",
                "lead": "Pahami dulu perbedaan cara berpikir antara Pertemuan 07 (Deduktif) dan Pertemuan 08 (Induktif) sebelum masuk ke latihan soal.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">ILUSTRASI ARAH BERPIKIR &amp; PERBEDAAN INTI</div>
    {svg_deduktif_vs_induktif()}
    <div class="cmp-tbl-wrap">
      <table class="cmp-tbl">
        <thead><tr><th>Aspek</th><th>Deduktif (P07)</th><th class="hi">Induktif (P08)</th></tr></thead>
        <tbody>
          <tr><td><b>Sifat Hasil</b></td><td><b>100% Pasti</b> (Valid/Invalid)</td><td class="hi"><b>Paling Mungkin</b> (Kuat/Lemah)</td></tr>
          <tr><td><b>Alat Uji</b></td><td>Rumus Ponens, Tollens, Silogisme</td><td class="hi">Kedekatan teks &amp; <b>hemat asumsi</b></td></tr>
          <tr><td><b>Perintah Soal</b></td><td><i>“Simpulan pasti benar / sah...”</i></td><td class="hi"><i>“Paling mungkin / didukung / memperkuat...”</i></td></tr>
          <tr><td><b>Jebakan Khas</b></td><td>Balik implikasi (<code>Q → P</code>), rantai putus</td><td class="hi">Kata mutlak (<i>pasti/semua</i>), lompat jauh</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">CONTOH KASUS BERDAMPINGAN</div>
    <div class="ex-duo">
      <div class="ex-card">
        <span class="ex-lbl">Deduktif · Pasti 100%</span>
        <p>“<b>Semua</b> peserta kelas XII wajib ikut tryout. Raka peserta kelas XII.”</p>
        <div class="ex-res">∴ Raka <b>pasti</b> wajib ikut tryout.</div>
      </div>
      <div class="ex-card hi">
        <span class="ex-lbl hi">Induktif · Paling Kuat &amp; Proporsional</span>
        <p>“Setelah tryout rutin berjalan, nilai <b>sebagian besar</b> siswa meningkat.”</p>
        <div class="ex-res hi">∴ Tryout rutin <b>berkaitan</b> dengan kenaikan nilai sebagian besar siswa <small>(bukan “pasti semua lulus”)</small>.</div>
      </div>
    </div>

    <div class="ex-mini-box" style="margin-top:2px">
      <div class="emb-lbl">CONTOH KALIMAT INDUKTIF DI KEHIDUPAN SEHARI-HARI</div>
      <div class="emb-txt">“Dalam 5 laga terakhir, tim basket selalu menang saat pemanasan 15 menit.”</div>
      <div class="emb-row"><span class="tag-ok">✓ Induktif</span> Pemanasan 15 menit <b>kemungkinan membantu</b> kemenangan tim (dari data 5 laga).</div>
      <div class="emb-row"><span class="tag-no">✗ Berlebihan</span> Tim basket <b>pasti menang 100%</b> di semua pertandingan mendatang.</div>
    </div>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 1 · FONDASI & ALUR KERJA",
                "title": "Prinsip Emas, 4 Jebakan & Alur 6 Langkah Induktif",
                "lead": "Jawaban induktif bukan sekadar yang 'terdengar masuk akal' — melainkan yang paling dekat teks dan paling hemat asumsi.",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">PRINSIP EMAS PENALARAN INDUKTIF</div>
    <blockquote class="hero-quote">“Jika dua opsi sama-sama mungkin, pilih yang <b>lebih dekat dengan teks</b> dan <b>paling sedikit menambah asumsi</b>.”</blockquote>
    <div class="m-kicker" style="margin-top:4px">4 JEBAKAN OPSI YANG LANGSUNG DICORET</div>
    <div class="trap-grid">
      <div class="trap-card"><b>Terlalu Luas</b><span>Mengubah <i>sebagian</i> jadi <i>semua / seluruh</i>.</span><div class="trap-ex">✗ Teks “beberapa siswa” → opsi “<b>semua</b> siswa”.</div></div>
      <div class="trap-card"><b>Terlalu Mutlak</b><span>Kata <i>pasti / selalu / satu-satunya</i> tanpa bukti.</span><div class="trap-ex">✗ “Sesi refleksi <b>satu-satunya</b> cara belajar.”</div></div>
      <div class="trap-card"><b>Balik Arah</b><span>Menukar sebab-akibat atau berlawanan teks.</span><div class="trap-ex">✗ Kelas A unggul → opsi “Kelas B lebih luang”.</div></div>
      <div class="trap-card"><b>Lompat Jauh</b><span>Mengklaim dampak yang belum ada datanya.</span><div class="trap-ex">✗ Rajin menyiram → opsi “<b>hasil panen</b> naik”.</div></div>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">ALUR KERJA 6 LANGKAH</div>
    <ol class="flow-list">
      <li><span class="fl-n">1</span><div><b>Baca Perintah</b> &mdash; Cek jenis soal (simpulan, fenomena, asumsi, penguat/pelemah, definisi, strategi).</div></li>
      <li><span class="fl-n">2</span><div><b>Ambil Info Utama</b> &mdash; Fokus pada kalimat penentu (kondisi awal, perubahan, atau klaim).</div></li>
      <li><span class="fl-n">3</span><div><b>Buat Singkatan</b> &mdash; Ringkas peristiwa jadi 2–3 huruf (mis. <code>LM</code> = lokakarya mural, <code>PM</code> = pengunjung naik).</div></li>
      <li><span class="fl-n">4</span><div><b>Petakan Hubungan</b> &mdash; Tulis pola panah: <code>A → B</code>, <code>Alasan + Asumsi → Klaim</code>, atau <code>Akar → Dampak</code>.</div></li>
      <li><span class="fl-n">5</span><div><b>Uji Opsi A–E</b> &mdash; Coret opsi terlalu luas, mutlak, terbalik, atau menambah asumsi luar teks.</div></li>
      <li class="is-final"><span class="fl-n">6</span><div><b>Pilih Paling Kuat</b> &mdash; Ambil opsi yang paling dekat teks, proporsional, &amp; hemat asumsi.</div></li>
    </ol>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 1 · SIMPULAN TEKS (LO1)",
                "title": "Menarik Simpulan Paling Didukung Teks",
                "lead": "Petakan pemicu mana yang berhasil dan mana yang gagal, lalu jaga batas data serta cakupan kata 'beberapa/sebagian'.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. ILUSTRASI POLA GABUNGAN (A ∨ B) → C</div>
    {svg_pola_simpulan()}
    <ul class="clean-list" style="margin-top:4px">
      <li><b>Gabungkan pemicu berhasil:</b> <code>RB → PB</code> dan <code>PK → PB</code> menghasilkan <code>(RB ∨ PK) → PB</code>.</li>
      <li><b>Tolak generalisasi:</b> Karena <code>BU → ~PB</code>, kita dilarang menyimpulkan <i>"semua cara belajar pasti mempercepat pemahaman"</i>.</li>
    </ul>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">2. CONTOH BEDAH BATAS DATA TEKS</div>
    <div class="mini-stem"><b>Teks:</b> Setelah latihan sore ditambah, <b>beberapa siswa</b> lebih cepat mengerjakan soal. <b>Belum ada data</b> peringkat sekolah naik.</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>✓ Paling Kuat</b><span>Beberapa siswa lebih cepat mengerjakan soal setelah latihan ditambah. <small>(Tepat cakupan &amp; dekat teks)</small></span></div>
      <div class="rule-row no"><b>✗ Terlalu Luas</b><span><i>“Semua siswa cepat mengerjakan soal.”</i> <small>(Melebar dari kata 'beberapa')</small></span></div>
      <div class="rule-row no"><b>✗ Lompat Jauh</b><span><i>“Latihan sore pasti menaikkan peringkat sekolah.”</i> <small>(Melanggar 'belum ada data')</small></span></div>
      <div class="rule-row no"><b>✗ Asumsi Baru</b><span><i>“Siswa yang absen tidak pernah bisa mengerjakan soal.”</i> <small>(Tidak dibahas teks)</small></span></div>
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
        "short_title": "Perbedaan & Fenomena",
        "title": "Menjelaskan Perbedaan Kondisi dan Fenomena (LO2)",
        "accent": "blue",
        "summary": "Menghubungkan kondisi awal, faktor pemicu di teks, indikator bertahap, dan perbedaan 2 kelompok.",
        "mini_quiz_ids": ["K2-01", "K2-02"],
        "slides": [
            {
                "sub_badge": "BAGIAN 2 · FENOMENA (LO2)",
                "title": "Cari Penyebab Paling Dekat & Searah dengan Teks",
                "lead": "Untuk menjelaskan perubahan kondisi, perbedaan 2 kelompok, atau jejak indikator, kunci fakta pemicu yang tertulis di teks!",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. PETA PERUBAHAN KONDISI (AWAL → PEMICU → AKHIR)</div>
    {svg_fenomena_flow()}
    <div class="ex-mini-box">
      <div class="emb-lbl">2. CONTOH GABUNGAN INDIKATOR (JEJAK PETUNJUK)</div>
      <div class="emb-txt">Teks: <i>Siswa biasanya tepat waktu, minggu ini telat + bawa alat musik, dan sekolah sedang ada latihan pentas seni pagi.</i></div>
      <div class="emb-row"><span class="tag-ok">✓ Dekat Teks</span> Siswa terlambat karena ikut latihan pentas seni.</div>
      <div class="emb-row"><span class="tag-no">✗ Lompat Sikap</span> Siswa tidak lagi peduli aturan sekolah.</div>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">3. CONTOH PERBANDINGAN 2 KELOMPOK</div>
    <div class="cmp-tbl-wrap">
      <table class="cmp-tbl">
        <thead><tr><th>Kelompok</th><th>Perlakuan di Teks</th><th>Hasil 1 Bulan</th></tr></thead>
        <tbody>
          <tr><td><b>Kelas A</b></td><td class="hi">Bacaan <b>sesuai minat</b></td><td class="hi"><b>Lebih banyak selesai</b></td></tr>
          <tr><td><b>Kelas B</b></td><td>Bacaan seragam semua</td><td>Lebih sedikit selesai</td></tr>
        </tbody>
      </table>
    </div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>✓ Searah</b><span>Kelas A mendapat bacaan yang lebih sesuai minatnya (<code>BM → SB</code>).</span></div>
      <div class="rule-row no"><b>✗ Terbalik</b><span><i>“Kelas B punya lebih banyak waktu luang”</i> — seharusnya bikin B unggul, bukan A!</span></div>
      <div class="rule-row no"><b>✗ Luar Teks</b><span><i>“Guru Kelas B tidak pernah memeriksa”</i> — menambah asumsi tak tertulis.</span></div>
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
        "short_title": "Argumen & Asumsi",
        "title": "Struktur Argumen & Menemukan Asumsi Dasar (LO3)",
        "accent": "indigo",
        "summary": "Membedakan Alasan vs Klaim serta menguji jembatan Asumsi dengan teknik Uji Negasi.",
        "mini_quiz_ids": ["K3-01", "K3-02"],
        "slides": [
            {
                "sub_badge": "BAGIAN 3 · ASUMSI (LO3)",
                "title": "Jembatan Asumsi: Alasan + Asumsi → Klaim",
                "lead": "Asumsi adalah penghubung tak tertulis yang WAJIB dianggap benar agar alasan dalam teks dapat menopang klaim pembicara.",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">CONTOH 1 · BEDAH STRUKTUR ARGUMEN</div>
    <div class="rule-stack">
      <div class="rule-row info"><b>Alasan (Bukti)</b><span>Setelah diskusi singkat, anggota lebih mudah menjelaskan alasan jawabannya (<code>DS → MJ</code>).</span></div>
      <div class="rule-row ok"><b>Klaim (Simpulan)</b><span>Diskusi singkat dapat meningkatkan pemahaman anggota (<code>P</code>).</span></div>
      <div class="rule-row warn"><b>Asumsi Wajib</b><span><b>Kemampuan menjelaskan alasan jawaban menunjukkan pemahaman yang lebih baik</b> (jembatan <code>MJ → P</code>).</span></div>
    </div>
    <div class="tip-line"><b>Trik Uji Negasi:</b> Coba <b>ingkari</b> opsi asumsi. Jika argumen pembicara langsung <b>runtuh/tidak masuk akal</b>, berarti itulah asumsi yang paling mendasari!</div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">CONTOH 2 · PENERAPAN UJI NEGASI (KASUS BOTOL MINUM)</div>
    <div class="mini-stem"><b>Argumen OSIS:</b> Siswa membawa botol minum sendiri (<code>Alasan</code>) → sampah plastik sekolah berkurang (<code>Klaim</code>).</div>
    <div class="ex-duo">
      <div class="ex-card hi">
        <span class="ex-lbl hi">Asumsi Normal ✓</span>
        <p>“Botol minum sendiri bisa dipakai <b>berulang kali</b>.”</p>
        <div class="ex-res hi">→ Klaim <b>berdiri kuat</b> (menggantikan plastik sekali pakai).</div>
      </div>
      <div class="ex-card no">
        <span class="ex-lbl no">Diingkari (Uji Negasi) ✗</span>
        <p>“Botol minum sendiri <b>hanya sekali pakai</b> lalu dibuang.”</p>
        <div class="ex-res no">→ Klaim <b>langsung runtuh!</b> Terbukti asumsi ini wajib ada.</div>
      </div>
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
        "short_title": "Penguat, Pelemah & Fakta",
        "title": "Penguat, Pelemah & Menilai Fakta terhadap Klaim (LO3 & LO4)",
        "accent": "purple",
        "summary": "Bukti pembanding (~A → ~B), senjata penyebab alternatif, dan klasifikasi fakta vs klaim.",
        "mini_quiz_ids": ["K3-03", "K3-05", "K3-07"],
        "slides": [
            {
                "sub_badge": "BAGIAN 4 · EVALUASI ARGUMEN (LO3 & LO4)",
                "title": "Memperkuat, Memperlemah & Menguji Fakta",
                "lead": "Kenali 2 cara memperkuat, senjata penyebab alternatif untuk memperlemah, dan 3 status penilaian fakta terhadap klaim.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. POLA PENGUAT &amp; PELEMAH (KLAIM A → B)</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>Penguat ↑</b><span>Bukti sejalan waktu atau kelompok kontrol (<code>~A → ~B</code>).<br><small>Cth: Peserta yang <b>tidak</b> peregangan lebih sering kesulitan gerak awal.</small></span></div>
      <div class="rule-row no"><b>Pelemah ↓</b><span>Hadirkan <b>Penyebab Alternatif (X)</b> di waktu bersamaan (lihat diagram).</span></div>
    </div>
    {svg_pelemah_alt()}
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">2. CONTOH MENILAI FAKTA TERHADAP KLAIM (LO4)</div>
    <div class="mini-stem"><b>Klaim:</b> “Program bank sampah membuat siswa lebih peduli kebersihan.”</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>Memperkuat ✓</b><span>Siswa mulai aktif memilah botol plastik &amp; menegur yang membuang sampah sembarangan.</span></div>
      <div class="rule-row no"><b>Memperlemah ✗</b><span>Sampah di kelas tetap berserakan dan tempat sampah terpilah sering salah isi.</span></div>
      <div class="rule-row info"><b>Tak Relevan ○</b><span>Ruang bank sampah baru saja dicat ulang warna biru minggu lalu.</span></div>
    </div>
    <div class="tip-line"><b>Waspada opsi ekstrem:</b> Satu fakta lapangan <b>tidak pernah</b> <i>“membuktikan semua warga ikut...”</i> atau <i>“semua pengunjung tersesat”</i>.</div>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 5,
        "code": "Bagian 5",
        "short_title": "Definisi, Irisan & Analogi",
        "title": "Memecah Definisi, Irisan Pendapat & Analogi (LO5)",
        "accent": "emerald",
        "summary": "Mengecek kelengkapan unsur definisi, menangkap irisan A ∩ B, dan kesamaan fungsi analogi.",
        "mini_quiz_ids": ["K4-01", "K4-04"],
        "slides": [
            {
                "sub_badge": "BAGIAN 5 · KONSEP & ANALOGI (LO5)",
                "title": "Definisi Utuh, Irisan Pendapat & Kesamaan Fungsi",
                "lead": "Pecah definisi jadi unsur wajib, tangkap irisan dua pendapat lewat Venn, dan maknai analogi berdasarkan kesamaan fungsinya.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. ILUSTRASI IRISAN PENDAPAT &amp; FUNGSI ANALOGI</div>
    {svg_irisan_dan_analogi()}
    <div class="ex-mini-box">
      <div class="emb-lbl">CONTOH ANALOGI: LATIHAN DASAR = “PONDASI BANGUNAN”</div>
      <div class="emb-row"><span class="tag-ok">✓ Tepat Fungsi</span> Latihan dasar berfungsi sebagai dasar bagi kemampuan atlet.</div>
      <div class="emb-row"><span class="tag-no">✗ Harfiah/Mutlak</span> “Bangunan dibuat atlet” atau “Semua atlet latihan dasar <b>pasti juara</b>”.</div>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">2. CONTOH PECAH UNSUR DEFINISI (KB = MW ∧ RB ∧ TJ)</div>
    <div class="mini-stem"><b>Definisi:</b> Kedisiplinan belajar = <b>mengatur waktu (MW)</b> + <b>ikuti rencana (RB)</b> + <b>selesai tugas tepat jadwal (TJ)</b>.</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>✓ Lengkap</b><span><b>Sinta</b> membuat jadwal belajar dan mengerjakan tugas sesuai waktunya. <small>(Memenuhi semua unsur inti)</small></span></div>
      <div class="rule-row no"><b>✗ Kurang TJ</b><span><b>Deni</b> rajin membaca buku, tetapi jarang menyelesaikan tugas sekolah.</span></div>
      <div class="rule-row no"><b>✗ Tanpa RB</b><span><b>Lala</b> belajar lama setiap malam tanpa menentukan target belajar.</span></div>
      <div class="rule-row no"><b>✗ Tak Mandiri</b><span><b>Bima</b> mengerjakan tugas hanya jika diingatkan teman sekelas.</span></div>
    </div>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 6,
        "code": "Bagian 6",
        "short_title": "Strategi Efektif",
        "title": "Memilih Strategi atau Tindakan Paling Efektif (LO6)",
        "accent": "amber",
        "summary": "Memutus akar masalah langsung, mematuhi kendala soal, dan menolak solusi ekstrem.",
        "mini_quiz_ids": ["K5-01", "K5-02"],
        "slides": [
            {
                "sub_badge": "BAGIAN 6 · STRATEGI (LO6)",
                "title": "Potong Akar Masalah & Patuhi Kendala Soal",
                "lead": "Strategi terbaik menyelesaikan penyebab utama secara langsung tanpa melanggar batasan/kendala yang diminta soal.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">1. ILUSTRASI MEMOTONG AKAR MASALAH (KASUS DISKUSI)</div>
    {svg_strategi_min()}
    <ul class="clean-list" style="margin-top:4px">
      <li><b>Sasar akar:</b> Buat pembagian tugas tertulis — bukan sekadar menambal gejala (tambah durasi).</li>
      <li><b>Patuh kendala:</b> Cek syarat tegas soal (mis. <i>“tanpa memaksa”</i> atau <i>“tanpa potong istirahat”</i>).</li>
      <li><b>Proporsional:</b> Tolak solusi ekstrem (hapus semua soal sulit, tutup kantin, beri hukuman).</li>
    </ul>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">2. CONTOH BEDAH KASUS DENGAN SYARAT (BEL KANTIN)</div>
    <div class="mini-stem"><b>Masalah:</b> Siswa telat masuk karena tak dengar bel di kantin ramai. <b>Syarat:</b> Tanpa memperpendek istirahat.</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>✓ Efektif</b><span>Menambah pengeras suara di area kantin &amp; koridor. <small>(Potong akar + patuh syarat)</small></span></div>
      <div class="rule-row no"><b>✗ Langgar Syarat</b><span>Memperpendek waktu istirahat agar siswa cepat kembali.</span></div>
      <div class="rule-row no"><b>✗ Tambal Gejala</b><span>Meminta guru menunggu lebih lama sebelum mengajar.</span></div>
      <div class="rule-row no"><b>✗ Ekstrem</b><span>Menutup kantin sekolah selama jam istirahat berlangsung.</span></div>
    </div>
  </div>
</div>
""",
            },
        ],
    },
]
