# -*- coding: utf-8 -*-
"""Data Materi Presentasi Interaktif (Clean, Minimalist & Direct-View Edition):
Penalaran Induktif — Pertemuan ke-08 (XII SMA | SNBT | Brain Academy by Ruangguru).
Seluruh konsep inti & 6 langkah langsung tampil utuh tanpa disembunyikan di balik tab;
interaktivitas difokuskan pada simulasi uji opsi, uji negasi, checklist definisi, dan kuis.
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
    "subtitle": "Slide Minimalis Interaktif, Mini Kuis Bertimer & Bank Soal",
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


def svg_fenomena_flow() -> str:
    """Diagram minimalis: Kondisi Awal -> Pemicu Teks -> Kondisi Akhir."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 112" class="min-svg" role="img" aria-label="Alur Perubahan Kondisi">
  <rect x="4" y="14" width="128" height="74" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="68" y="36" text-anchor="middle" font-size="10" font-weight="700" fill="#64748B">1 · AWAL</text>
  <text x="68" y="57" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">Ruang baca ramai</text>
  <text x="68" y="74" text-anchor="middle" font-size="11" fill="#64748B">tiap sore</text>

  <line x1="136" y1="51" x2="158" y2="51" stroke="#94A3B8" stroke-width="1.8"/>
  <polygon points="156,47 164,51 156,55" fill="#94A3B8"/>

  <rect x="166" y="8" width="132" height="86" rx="12" fill="#F0FDFA" stroke="#00A8B5" stroke-width="2"/>
  <text x="232" y="31" text-anchor="middle" font-size="10" font-weight="800" fill="#0E7490">2 · PEMICU TEKS</text>
  <text x="232" y="53" text-anchor="middle" font-size="12.5" font-weight="800" fill="#0F172A">Tutup lebih awal</text>
  <text x="232" y="71" text-anchor="middle" font-size="11" fill="#0E7490">(jadwal dikurangi)</text>

  <line x1="302" y1="51" x2="324" y2="51" stroke="#00A8B5" stroke-width="1.8"/>
  <polygon points="322,47 330,51 322,55" fill="#00A8B5"/>

  <rect x="332" y="14" width="124" height="74" rx="12" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5"/>
  <text x="394" y="36" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626">3 · AKHIR</text>
  <text x="394" y="57" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">Pengunjung turun</text>
  <text x="394" y="74" text-anchor="middle" font-size="11" fill="#B91C1C">makin sedikit</text>
</svg>"""


def svg_pelemah_alt() -> str:
    """Diagram ringkas Penyebab Alternatif yang menggoyang A -> B."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 122" class="min-svg" role="img" aria-label="Diagram Penyebab Alternatif">
  <rect x="4" y="8" width="166" height="44" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="87" y="26" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">KLAIM PENYEBAB (A)</text>
  <text x="87" y="42" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Papan rekomendasi</text>

  <rect x="4" y="70" width="166" height="44" rx="10" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.8"/>
  <text x="87" y="88" text-anchor="middle" font-size="9.5" font-weight="800" fill="#DC2626">PENYEBAB LAIN (X)</text>
  <text x="87" y="104" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Tugas baca dari guru</text>

  <line x1="174" y1="30" x2="262" y2="54" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4"/>
  <polygon points="258,50 267,56 256,57" fill="#94A3B8"/>

  <line x1="174" y1="92" x2="262" y2="68" stroke="#DC2626" stroke-width="2.1"/>
  <polygon points="256,65 267,66 259,73" fill="#DC2626"/>

  <rect x="272" y="34" width="164" height="54" rx="11" fill="#F0FDFA" stroke="#00A8B5" stroke-width="1.8"/>
  <text x="354" y="55" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0E7490">AKIBAT DI TEKS (B)</text>
  <text x="354" y="73" text-anchor="middle" font-size="12" font-weight="800" fill="#0F172A">Peminjaman naik</text>
