# -*- coding: utf-8 -*-
"""Data Materi Presentasi Interaktif: Penalaran Deduktif (Pertemuan ke-07).
Sumber: Panduan Mengajar & Bank Aktivitas Siswa — Brain Academy by Ruangguru.
"""
import base64
import pathlib

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
LOGO_PATH = GEN_DIR / "assets" / "ruangguru_logo.png"


def logo_data_uri() -> str:
    b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


DECK_META = {
    "code": "PU · P07",
    "badge": "XII SMA · SNBT · PERTEMUAN KE-07",
    "brand": "Brain Academy by Ruangguru",
    "subject": "Penalaran Umum",
    "topic": "Penalaran Deduktif",
    "title": "Latihan Soal Dasar Penalaran Deduktif",
    "subtitle": "Slide Materi Interaktif, Mini Kuis Bertimer & Pembahasan Bank Soal",
    "prereq": "Pengenalan Subtes Penalaran Umum",
    "learning_objective": (
        "Setelah mempelajari materi ini, siswa mampu memahami kaidah dasar logika deduktif, "
        "mengenali jebakan penalaran (logical fallacy), dan menyelesaikan soal-soal dasar "
        "penalaran deduktif SNBT secara tepat."
    ),
    "total_questions": 35,
    "kuis1_count": 25,
    "kuis2_count": 10,
    "total_stars": 45,
}


def svg_venn_universal() -> str:
    """Diagram Venn Kuantor Universal: Paus ⊂ Mamalia ⊂ Menyusui Anaknya."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 215" class="mat-svg" role="img" aria-label="Diagram Venn Kuantor Universal">
  <rect x="2" y="2" width="416" height="211" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
  <ellipse cx="210" cy="112" rx="178" ry="86" fill="#F0FDFA" stroke="#00A8B5" stroke-width="2.2"/>
  <text x="210" y="45" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0E7490">Menyusui Anaknya (Q)</text>
  <ellipse cx="210" cy="126" rx="124" ry="58" fill="#E0F2FE" stroke="#0284C7" stroke-width="2.2"/>
  <text x="210" y="88" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0369A1">Hewan Mamalia (P)</text>
  <ellipse cx="210" cy="142" rx="68" ry="29" fill="#00A8B5" stroke="#0E7490" stroke-width="2"/>
  <text x="210" y="147" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">Paus (R)</text>
</svg>"""


def svg_venn_particular() -> str:
    """Diagram Venn Kuantor Partikular: Irisan Atlet ∩ Mahasiswa masuk Wajib Jaga Kebugaran."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 220" class="mat-svg" role="img" aria-label="Diagram Venn Kuantor Partikular">
  <rect x="2" y="2" width="436" height="216" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
  <ellipse cx="165" cy="115" rx="136" ry="86" fill="#ECFDF5" stroke="#059669" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="165" y="51" text-anchor="middle" font-size="11.5" font-weight="800" fill="#047857">Wajib Jaga Kebugaran</text>
  <circle cx="168" cy="124" r="62" fill="#CCFBF1" fill-opacity="0.72" stroke="#00A8B5" stroke-width="2.2"/>
  <text x="135" y="128" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0E7490">Atlet</text>
  <circle cx="272" cy="124" r="68" fill="#E0F2FE" fill-opacity="0.65" stroke="#0284C7" stroke-width="2.2"/>
  <text x="305" y="120" text-anchor="middle" font-size="12" font-weight="800" fill="#0369A1">Mahasiswa</text>
  <text x="305" y="136" text-anchor="middle" font-size="11" font-weight="600" fill="#0369A1">Univ. Negeri</text>
  <ellipse cx="217" cy="124" rx="16" ry="38" fill="#00A8B5" fill-opacity="0.35"/>
  <circle cx="217" cy="124" r="5" fill="#0F172A"/>
  <line x1="217" y1="129" x2="217" y2="196" stroke="#0F172A" stroke-width="1.5" stroke-dasharray="3 2"/>
  <rect x="108" y="188" width="224" height="22" rx="6" fill="#0F172A"/>
  <text x="220" y="203" text-anchor="middle" font-size="10.8" font-weight="700" fill="#FFFFFF">Irisan: Pasti Wajib Jaga Kebugaran ✓</text>
</svg>"""