</svg>"""


def svg_strategi_min() -> str:
    """Diagram minimalis memotong akar masalah."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 450 138" class="min-svg" role="img" aria-label="Intervensi Memutus Akar Masalah">
  <rect x="8" y="6" width="154" height="34" rx="9" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
  <text x="85" y="27" text-anchor="middle" font-size="11" font-weight="800" fill="#047857">✓ Potong di Akar</text>

  <line x1="74" y1="41" x2="74" y2="62" stroke="#059669" stroke-width="2.2"/>
  <polygon points="69,59 74,67 79,59" fill="#059669"/>

  <rect x="8" y="70" width="132" height="58" rx="11" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.8"/>
  <text x="74" y="92" text-anchor="middle" font-size="9.5" font-weight="800" fill="#DC2626">AKAR MASALAH</text>
  <text x="74" y="111" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Tak dengar bel</text>

  <line x1="144" y1="99" x2="164" y2="99" stroke="#94A3B8" stroke-width="1.8"/>
  <polygon points="162,95 170,99 162,103" fill="#94A3B8"/>

  <rect x="172" y="70" width="124" height="58" rx="11" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="234" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">GEJALA</text>
  <text x="234" y="111" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Telat dari kantin</text>

  <line x1="300" y1="99" x2="320" y2="99" stroke="#94A3B8" stroke-width="1.8"/>
  <polygon points="318,95 326,99 318,103" fill="#94A3B8"/>

  <rect x="328" y="70" width="114" height="58" rx="11" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="385" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">DAMPAK</text>
  <text x="385" y="111" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0F172A">Kelas terganggu</text>
</svg>"""


SECTIONS = [
    {
        "num": 1,
        "code": "Bagian 1",
        "short_title": "Fondasi & Simpulan",
        "title": "Fondasi Induktif & Simpulan Didukung Teks",
        "accent": "teal",
        "summary": "Prinsip hemat asumsi, alur 6 langkah, dan cara memilih simpulan paling kuat.",
        "mini_quiz_ids": ["K1-01", "K1-03"],
        "slides": [
            {
                "sub_badge": "BAGIAN 1 · FONDASI",
                "title": "Prinsip & Alur 6 Langkah Penalaran Induktif",
                "lead": "Jawaban induktif bukan sekadar yang 'terdengar masuk akal' — melainkan yang paling dekat teks dan paling hemat asumsi.",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">PRINSIP EMAS</div>
    <blockquote class="hero-quote">“Jika dua opsi sama-sama mungkin, pilih yang <b>lebih dekat dengan teks</b> dan <b>paling sedikit menambah asumsi</b>.”</blockquote>
    <div class="cmp-row">
      <div class="cmp-item"><span>Deduktif (P07)</span><b>100% pasti secara rumus</b></div>
      <div class="cmp-item hi"><span>Induktif (P08)</span><b>Paling kuat &amp; didukung data</b></div>
    </div>
    <div class="m-kicker" style="margin-top:4px">4 JEBAKAN OPSI YANG LANGSUNG DICORET</div>
    <div class="trap-grid">
      <div class="trap-card"><b>Terlalu Luas</b><span>Mengubah <i>sebagian</i> jadi <i>semua / seluruh</i>.</span></div>
      <div class="trap-card"><b>Terlalu Mutlak</b><span>Kata <i>pasti / selalu / satu-satunya</i> tanpa bukti.</span></div>
      <div class="trap-card"><b>Balik Arah</b><span>Menukar sebab-akibat atau berlawanan teks.</span></div>
      <div class="trap-card"><b>Lompat Jauh</b><span>Mengklaim dampak yang belum ada datanya.</span></div>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">ALUR KERJA 6 LANGKAH</div>
    <ol class="flow-list">
      <li><span class="fl-n">1</span><div><b>Baca Perintah</b> &mdash; Cek jenis soal (simpulan, fenomena, asumsi, penguat/pelemah, definisi, strategi).</div></li>
      <li><span class="fl-n">2</span><div><b>Ambil Info Utama</b> &mdash; Fokus pada kalimat penentu (kondisi awal, perubahan, atau klaim).</div></li>
      <li><span class="fl-n">3</span><div><b>Buat Singkatan</b> &mdash; Ringkas peristiwa jadi 2–3 huruf (mis. <code>LM</code>, <code>PF</code>, <code>PM</code>).</div></li>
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
                "lead": "Petakan pola gabungan secara singkat, jaga batasan kata 'sebagian/beberapa', dan jangan melampaui data teks.",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">POLA SINGKATAN CEPAT</div>
    <div class="eq-card">
      <div class="eq-line">A → C &nbsp;&middot;&nbsp; B → C &nbsp;&middot;&nbsp; D → ~C</div>
      <div class="eq-res">Simpulan kuat: <code>(A ∨ B) → C</code></div>
    </div>
    <ul class="clean-list">
      <li><b>Patuhi batas data:</b> Jika teks bilang <i>"belum ada data X"</i>, langsung coret opsi yang mengklaim X.</li>
      <li><b>Jaga cakupan kuantor:</b> <i>"Beberapa siswa"</i> tidak boleh melebar jadi <i>"semua siswa"</i>.</li>
      <li><b>Pilih kalimat aman:</b> Kata <i>"berkaitan dengan"</i> atau <i>"tidak selalu menjamin"</i> lebih kuat daripada <i>"pasti / selalu"</i>.</li>
    </ul>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">UJI CEPAT · KLIK OPSI UNTUK CEK KEKUATANNYA</div>
    <div class="mini-stem"><b>Teks:</b> Setelah latihan sore ditambah, beberapa siswa lebih cepat mengerjakan soal. Belum ada data peringkat sekolah naik.</div>
    <div class="sim-box">
      <div class="sim-btns">
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Terlalu Luas" data-msg="Teks hanya menyebut 'beberapa siswa', bukan 'semua siswa'." onclick="pickSimOption(this)"><span class="sim-key">A</span><span>Semua siswa kini dapat mengerjakan soal dengan cepat.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Lompat Jauh" data-msg="Melanggar batas data: teks menegaskan belum ada data peringkat sekolah naik." onclick="pickSimOption(this)"><span class="sim-key">B</span><span>Latihan sore pasti menaikkan peringkat sekolah.</span></button>
        <button type="button" class="sim-opt" data-verdict="ok" data-tag="Paling Kuat ✓" data-msg="Langsung didukung teks, menjaga kata 'beberapa siswa', tanpa asumsi peringkat." onclick="pickSimOption(this)"><span class="sim-key">C</span><span>Beberapa siswa lebih cepat mengerjakan soal setelah latihan ditambah.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Asumsi Baru" data-msg="Teks tidak membahas siswa yang absen dari latihan sore." onclick="pickSimOption(this)"><span class="sim-key">D</span><span>Siswa yang tidak ikut latihan tidak pernah bisa mengerjakan soal.</span></button>
      </div>
      <div class="sim-feedback idle"><span class="sim-fb-tag">Belum Dicek</span><span class="sim-fb-txt">Klik salah satu opsi di atas untuk menguji jawabannya.</span></div>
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
        "summary": "Menghubungkan kondisi awal, faktor pemicu di teks, dan kondisi akhir secara searah.",
        "mini_quiz_ids": ["K2-01", "K2-02"],
        "slides": [
            {
                "sub_badge": "BAGIAN 2 · FENOMENA (LO2)",
                "title": "Cari Penyebab Paling Dekat & Searah dengan Teks",
                "lead": "Untuk menjelaskan perubahan atau perbedaan 2 kelompok, kunci faktor pemicu yang tertulis di teks dan pastikan arahnya sesuai.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">PETA PERUBAHAN KONDISI</div>
    {svg_fenomena_flow()}
    <ul class="clean-list" style="margin-top:4px">
      <li><b>Perubahan kondisi:</b> Sambungkan langsung <code>Pemicu Teks → Kondisi Akhir</code> tanpa menebak faktor luar.</li>
      <li><b>Beda 2 kelompok:</b> Isolasi perlakuan berbeda (mis. Kelas A sesuai minat vs Kelas B seragam) dan cek <b>arah keunggulannya</b>.</li>
      <li><b>Hindari menghakimi sikap:</b> Jangan lompat menuduh karakter (mis. <i>"tidak peduli aturan"</i>).</li>
    </ul>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">UJI CEPAT · PILIH PENJELASAN TERDEKAT</div>
    <div class="mini-stem">Kelas A diberi bacaan sesuai minat; Kelas B bacaan seragam. Setelah 1 bulan, Kelas A lebih banyak menyelesaikan bacaan.</div>
    <div class="sim-box">
      <div class="sim-btns">
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Arah Terbalik" data-msg="Jika Kelas B punya waktu luang lebih banyak, harusnya Kelas B yang unggul — bukan Kelas A!" onclick="pickSimOption(this)"><span class="sim-key">A</span><span>Siswa Kelas B memiliki lebih banyak waktu luang.</span></button>
        <button type="button" class="sim-opt" data-verdict="ok" data-tag="Langsung & Searah ✓" data-msg="Mengacu persis pada perbedaan perlakuan yang tertulis di teks (bacaan sesuai minat → lebih banyak selesai)." onclick="pickSimOption(this)"><span class="sim-key">B</span><span>Siswa Kelas A mendapat bacaan yang lebih sesuai minatnya.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Asumsi Luar" data-msg="Teks tidak pernah menyebut guru Kelas B abai memeriksa." onclick="pickSimOption(this)"><span class="sim-key">C</span><span>Guru Kelas B tidak pernah memeriksa kegiatan membaca.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Terlalu Mutlak" data-msg="Kata 'semua pasti lebih rajin' terlalu mutlak dan tanpa bukti." onclick="pickSimOption(this)"><span class="sim-key">D</span><span>Semua siswa Kelas A pasti lebih rajin daripada Kelas B.</span></button>
      </div>
      <div class="sim-feedback idle"><span class="sim-fb-tag">Belum Dicek</span><span class="sim-fb-txt">Klik salah satu opsi di atas untuk menguji jawabannya.</span></div>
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
                "lead": "Asumsi adalah penghubung tak tertulis yang wajib benar agar alasan bisa menopang klaim. Klik tombol Uji Negasi untuk melihat buktinya!",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">ANATOMI ARGUMEN</div>
    <ul class="clean-list">
      <li><b>Alasan (Bukti):</b> Fakta yang disebutkan pembicara sebagai dasar.</li>
      <li><b>Klaim (Simpulan):</b> Pendapat atau kesimpulan yang ingin dibuktikan.</li>
      <li><b>Asumsi (Jembatan):</b> Pernyataan tak tertulis yang menyambungkan Alasan ke Klaim.</li>
    </ul>
    <div class="tip-line"><b>Trik Uji Negasi:</b> Ingkari opsi asumsi. Jika argumen pembicara langsung <b>runtuh</b>, itulah asumsi yang paling mendasari!</div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">SIMULATOR INTERAKTIF · UJI NEGASI ASUMSI</div>
    <div class="bridge-lab" id="bridge-lab">
      <div class="br-row">
        <div class="br-node"><span>ALASAN</span><b>Siswa bawa botol minum sendiri</b></div>
        <div class="br-arrow">+</div>
        <div class="br-node br-mid" id="br-mid"><span>ASUMSI (NORMAL)</span><b id="br-mid-txt">Botol sendiri dipakai berulang kali</b></div>
      </div>
      <div class="br-down">↓</div>
      <div class="br-claim ok" id="br-claim">
        <span id="br-claim-tag">KLAIM BERDIRI KUAT ✓</span>
        <b id="br-claim-txt">Sampah plastik sekolah berkurang — argumen masuk akal!</b>
      </div>
      <button type="button" class="btn-negate" id="btn-negate" onclick="toggleNegateLab()">⚡ Coba Uji Negasi (Ingkari Asumsi)</button>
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
                "lead": "Kenali 3 pola evaluasi argumen secara utuh di kiri, lalu uji klasifikasi fakta terhadap klaim di kanan.",
                "body_html": f"""
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">3 POLA EVALUASI ARGUMEN (A → B)</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>Penguat ↑</b><span>Bukti sejalan waktu atau kontrol (<code>~A → ~B</code>, mis. tanpa peregangan lebih sering kesulitan).</span></div>
      <div class="rule-row no"><b>Pelemah ↓</b><span>Senjata terkuat adalah <b>Penyebab Alternatif (X)</b> di waktu yang sama.</span></div>
      <div class="rule-row info"><b>Uji Fakta ⚖</b><span>Cek apakah fakta membuat <code>B</code> terwujud (kuat), gagal (lemah), atau tak terkait. Tolak kata ekstrem <i>"membuktikan semua"</i>.</span></div>
    </div>
    {svg_pelemah_alt()}
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">UJI CEPAT · KLIK FAKTA UNTUK MENILAI KLAIM</div>
    <div class="mini-stem"><b>Klaim:</b> “Program bank sampah membuat siswa lebih peduli kebersihan.”</div>
    <div class="sim-box">
      <div class="sim-btns">
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Memperlemah ✗" data-msg="Walau program berjalan, sampah tetap berserakan — menggoyang klaim efektivitas." onclick="pickSimOption(this)"><span class="sim-key">F1</span><span>Sampah di kelas tetap berserakan dan tempat sampah terpilah sering salah isi.</span></button>
        <button type="button" class="sim-opt" data-verdict="info" data-tag="Tidak Relevan" data-msg="Warna cat dinding tidak berkaitan dengan kepedulian siswa terhadap kebersihan." onclick="pickSimOption(this)"><span class="sim-key">F2</span><span>Ruang bank sampah baru saja dicat ulang warna biru minggu lalu.</span></button>
        <button type="button" class="sim-opt" data-verdict="ok" data-tag="Memperkuat ✓" data-msg="Perilaku nyata memilah sampah sejalan langsung dengan kepedulian kebersihan." onclick="pickSimOption(this)"><span class="sim-key">F3</span><span>Siswa mulai aktif memilah botol plastik &amp; menegur yang buang sampah sembarangan.</span></button>
      </div>
      <div class="sim-feedback idle"><span class="sim-fb-tag">Belum Dicek</span><span class="sim-fb-txt">Klik salah satu fakta di atas untuk melihat hubungannya dengan klaim.</span></div>
    </div>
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
                "lead": "Pecah definisi jadi unsur wajib, tangkap inti irisan dua pendapat, dan maknai analogi berdasarkan kesamaan fungsinya.",
                "body_html": """
<div class="m-split">
  <div class="m-pane">
    <div class="m-kicker">3 POLA KONSEP &amp; CHECKLIST DEFINISI</div>
    <div class="rule-stack">
      <div class="rule-row ok"><b>1. Definisi (∧)</b><span>Pecah unsur wajib (<code>KB = MW ∧ RB ∧ TJ</code>). Coba centang/hapus di bawah:</span></div>
    </div>
    <div class="chk-inline" id="chk-lab">
      <label class="chk-pill is-on"><input type="checkbox" checked onchange="syncDefLab()"> Atur waktu</label>
      <label class="chk-pill is-on"><input type="checkbox" checked onchange="syncDefLab()"> Ikuti rencana</label>
      <label class="chk-pill is-on"><input type="checkbox" checked onchange="syncDefLab()"> Tepat jadwal</label>
    </div>
    <div class="sim-feedback ok" id="chk-out"><span class="sim-fb-tag">Lengkap ✓</span><span class="sim-fb-txt">Semua 3 unsur definisi terpenuhi utuh!</span></div>
    <div class="rule-stack" style="margin-top:2px">
      <div class="rule-row info"><b>2. Irisan (A ∩ B)</b><span>Cari payung kesamaan inti 2 pendapat (mis. Andi &amp; Bela = <b>mengatur proses belajar sendiri</b>); tolak kata ekstrem <i>"hanya / menolak semua"</i>.</span></div>
      <div class="rule-row"><b>3. Analogi (= Z)</b><span><code>X &amp; Y sama-sama Z</code> (Perpustakaan ↔ Mata Air = <b>sumber</b>). Fokus kesamaan fungsi, <b>bukan harfiah</b>!</span></div>
    </div>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">UJI CEPAT · PILIH SIMPULAN ANALOGI TERKUAT</div>
    <div class="mini-stem"><b>Analogi:</b> Pelatih menyebut latihan dasar sebagai “pondasi bangunan” agar kemampuan atlet siap sebelum teknik sulit.</div>
    <div class="sim-box">
      <div class="sim-btns">
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Harfiah ✗" data-msg="Mencampuradukkan objek analogi secara harfiah — bangunan tidak dibuat oleh atlet." onclick="pickSimOption(this)"><span class="sim-key">A</span><span>Bangunan kokoh pasti dibuat oleh atlet yang berlatih.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Terlalu Mutlak" data-msg="Melompat jauh dengan kata 'semua pasti jadi juara' di luar fungsi analogi." onclick="pickSimOption(this)"><span class="sim-key">B</span><span>Semua atlet yang latihan dasar pasti menjadi juara.</span></button>
        <button type="button" class="sim-opt" data-verdict="ok" data-tag="Tepat Fungsi ✓" data-msg="Menangkap tepat kesamaan fungsi: sama-sama menjadi dasar/fondasi yang mengokohkan." onclick="pickSimOption(this)"><span class="sim-key">C</span><span>Latihan dasar berfungsi sebagai dasar bagi kemampuan atlet.</span></button>
      </div>
      <div class="sim-feedback idle"><span class="sim-fb-tag">Belum Dicek</span><span class="sim-fb-txt">Klik salah satu opsi di atas untuk menguji jawabannya.</span></div>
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
    <div class="m-kicker">PETA INTERVENSI MASALAH</div>
    {svg_strategi_min()}
    <ul class="clean-list" style="margin-top:4px">
      <li><b>1. Sasar akar:</b> Bukan sekadar menambal gejala di akhir.</li>
      <li><b>2. Patuh kendala:</b> Cek syarat seperti <i>"tanpa memaksa"</i> atau <i>"tanpa potong istirahat"</i>.</li>
      <li><b>3. Proporsional:</b> Tolak opsi ekstrem (tutup kantin, hapus semua soal sulit).</li>
    </ul>
  </div>

  <div class="m-pane soft">
    <div class="m-kicker">UJI CEPAT · PILIH STRATEGI PALING EFEKTIF</div>
    <div class="mini-stem"><b>Masalah:</b> Siswa telat masuk karena tak dengar bel di kantin yang ramai. <b>Syarat:</b> Jangan potong waktu istirahat.</div>
    <div class="sim-box">
      <div class="sim-btns">
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Langgar Syarat" data-msg="Bertentangan langsung dengan syarat soal untuk tidak memperpendek istirahat." onclick="pickSimOption(this)"><span class="sim-key">A</span><span>Memperpendek waktu istirahat agar siswa cepat kembali.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Tambal Gejala" data-msg="Hanya menunda jam mengajar, tidak memperbaiki akar keterlambatan." onclick="pickSimOption(this)"><span class="sim-key">B</span><span>Meminta guru menunggu lebih lama sebelum mengajar.</span></button>
        <button type="button" class="sim-opt" data-verdict="no" data-tag="Ekstrem ✗" data-msg="Solusi berlebihan yang merugikan siswa tanpa menyelesaikan masalah bel." onclick="pickSimOption(this)"><span class="sim-key">C</span><span>Menutup kantin selama jam istirahat berlangsung.</span></button>
        <button type="button" class="sim-opt" data-verdict="ok" data-tag="Paling Efektif ✓" data-msg="Langsung memutus akar masalah (bel tak terdengar) dan 100% patuh syarat istirahat." onclick="pickSimOption(this)"><span class="sim-key">D</span><span>Menambah pengeras suara di area kantin dan koridor.</span></button>
      </div>
      <div class="sim-feedback idle"><span class="sim-fb-tag">Belum Dicek</span><span class="sim-fb-txt">Klik salah satu opsi di atas untuk menguji jawabannya.</span></div>
    </div>
  </div>
</div>
""",
            },
        ],
    },
]