def svg_venn_undistributed() -> str:
    """Diagram Venn Jebakan Undistributed Middle: 2 kemungkinan posisi irisan."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 205" class="mat-svg" role="img" aria-label="Dua Kemungkinan Diagram Venn Undistributed Middle">
  <rect x="2" y="2" width="230" height="201" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="117" y="22" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">Kemungkinan 1 (Tidak Kena)</text>
  <ellipse cx="117" cy="108" rx="92" ry="62" fill="#F8FAFC" stroke="#64748B" stroke-width="1.8"/>
  <text x="117" y="61" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">Pemakan Sayuran</text>
  <circle cx="78" cy="116" r="34" fill="#CCFBF1" stroke="#00A8B5" stroke-width="2"/>
  <text x="78" y="120" text-anchor="middle" font-size="11" font-weight="800" fill="#0E7490">Kelinci</text>
  <circle cx="164" cy="116" r="32" fill="#FEE2E2" fill-opacity="0.85" stroke="#DC2626" stroke-width="2"/>
  <text x="164" y="113" text-anchor="middle" font-size="10" font-weight="800" fill="#B91C1C">Berekor</text>
  <text x="164" y="126" text-anchor="middle" font-size="10" font-weight="800" fill="#B91C1C">Panjang</text>
  <text x="117" y="190" text-anchor="middle" font-size="10.5" font-weight="700" fill="#DC2626">Irisan di luar kelinci (mis. sapi)</text>

  <rect x="248" y="2" width="230" height="201" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="363" y="22" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">Kemungkinan 2 (Mengenai)</text>
  <ellipse cx="363" cy="108" rx="92" ry="62" fill="#F8FAFC" stroke="#64748B" stroke-width="1.8"/>
  <text x="363" y="61" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">Pemakan Sayuran</text>
  <circle cx="338" cy="116" r="34" fill="#CCFBF1" stroke="#00A8B5" stroke-width="2"/>
  <text x="330" y="120" text-anchor="middle" font-size="11" font-weight="800" fill="#0E7490">Kelinci</text>
  <circle cx="390" cy="116" r="32" fill="#FEE2E2" fill-opacity="0.7" stroke="#DC2626" stroke-width="2"/>
  <text x="396" y="113" text-anchor="middle" font-size="10" font-weight="800" fill="#B91C1C">Berekor</text>
  <text x="396" y="126" text-anchor="middle" font-size="10" font-weight="800" fill="#B91C1C">Panjang</text>
  <text x="363" y="190" text-anchor="middle" font-size="10.5" font-weight="700" fill="#D97706">Posisi mengambang → Tidak Pasti!</text>
</svg>"""


SECTIONS = [
    {
        "num": 1,
        "code": "Bagian 1",
        "short_title": "Pernyataan & Negasi",
        "title": "Fondasi Dasar: Pernyataan, Nilai Kebenaran, dan Negasi",
        "accent": "teal",
        "summary": "Membedakan pernyataan (proposisi) vs bukan pernyataan, serta kaidah negasi menyeluruh.",
        "mini_quiz_ids": ["K1-07", "K1-10"],
        "slides": [
            {
                "sub_badge": "BAGIAN 1 · POIN A & B",
                "title": "Fondasi Dasar: Pernyataan, Nilai Kebenaran, dan Negasi",
                "lead": "Logika deduktif selalu dimulai dari pernyataan tertutup yang memiliki satu nilai kebenaran pasti: Benar (B) atau Salah (S).",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">POIN A</span><h3>Apa itu Pernyataan (Proposisi)?</h3></div>
    <p class="mat-p">Pernyataan adalah <b>kalimat tertutup</b> yang hanya memiliki <b>satu nilai kebenaran</b>: pasti <b>Benar saja</b> atau pasti <b>Salah saja</b>. Kalimat perintah atau kalimat tanya <b>bukanlah pernyataan</b>.</p>
    <div class="ex-list">
      <div class="ex-item ok">
        <span class="ex-tag ok">Pernyataan ✓</span>
        <div>"Jakarta adalah ibu kota Indonesia." <span class="ex-note">(Bernilai Benar)</span></div>
      </div>
      <div class="ex-item no">
        <span class="ex-tag no">Bukan Pernyataan ✗</span>
        <div>"Apakah kamu sudah makan?" <span class="ex-note">(Kalimat tanya)</span></div>
      </div>
    </div>
  </div>

  <div class="mat-card acc-blue">
    <div class="mat-card-head"><span class="mat-pill blue">POIN B</span><h3>Negasi (Ingkaran / <span class="sym">¬</span>)</h3></div>
    <p class="mat-p">Negasi adalah <b>pengingkaran</b> terhadap suatu pernyataan. Jika pernyataan awal bernilai <b>Benar</b>, maka negasinya bernilai <b>Salah</b>, dan sebaliknya.</p>
    <div class="formula-row">
      <div class="f-chip"><b>p</b> : "Hari ini listrik padam."</div>
      <div class="f-arrow">→</div>
      <div class="f-chip teal"><b>¬p</b> : "Hari ini listrik <u>tidak</u> padam."</div>
    </div>
    <div class="hl-box warn">
      <div class="hl-title">⚠ ATURAN PENTING NEGASI</div>
      <p><b>Negasi harus mencakup seluruh kemungkinan lain yang tersisa!</b></p>
      <div class="ex-mini-grid">
        <div class="ex-mini no"><b>✗ Salah:</b> Negasi "Mobil berwarna merah" → "Mobil berwarna biru."</div>
        <div class="ex-mini ok"><b>✓ Benar:</b> Negasi "Mobil berwarna merah" → "Mobil <u>bukan</u> berwarna merah." <small>(bisa kuning, hitam, perak, dll.)</small></div>
      </div>
    </div>
  </div>
</div>
<div class="takeaway-strip">
  <span class="tk-badge">INTI YANG WAJIB DIINGAT</span>
  <span>Mengubah kata <b>"Bukan Hitam"</b> menjadi <b>"Putih"</b> adalah jebakan <i>dikotomi palsu</i> — selalu gunakan pengingkaran umum <b>"tidak / bukan ..."</b>.</span>
</div>
""",
            }
        ],
    },
    {
        "num": 2,
        "code": "Bagian 2",
        "short_title": "Konjungsi & Disjungsi",
        "title": "Kata Hubung Logika: Konjungsi dan Disjungsi",
        "accent": "blue",
        "summary": "Memahami syarat kebenaran kata hubung 'Dan' (∧) dan 'Atau' inklusif (∨).",
        "mini_quiz_ids": ["K1-01", "K1-04"],
        "slides": [
            {
                "sub_badge": "BAGIAN 2 · POIN A",
                "title": "Konjungsi (\"Dan\" / ∧)",
                "lead": "Konjungsi menggabungkan dua atau lebih kondisi yang WAJIB dipenuhi semuanya agar kalimat bernilai Benar.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">DEFINISI &amp; SYARAT</span><h3>Konjungsi: P <span class="sym">∧</span> Q</h3></div>
    <p class="mat-p">Pernyataan konjungsi <b>HANYA bernilai Benar</b> jika <b>semua komponen</b> di dalamnya bernilai Benar. Jika ada <b>satu saja</b> yang dilanggar atau salah, maka seluruh kalimat menjadi <b>Salah</b>.</p>
    <div class="hl-box teal">
      <div class="hl-title">★ CONTOH KASUS</div>
      <p class="quote-line">Ibu berkata: "Ibu membeli komputer <b>dan</b> printer."</p>
      <div class="ex-list">
        <div class="ex-item ok"><span class="ex-tag ok">Benar ✓</span><div>Ibu membeli komputer <b>dan</b> membeli printer.</div></div>
        <div class="ex-item no"><span class="ex-tag no">Salah ✗</span><div>Ibu hanya membeli komputer, tetapi lupa membeli printer.</div></div>
      </div>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">TABEL KEBENARAN INTERAKTIF</span><h3>Pola Nilai Konjungsi (P ∧ Q)</h3></div>
    <div class="tt-sim" data-op="and">
      <div class="tt-sim-bar">
        <span>Uji Cepat:</span>
        <button type="button" class="tt-tog is-t" data-var="p" onclick="toggleTruthVar(this)">P = Benar</button>
        <button type="button" class="tt-tog is-t" data-var="q" onclick="toggleTruthVar(this)">Q = Benar</button>
        <span class="tt-sim-out ok">Hasil: BENAR</span>
      </div>
      <div class="tt-wrap">
        <table class="tt-table">
          <thead><tr><th>P</th><th>Q</th><th>P ∧ Q ("P dan Q")</th></tr></thead>
          <tbody>
            <tr data-pq="11" class="row-hi-ok is-sim-active" onclick="pickTruthRow(this)"><td><b>Benar</b></td><td><b>Benar</b></td><td><span class="tt-badge ok">BENAR</span></td></tr>
            <tr data-pq="10" onclick="pickTruthRow(this)"><td>Benar</td><td>Salah</td><td><span class="tt-badge no">SALAH</span></td></tr>
            <tr data-pq="01" onclick="pickTruthRow(this)"><td>Salah</td><td>Benar</td><td><span class="tt-badge no">SALAH</span></td></tr>
            <tr data-pq="00" onclick="pickTruthRow(this)"><td>Salah</td><td>Salah</td><td><span class="tt-badge no">SALAH</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="hl-box amber" style="margin-top:8px">
      <div class="hl-title">💡 CARA CEPAT MENGINGAT</div>
      <p><b>Konjungsi ("DAN") = Serba Wajib!</b> Cukup temukan <b>1 komponen salah</b>, maka keseluruhan pernyataan langsung <b>SALAH</b>.</p>
    </div>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 2 · POIN B",
                "title": "Disjungsi (\"Atau\" / ∨)",
                "lead": "Disjungsi memberikan pilihan — bernilai Benar jika MINIMAL SATU komponennya bernilai Benar (bersifat inklusif).",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-blue">
    <div class="mat-card-head"><span class="mat-pill blue">DEFINISI &amp; SIFAT INKLUSIF</span><h3>Disjungsi: P <span class="sym">∨</span> Q</h3></div>
    <p class="mat-p">Pernyataan disjungsi bernilai <b>Benar</b> jika <b>MINIMAL SATU</b> komponennya bernilai Benar. Dalam logika matematika, kata <b>"atau"</b> bersifat <b>inklusif</b> — jika <b>kedua-duanya terpenuhi</b>, kalimat tetap dianggap <b>Benar</b>!</p>
    <div class="hl-box teal">
      <div class="hl-title">★ CONTOH PERATURAN SEKOLAH</div>
      <p class="quote-line">"Siswa wajib membawa kartu pelajar <b>atau</b> surat keterangan."</p>
      <div class="ex-list">
        <div class="ex-item ok"><span class="ex-tag ok">Benar ✓</span><div>Membawa kartu pelajar saja → diizinkan masuk.</div></div>
        <div class="ex-item ok"><span class="ex-tag ok">Benar ✓</span><div>Membawa <b>kedua-duanya</b> → tetap diizinkan masuk!</div></div>
        <div class="ex-item no"><span class="ex-tag no">Salah ✗</span><div>Tidak membawa keduanya → ditolak.</div></div>
      </div>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">TABEL KEBENARAN INTERAKTIF</span><h3>Pola Nilai Disjungsi (P ∨ Q)</h3></div>
    <div class="tt-sim" data-op="or">
      <div class="tt-sim-bar">
        <span>Uji Cepat:</span>
        <button type="button" class="tt-tog is-t" data-var="p" onclick="toggleTruthVar(this)">P = Benar</button>
        <button type="button" class="tt-tog is-t" data-var="q" onclick="toggleTruthVar(this)">Q = Benar</button>
        <span class="tt-sim-out ok">Hasil: BENAR</span>
      </div>
      <div class="tt-wrap">
        <table class="tt-table">
          <thead><tr><th>P</th><th>Q</th><th>P ∨ Q ("P atau Q")</th></tr></thead>
          <tbody>
            <tr data-pq="11" class="row-hi-ok is-sim-active" onclick="pickTruthRow(this)"><td><b>Benar</b></td><td><b>Benar</b></td><td><span class="tt-badge ok">BENAR (Inklusif!)</span></td></tr>
            <tr data-pq="10" onclick="pickTruthRow(this)"><td>Benar</td><td>Salah</td><td><span class="tt-badge ok">BENAR</span></td></tr>
            <tr data-pq="01" onclick="pickTruthRow(this)"><td>Salah</td><td>Benar</td><td><span class="tt-badge ok">BENAR</span></td></tr>
            <tr data-pq="00" class="row-hi-no" onclick="pickTruthRow(this)"><td><b>Salah</b></td><td><b>Salah</b></td><td><span class="tt-badge no">SALAH</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="hl-box amber" style="margin-top:8px">
      <div class="hl-title">💡 CARA CEPAT MENGINGAT</div>
      <p><b>Disjungsi ("ATAU") = Minimal Satu Benar!</b> Hanya bernilai <b>SALAH</b> jika <b>semua komponennya SALAH</b>.</p>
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
        "short_title": "Implikasi & Bikondisional",
        "title": "Hubungan Kondisional: Implikasi dan Bikondisional",
        "accent": "indigo",
        "summary": "Analogi 'Janji' pada Implikasi (P → Q) dan kesetaraan dua arah ketat pada Bikondisional (P ↔ Q).",
        "mini_quiz_ids": ["K1-11", "K1-13"],
        "slides": [
            {
                "sub_badge": "BAGIAN 3 · POIN A",
                "title": "Implikasi (\"Jika..., Maka...\" / P → Q)",
                "lead": "Anggaplah implikasi sebagai sebuah 'Janji': hanya dianggap Salah/Ingkar saat syarat terjadi (P Benar) namun akibat dilanggar (Q Salah).",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">ANALOGI JANJI</span><h3>Jika P (Syarat), maka Q (Akibat)</h3></div>
    <p class="quote-line">"Jika Ayah mendapat bonus (<b>P</b>), maka Ayah membelikanmu sepeda baru (<b>Q</b>)."</p>
    <div class="ex-list">
      <div class="ex-item ok"><span class="ex-tag ok">Kasus 1 · B→B</span><div>Ayah dapat bonus (B) dan belikan sepeda (B) → <b>Janji ditepati (Benar)</b>.</div></div>
      <div class="ex-item no"><span class="ex-tag no">Kasus 2 · B→S</span><div>Ayah dapat bonus (B) tetapi <u>tidak</u> belikan sepeda (S) → <b>Janji diingkari (Salah)</b>.</div></div>
      <div class="ex-item info"><span class="ex-tag info">Kasus 3 · S→?</span><div>Ayah <u>tidak</u> dapat bonus (S) → Syarat tidak terjadi, Ayah bebas membelikan atau tidak. <b>Tidak melanggar janji (Benar / hasil tak pasti)</b>.</div></div>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">TABEL KEBENARAN INTERAKTIF</span><h3>Pola Nilai Implikasi (P → Q)</h3></div>
    <div class="tt-sim" data-op="imp">
      <div class="tt-sim-bar">
        <span>Uji Cepat:</span>
        <button type="button" class="tt-tog is-t" data-var="p" onclick="toggleTruthVar(this)">P = Benar</button>
        <button type="button" class="tt-tog is-f" data-var="q" onclick="toggleTruthVar(this)">Q = Salah</button>
        <span class="tt-sim-out no">Hasil: SALAH</span>
      </div>
      <div class="tt-wrap">
        <table class="tt-table">
          <thead><tr><th>P (Sebab)</th><th>Q (Akibat)</th><th>P → Q</th></tr></thead>
          <tbody>
            <tr data-pq="11" onclick="pickTruthRow(this)"><td>Benar</td><td>Benar</td><td><span class="tt-badge ok">BENAR</span></td></tr>
            <tr data-pq="10" class="row-hi-no is-sim-active" onclick="pickTruthRow(this)"><td><b>Benar</b></td><td><b>Salah</b></td><td><span class="tt-badge no">SALAH (Ingkar Janji!)</span></td></tr>
            <tr data-pq="01" onclick="pickTruthRow(this)"><td>Salah</td><td>Benar</td><td><span class="tt-badge ok">BENAR</span></td></tr>
            <tr data-pq="00" onclick="pickTruthRow(this)"><td>Salah</td><td>Salah</td><td><span class="tt-badge ok">BENAR</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="hl-box warn" style="margin-top:8px">
      <div class="hl-title">⚠ POIN KRUSIAL SNBT</div>
      <p>Implikasi <b>P → Q</b> bernilai <b>SALAH hanya pada 1 kondisi:</b> <b>P Benar dan Q Salah</b> (<code>B → S = S</code>).</p>
    </div>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 3 · POIN B",
                "title": "Bikondisional (\"... Jika dan Hanya Jika ...\" / P ↔ Q)",
                "lead": "Hubungan dua arah yang sangat ketat — HANYA bernilai Benar jika kedua pernyataan memiliki nilai kebenaran yang SAMA.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-blue">
    <div class="mat-card-head"><span class="mat-pill blue">DUA ARAH KETAT</span><h3>P <span class="sym">↔</span> Q (Sama-sama B atau Sama-sama S)</h3></div>
    <p class="quote-line">"Lampu senter menyala (<b>P</b>) <b>jika dan hanya jika</b> baterainya dipasang (<b>Q</b>)."</p>
    <div class="ex-list">
      <div class="ex-item ok"><span class="ex-tag ok">Benar ✓</span><div>Lampu menyala (B) &amp; baterai dipasang (B) → <b>Konsisten</b>.</div></div>
      <div class="ex-item ok"><span class="ex-tag ok">Benar ✓</span><div>Lampu mati (S) &amp; baterai tidak dipasang (S) → <b>Konsisten</b>.</div></div>
      <div class="ex-item no"><span class="ex-tag no">Salah ✗</span><div>Lampu menyala (B) padahal baterai tidak dipasang (S) → <b>Mustahil / Salah</b>.</div></div>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">TABEL KEBENARAN INTERAKTIF</span><h3>Pola Nilai Bikondisional (P ↔ Q)</h3></div>
    <div class="tt-sim" data-op="iff">
      <div class="tt-sim-bar">
        <span>Uji Cepat:</span>
        <button type="button" class="tt-tog is-t" data-var="p" onclick="toggleTruthVar(this)">P = Benar</button>
        <button type="button" class="tt-tog is-t" data-var="q" onclick="toggleTruthVar(this)">Q = Benar</button>
        <span class="tt-sim-out ok">Hasil: BENAR</span>
      </div>
      <div class="tt-wrap">
        <table class="tt-table">
          <thead><tr><th>P</th><th>Q</th><th>P ↔ Q</th></tr></thead>
          <tbody>
            <tr data-pq="11" class="row-hi-ok is-sim-active" onclick="pickTruthRow(this)"><td><b>Benar</b></td><td><b>Benar</b></td><td><span class="tt-badge ok">BENAR (Sama)</span></td></tr>
            <tr data-pq="10" onclick="pickTruthRow(this)"><td>Benar</td><td>Salah</td><td><span class="tt-badge no">SALAH (Beda)</span></td></tr>
            <tr data-pq="01" onclick="pickTruthRow(this)"><td>Salah</td><td>Benar</td><td><span class="tt-badge no">SALAH (Beda)</span></td></tr>
            <tr data-pq="00" class="row-hi-ok" onclick="pickTruthRow(this)"><td><b>Salah</b></td><td><b>Salah</b></td><td><span class="tt-badge ok">BENAR (Sama)</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="hl-box teal" style="margin-top:8px">
      <div class="hl-title">💡 TRIK SOAL CERITA BIKONDISIONAL</div>
      <p>Jika pernyataan <b>P ↔ Q</b> diketahui benar, lalu <b>salah satu sisi Benar</b>, maka sisi lainnya <b>pasti Benar</b> (dan jika salah satu Salah, sisi lain pasti Salah).</p>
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
        "short_title": "De Morgan & Ekuivalensi",
        "title": "Aljabar Logika: Ekuivalensi dan Hukum De Morgan",
        "accent": "purple",
        "summary": "Rumus negasi konjungsi/disjungsi/implikasi serta bentuk ekuivalen kontrapositif & disjungsi.",
        "mini_quiz_ids": ["K1-08", "K1-15"],
        "slides": [
            {
                "sub_badge": "BAGIAN 4 · POIN A",
                "title": "Hukum De Morgan & Negasi Pernyataan Majemuk",
                "lead": "Saat menegasikan kata 'dan', ia berubah menjadi 'atau' (dan sebaliknya), diikuti negasi pada setiap komponennya.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">HUKUM DE MORGAN</span><h3>Negasi Konjungsi &amp; Disjungsi</h3></div>
    <div class="formula-block">
      <div class="fb-eq">¬(P ∧ Q)  ≡  ¬P ∨ ¬Q</div>
      <div class="fb-desc"><b>Kalimat:</b> "Saya menyukai kopi <u>dan</u> teh."<br><b>Negasi:</b> "Saya <u>tidak</u> menyukai kopi <u>atau</u> <u>tidak</u> menyukai teh."</div>
    </div>
    <div class="formula-block blue">
      <div class="fb-eq">¬(P ∨ Q)  ≡  ¬P ∧ ¬Q</div>
      <div class="fb-desc"><b>Kalimat:</b> "Kakak pergi ke pasar <u>atau</u> ke mal."<br><b>Negasi:</b> "Kakak <u>tidak</u> pergi ke pasar <u>dan</u> <u>tidak</u> pergi ke mal."</div>
    </div>
  </div>

  <div class="mat-card acc-amber">
    <div class="mat-card-head"><span class="mat-pill amber">WAJIB KUASAI UNTUK KUIS</span><h3>Negasi Implikasi &amp; Bikondisional</h3></div>
    <div class="formula-block amber">
      <div class="fb-eq">¬(P → Q)  ≡  P ∧ ¬Q</div>
      <div class="fb-desc"><b>Ingat Analogi Janji!</b> Implikasi diingkari saat <b>P terjadi, TETAPI Q tidak terjadi</b>.<br><i>Contoh:</i> Negasi "Jika belajar keras → sukses" adalah <b>"Belajar keras <u>dan</u> tidak sukses."</b></div>
    </div>
    <div class="formula-block rose">
      <div class="fb-eq">¬(P ↔ Q)  ≡  (P ∧ ¬Q) ∨ (¬P ∧ Q)</div>
      <div class="fb-desc">Bikondisional salah saat <b>nilai kedua sisi berbeda</b>: (P benar &amp; Q salah) <b>atau</b> (P salah &amp; Q benar).</div>
    </div>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 4 · POIN B",
                "title": "Memanipulasi Implikasi (P → Q): Bentuk Ekuivalen",
                "lead": "Satu kalimat 'Jika P maka Q' dapat ditulis ulang menjadi kalimat bermakna SAMA persis (ekuivalen / ≡) dengan 2 cara utama.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">BENTUK EKUIVALEN 1</span><h3>Kontrapositif: ¬Q → ¬P</h3></div>
    <p class="mat-p"><b>Aturan:</b> <b>Balik posisinya</b> dan <b>negasikan keduanya</b>.</p>
    <div class="formula-block">
      <div class="fb-eq">P → Q  ≡  ¬Q → ¬P</div>
      <div class="fb-desc">
        <b>Implikasi:</b> "Jika tumbuhan disiram, maka tumbuhan tumbuh subur."<br>
        <b>Kontrapositif:</b> "Jika tumbuhan <u>tidak tumbuh subur</u>, maka tumbuhan <u>tidak disiram</u>."
      </div>
    </div>
  </div>

  <div class="mat-card acc-blue">
    <div class="mat-card-head"><span class="mat-pill blue">BENTUK EKUIVALEN 2</span><h3>Bentuk Disjungsi: ¬P ∨ Q</h3></div>
    <p class="mat-p"><b>Aturan:</b> Negasikan sebab (<b>¬P</b>), ubah menjadi <b>"atau"</b>, lalu tulis akibat tetap (<b>Q</b>). Sifat disjungsi komutatif (<code>¬P ∨ Q ≡ Q ∨ ¬P</code>).</p>
    <div class="formula-block blue">
      <div class="fb-eq">P → Q  ≡  ¬P ∨ Q</div>
      <div class="fb-desc">
        <b>Implikasi:</b> "Jika tumbuhan disiram, maka tumbuhan tumbuh subur."<br>
        <b>Disjungsi:</b> "Tumbuhan <u>tidak disiram</u> <b>atau</b> tumbuhan tumbuh subur."
      </div>
    </div>
  </div>
</div>
<div class="takeaway-strip warn">
  <span class="tk-badge warn">AWAS JEBAKAN!</span>
  <span><b>Konvers</b> (<code>Q → P</code>) dan <b>Invers</b> (<code>¬P → ¬Q</code>) <b>TIDAK EKUIVALEN</b> dengan <code>P → Q</code>! Jangan pernah membalik implikasi tanpa menegasikannya.</span>
</div>
""",
            },
        ],
    },
    {
        "num": 5,
        "code": "Bagian 5",
        "short_title": "3 Argumen Valid",
        "title": "Tiga Metode Dasar Penarikan Kesimpulan (Argumen Valid)",
        "accent": "emerald",
        "summary": "Tiga pola penarikan kesimpulan sah: Modus Ponens, Modus Tollens, dan Silogisme Hipotetis.",
        "mini_quiz_ids": ["K1-06", "K2-01"],
        "slides": [
            {
                "sub_badge": "BAGIAN 5 · POIN A & B",
                "title": "Modus Ponens & Modus Tollens",
                "lead": "Dua pola penarikan kesimpulan langsung dari sebuah implikasi P → Q dan satu fakta kenyataan.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">A · KONDISIONAL POSITIF</span><h3>Modus Ponens</h3></div>
    <p class="mat-p">Membenarkan <b>syarat awal (sebab)</b>, sehingga <b>akibatnya pasti terjadi</b>.</p>
    <div class="arg-box">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span><code>P → Q</code> (Jika menang lomba, mendapat piala)</span></div>
      <div class="arg-row"><span class="arg-lbl">Premis 2</span><span><code>P</code> (Andi memenangkan lomba)</span></div>
      <div class="arg-row res ok"><span class="arg-lbl">Simpulan</span><span><b>∴ Q</b> (Andi mendapat piala)</span></div>
    </div>
  </div>

  <div class="mat-card acc-blue">
    <div class="mat-card-head"><span class="mat-pill blue">B · KONDISIONAL NEGATIF</span><h3>Modus Tollens</h3></div>
    <p class="mat-p">Menyangkal <b>akibatnya (¬Q)</b>, sehingga <b>syarat awalnya pasti tidak terpenuhi (¬P)</b>.</p>
    <div class="arg-box">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span><code>P → Q</code> (Jika mesin menyala, ada bahan bakar)</span></div>
      <div class="arg-row"><span class="arg-lbl">Premis 2</span><span><code>¬Q</code> (Tidak ada bahan bakar di tangki)</span></div>
      <div class="arg-row res ok"><span class="arg-lbl">Simpulan</span><span><b>∴ ¬P</b> (Mesin mobil tidak menyala)</span></div>
    </div>
  </div>
</div>
<div class="takeaway-strip">
  <span class="tk-badge">KUNCI PEMBEDA</span>
  <span><b>Ponens</b> = cocokkan <b>depan (P → dapat Q)</b> &nbsp;|&nbsp; <b>Tollens</b> = ingkari <b>belakang (¬Q → dapat ¬P)</b>.</span>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 5 · POIN C",
                "title": "Silogisme Hipotetis (Rantai Logika)",
                "lead": "Menghubungkan dua atau lebih pernyataan sebab-akibat yang saling menyambung menjadi satu rantai logika baru.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-emerald">
    <div class="mat-card-head"><span class="mat-pill emerald">C · RANTAI LOGIKA</span><h3>Pola Silogisme Hipotetis</h3></div>
    <div class="chain-visual">
      <div class="ch-node"><b>P</b><small>Tempat gelap</small></div>
      <div class="ch-arr">→</div>
      <div class="ch-node mid"><b>Q</b><small>Tidak berfotosintesis</small></div>
      <div class="ch-arr">→</div>
      <div class="ch-node end"><b>R</b><small>Tanaman layu</small></div>
    </div>
    <div class="arg-box" style="margin-top:10px">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span><code>P → Q</code> : Jika diletakkan di tempat gelap, tidak berfotosintesis.</span></div>
      <div class="arg-row"><span class="arg-lbl">Premis 2</span><span><code>Q → R</code> : Jika tidak berfotosintesis, tanaman akan layu.</span></div>
      <div class="arg-row res ok"><span class="arg-lbl">Simpulan</span><span><b>∴ P → R</b> : Jika diletakkan di tempat gelap, tanaman akan layu.</span></div>
    </div>
  </div>

  <div class="mat-card acc-amber">
    <div class="mat-card-head"><span class="mat-pill amber">STRATEGI SOAL SNBT</span><h3>Kombinasi Favorit Pembuat Soal!</h3></div>
    <p class="mat-p">Pada soal UTBK/SNBT, kesimpulan langsung <code>P → R</code> sering <b>tidak langsung ditulis apa adanya</b> di pilihan jawaban:</p>
    <div class="ex-list">
      <div class="ex-item ok"><span class="ex-tag ok">Trik 1</span><div><b>Diubah ke Kontrapositif:</b> <code>P → R</code> ditulis sebagai <b><code>¬R → ¬P</code></b> (Jika tanaman tidak layu, maka tidak diletakkan di tempat gelap).</div></div>
      <div class="ex-item info"><span class="ex-tag info">Trik 2</span><div><b>Digabung Modus Tollens:</b> Diketahui fakta <b><code>¬R</code></b> → langsung simpulkan <b><code>¬P</code></b> (dan juga <code>¬Q</code>)!</div></div>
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
        "short_title": "Kuantor Universal & Partikular",
        "title": "Penarikan Kesimpulan Berdasarkan Kuantor",
        "accent": "amber",
        "summary": "Mengubah kalimat 'Semua/Setiap' ke implikasi dan membaca irisan himpunan 'Sebagian/Beberapa'.",
        "mini_quiz_ids": ["K1-21", "K1-22"],
        "slides": [
            {
                "sub_badge": "BAGIAN 6 · POIN A",
                "title": "Kuantor Universal (\"Semua\" / \"Setiap\" / \"Seluruh\")",
                "lead": "Seluruh anggota kelompok tanpa terkecuali mengikat sifat tertentu — dapat diubah langsung menjadi kalimat implikasi (Jika..., maka...).",
                "body_html": f"""
<div class="mat-grid-2">
  <div class="mat-card acc-teal">
    <div class="mat-card-head"><span class="mat-pill teal">KUANTOR UNIVERSAL</span><h3>Ubah ke Implikasi / Himpunan Bagian</h3></div>
    <p class="mat-p"><b>"Semua A adalah B"</b> bermakna <code>Jika A, maka B</code> (himpunan <b>A</b> berada sepenuhnya di dalam <b>B</b>).</p>
    <div class="arg-box">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span>Semua mamalia menyusui anaknya. <code>(Mamalia → Menyusui)</code></span></div>
      <div class="arg-row"><span class="arg-lbl">Premis 2</span><span>Paus adalah hewan mamalia. <code>(Paus → Mamalia)</code></span></div>
      <div class="arg-row res ok"><span class="arg-lbl">Simpulan</span><span><b>∴ Paus menyusui anaknya.</b></span></div>
    </div>
    <div class="hl-box amber" style="margin-top:10px">
      <div class="hl-title">★ KONVERSI VALID YANG SERING KELUAR</div>
      <p>Jika <b>"Semua A adalah B"</b> benar, maka pasti benar pula <b>"Beberapa B adalah A"</b> (sebagian anggota lingkaran luar adalah lingkaran dalam).</p>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">VISUALISASI DIAGRAM VENN</span><h3>Hubungan Inklusi (Subset)</h3></div>
    {svg_venn_universal()}
    <p class="svg-cap">Karena <b>Paus</b> sepenuhnya di dalam <b>Mamalia</b>, dan <b>Mamalia</b> sepenuhnya di dalam <b>Menyusui</b>, maka Paus pasti menyusui.</p>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 6 · POIN B",
                "title": "Kuantor Partikular (\"Beberapa\" / \"Sebagian\" / \"Ada\")",
                "lead": "Kata 'Beberapa' berarti MINIMAL ADA SATU anggota kelompok yang memenuhi syarat — gunakan prinsip irisan himpunan (Diagram Venn).",
                "body_html": f"""
<div class="mat-grid-2">
  <div class="mat-card acc-blue">
    <div class="mat-card-head"><span class="mat-pill blue">KUANTOR PARTIKULAR</span><h3>Prinsip Irisan Himpunan (A ∩ B)</h3></div>
    <div class="arg-box">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span><b>Sebagian</b> atlet adalah mahasiswa univ. negeri. <small>(Ada irisan Atlet ∩ Mahasiswa)</small></span></div>
      <div class="arg-row"><span class="arg-lbl">Premis 2</span><span><b>Semua</b> atlet wajib menjaga kebugaran tubuh. <small>(Atlet → Wajib Bugar)</small></span></div>
      <div class="arg-row res ok"><span class="arg-lbl">Simpulan</span><span><b>∴ Sebagian mahasiswa univ. negeri wajib menjaga kebugaran tubuh.</b></span></div>
    </div>
    <div class="hl-box warn" style="margin-top:10px">
      <div class="hl-title">⚠ HATI-HATI DENGAN KATA "SEBAGIAN"!</div>
      <p><b>"Sebagian A adalah B"</b> <u>TIDAK</u> otomatis berarti "ada sebagian A yang bukan B" — dalam logika, "sebagian" hanya menjamin <b>minimal satu</b> anggota.</p>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">VISUALISASI DIAGRAM VENN</span><h3>Irisan yang Terikat Syarat Universal</h3></div>
    {svg_venn_particular()}
    <p class="svg-cap">Mahasiswa yang berada di wilayah irisan <b>Atlet</b> otomatis ikut masuk ke wilayah <b>Wajib Jaga Kebugaran</b>.</p>
  </div>
</div>
""",
            },
        ],
    },
    {
        "num": 7,
        "code": "Bagian 7",
        "short_title": "Jebakan Logika (Fallacy)",
        "title": "Peringatan: Jebakan Logika Salah (Logical Fallacy)",
        "accent": "rose",
        "summary": "Menghindari dua jebakan paling mematikan di SNBT: Affirming the Consequent & Undistributed Middle.",
        "mini_quiz_ids": ["K2-04", "K2-10"],
        "slides": [
            {
                "sub_badge": "BAGIAN 7 · JEBAKAN 1",
                "title": "Jebakan 1: Affirming the Consequent (Membenarkan Akibat)",
                "lead": "Kesalahan logika saat kita membenarkan kondisi akibat (Q), lalu mengklaim penyebabnya (P) pasti terjadi.",
                "body_html": """
<div class="mat-grid-2">
  <div class="mat-card acc-rose">
    <div class="mat-card-head"><span class="mat-pill rose">TIDAK VALID ✗</span><h3>Pola Jebakan Membenarkan Akibat</h3></div>
    <div class="arg-box bad">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span>Jika hari hujan (<code>P</code>), maka jalanan basah (<code>Q</code>).</span></div>
      <div class="arg-row"><span class="arg-lbl">Kenyataan</span><span>Jalanan di depan rumah basah (<code>Q</code>).</span></div>
      <div class="arg-row res bad"><span class="arg-lbl">SALAH ✗</span><span>"Hari pasti hujan." (<code>P</code>) — <b>TIDAK VALID!</b></span></div>
    </div>
    <div class="hl-box warn" style="margin-top:10px">
      <div class="hl-title">❓ MENGAPA SALAH?</div>
      <p>Jalanan basah <b>belum tentu</b> karena hujan. Bisa saja ada tetangga menyiram tanaman atau pipa air bocor. Sebabnya bisa banyak!</p>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">PERBANDINGAN CEPAT</span><h3>Valid vs Tidak Valid pada P → Q</h3></div>
    <div class="tt-wrap">
      <table class="tt-table">
        <thead><tr><th>Fakta Diketahui</th><th>Simpulan</th><th>Status</th></tr></thead>
        <tbody>
          <tr class="row-hi-ok"><td><code>P</code> terjadi</td><td><code>Q</code> pasti terjadi</td><td><span class="tt-badge ok">VALID (Ponens)</span></td></tr>
          <tr class="row-hi-ok"><td><code>¬Q</code> terjadi</td><td><code>¬P</code> pasti terjadi</td><td><span class="tt-badge ok">VALID (Tollens)</span></td></tr>
          <tr class="row-hi-no"><td><code>Q</code> terjadi</td><td><code>P</code> pasti terjadi</td><td><span class="tt-badge no">FALLACY ✗</span></td></tr>
          <tr class="row-hi-no"><td><code>¬P</code> terjadi</td><td><code>¬Q</code> pasti terjadi</td><td><span class="tt-badge no">FALLACY ✗</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
""",
            },
            {
                "sub_badge": "BAGIAN 7 · JEBAKAN 2",
                "title": "Jebakan 2: Undistributed Middle (Rantai Logika Terputus)",
                "lead": "Sering muncul pada soal bermodel 'Sebagian' — rantai logika terputus karena objek penengah tidak mengikat secara utuh.",
                "body_html": f"""
<div class="mat-grid-2">
  <div class="mat-card acc-rose">
    <div class="mat-card-head"><span class="mat-pill rose">TIDAK VALID ✗</span><h3>Rantai Logika Terputus</h3></div>
    <div class="arg-box bad">
      <div class="arg-row"><span class="arg-lbl">Premis 1</span><span><b>Semua</b> kelinci memakan sayuran.</span></div>
      <div class="arg-row"><span class="arg-lbl">Premis 2</span><span><b>Sebagian</b> pemakan sayuran berekor panjang.</span></div>
      <div class="arg-row res bad"><span class="arg-lbl">SALAH ✗</span><span>"Sebagian kelinci berekor panjang." — <b>TIDAK SAH!</b></span></div>
    </div>
    <div class="hl-box warn" style="margin-top:10px">
      <div class="hl-title">❓ MENGAPA TERPUTUS?</div>
      <p>Premis 2 hanya menyebut <b>"sebagian pemakan sayuran"</b>. Kita tidak punya bukti apakah kelompok "sebagian" itu adalah <b>kelinci</b> atau hewan lain (seperti <b>kambing/sapi</b>).</p>
    </div>
  </div>

  <div class="mat-card acc-slate">
    <div class="mat-card-head"><span class="mat-pill slate">BUKTI VISUAL</span><h3>Dua Kemungkinan Posisi Irisan</h3></div>
    {svg_venn_undistributed()}
    <p class="svg-cap">Karena ada dua gambar valid yang bertentangan hasilnya, <b>tidak dapat ditarik kesimpulan pasti</b> antara kelinci dan ekor panjang!</p>
  </div>
</div>
""",
            },
        ],
    },
]
