# -*- coding: utf-8 -*-
"""Halaman Bank Soal Latihan (Bagian 9), Kunci Jawaban (Bagian 10),
Checklist Evaluasi Mengajar (Bagian 11), dan Lembar Referensi Cepat (Bagian 12).
"""
from pages1 import sec, page
from pages2 import box
from questions import Q, LEVEL_NAMES
from svgkit import aeio, nested, compare_invalid


def _render_question(q):
    lvl_badge_col = {1: "blue", 2: "gold", 3: "red"}[q["level"]]
    lvl_label = LEVEL_NAMES[q["level"]]
    stmts_html = "".join(f"<div>{s}</div>" for s in q["statements"])
    extra_html = ""
    if q.get("extra_statements"):
        extra_items = "".join(f"<div>{s}</div>" for s in q["extra_statements"])
        extra_html = (
            '<div class="small" style="margin:1mm 0 .5mm;font-weight:600;color:var(--navy)">'
            'Perhatikan pernyataan-pernyataan berikut:</div>'
            f'<div class="stl" style="border-left-color:var(--gold)">{extra_items}</div>'
        )
    opts_html = ""
    for letter, text in q["options"]:
        is_key = (letter == q["key"])
        cls = ' class="keyopt"' if is_key else ""
        mark = ' <span class="ok" style="font-size:8pt">\u2713</span>' if is_key else ""
        opts_html += f"<div{cls}><b>{letter}.</b><span>{text}{mark}</span></div>"

    dist_items = " &bull; ".join(
        f"<b>Opsi {k}:</b> {v}" for k, v in q["distractors"].items()
    )

    return f'''<div class="qcard">
<div class="qh">
  <span class="qn">SOAL {q["no"]}</span>
  <span class="chip {lvl_badge_col}">{lvl_label}</span>
  <span class="qt">{q["topic"]}</span>
  <span class="qc">Konteks: {q["context"]}</span>
</div>
<div class="qb">
  <div class="stem">{q["stem_intro"]}</div>
  <div class="stl">{stmts_html}</div>
  {extra_html}
  <div class="stem" style="margin-bottom:1mm">{q["question"]}</div>
  <div class="opts">{opts_html}</div>
  <div class="ans">
    <div class="al"><b class="l">Kunci</b><span><span class="kb">{q["key"]}</span> <b>Mengapa valid:</b> {q["why"]}</span></div>
    <div class="al"><b class="l">1. Identify</b><span>{q["identify"]}</span></div>
    <div class="al"><b class="l">2. Connect</b><span>{q["connect"]}</span></div>
    <div class="al"><b class="l">3. Verify</b><span>{q["verify"]}</span></div>
    <div class="al"><b class="l">Pengecoh</b><span class="small">{dist_items}</span></div>
    <div class="al tr"><b class="l">Jebakan Utama</b><span><b class="red">{q["trap"]}</b></span></div>
  </div>
</div>
</div>'''


def qbank_pages():
    pairs = [
        (0, 1, "Level 1 \u2013 Basic (Soal 1\u20132)",
         "Mengidentifikasi struktur premis-konklusi dan menghubungkan pernyataan universal dengan partikular"),
        (2, 3, "Level 2 \u2013 Intermediate (Soal 3\u20134)",
         "Membedakan validitas logis dari kebenaran faktual dan mengevaluasi hubungan antarkelompok"),
        (4, 5, "Level 2 & Level 3 (Soal 5\u20136)",
         "Penalaran kategorik negatif dan penggabungan tiga premis berantai"),
        (6, 7, "Level 3 \u2013 Challenge (Soal 7\u20138)",
         "Membedakan pernyataan yang dapat/tidak dapat disimpulkan serta penalaran partikular negatif"),
    ]
    out = []
    for idx, (i1, i2, sub_title, desc) in enumerate(pairs):
        note = ""
        if idx == 0:
            note = (
                '<div class="box gold" style="margin-bottom:2.2mm;padding:1.8mm 2.8mm">'
                '<div class="small" style="margin:0"><b>Catatan Akademik:</b> '
                'Seluruh 8 soal di bawah ini merupakan soal <b>orisinal</b> yang dikembangkan khusus untuk materi ajar ini '
                '(bukan soal resmi Ruangguru maupun UTBK-SNBT). Setiap kunci jawaban telah divalidasi secara formal.</div></div>'
            )
        body = (
            sec("09", f"Practice Question Bank \u00b7 Bagian {idx+1}/4",
                f"Bank Soal Latihan: {sub_title}", desc)
            + note
            + _render_question(Q[i1])
            + _render_question(Q[i2])
        )
        toc = ("9", "Practice Question Bank", "8 soal orisinal berjenjang (Basic, Intermediate, Challenge) & pembahasan") if idx == 0 else None
        out.append(page("Bank Soal Latihan", body, toc=toc))
    return out


def answer_key_page():
    patterns = {
        1: "P1 (Mayor: Semua M\u2192P) + P2 (Minor: S\u2208M) \u2192 Konklusi (S\u2192P)",
        2: "Semua O adalah T + Sebagian R adalah O \u2192 Sebagian R adalah T",
        3: "Semua M adalah B + Semua K adalah M \u2192 Semua K adalah B (valid \u2260 faktual)",
        4: "Semua F adalah C + Semua J adalah C \u2192 Tidak ada kesimpulan pasti F\u2013J",
        5: "Tidak ada P yang B + Sebagian X adalah P \u2192 Sebagian X bukan B",
        6: "T \u2282 D \u2282 J + Sebagian K adalah T \u2192 Sebagian K adalah J",
        7: "Semua F adalah T + Tidak ada N yang T \u2192 Tidak ada N yang F (\u21d4 Tidak ada F yang N)",
        8: "Semua D adalah S + Sebagian G bukan S \u2192 Sebagian G bukan D",
    }
    traps_short = {
        1: "Mengira urutan kalimat = urutan Mayor\u2013Minor\u2013Konklusi",
        2: "Over-generalisasi 'Sebagian' \u2192 'Semua' & membalik 'Semua'",
        3: "Memilih fakta biologi luar alih-alih mengikuti premis",
        4: "Menyamakan dua kelompok yang hanya berbagi predikat",
        5: "Menyimpulkan 'Semua' dari premis 'Sebagian' + negatif",
        6: "Membalik rantai 3 premis atau menggeneralisasi 'Sebagian'",
        7: "Gagal membedakan E (boleh dibalik) dari A (tak boleh dibalik)",
        8: "Bingung arah partikular negatif & memakai asumsi dunia nyata",
    }
    usage = {
        1: "Pemanasan / struktur premis",
        2: "Pengayaan bila waktu longgar",
        3: "Latihan mandiri kelas (16:30\u201318:00)",
        4: "Penguatan Contoh 2 (predikat sama)",
        5: "Latihan proposisi negatif (E + I)",
        6: "Tantangan rantai 3 premis (PR)",
        7: "Tantangan format I\u2013IV UTBK",
        8: "Tantangan partikular negatif (O)",
    }
    rows = ""
    for q in Q:
        lvl_chip = {1: "blue", 2: "gold", 3: "red"}[q["level"]]
        rows += (
            f'<tr>'
            f'<td class="c mono">Soal {q["no"]}</td>'
            f'<td class="c"><span class="chip {lvl_chip}">L{q["level"]}</span></td>'
            f'<td><b>{q["topic"]}</b><br><span class="small mut">Konteks: {q["context"]}</span></td>'
            f'<td class="c"><span class="kb" style="margin:0">{q["key"]}</span></td>'
            f'<td class="small">{patterns[q["no"]]}</td>'
            f'<td class="small"><b>Jebakan:</b> {traps_short[q["no"]]}<br><span class="mut">Penggunaan: {usage[q["no"]]}</span></td>'
            f'</tr>'
        )

    html = sec("10", "Answer Key & Validation Summary", "Kunci Jawaban dan Ringkasan Validasi",
               "Tabel rekapitulasi kunci jawaban, pola logis, jebakan utama, dan pedoman verifikasi akademik") + f'''
<h2>Tabel Ringkasan Kunci Jawaban</h2>
<table class="tbl compact">
<tr>
  <th class="c" style="width:14mm">No.</th>
  <th class="c" style="width:13mm">Level</th>
  <th style="width:42mm">Subtopik &amp; Konteks</th>
  <th class="c" style="width:13mm">Kunci</th>
  <th style="width:46mm">Pola Penalaran Silogistik</th>
  <th>Jebakan Utama &amp; Penggunaan</th>
</tr>
{rows}
</table>

<h2>Hasil Pemeriksaan Validasi Akademik (Academic Quality Assurance)</h2>
<div class="grid2">
<div class="card top-navy">
  <div class="ct">\u2713 Bebas Ambiguitas &amp; Eksistensi</div>
  <ul class="small" style="margin:0">
    <li>Setiap soal telah diuji dengan pemeriksa model himpunan (<i>model-checker</i>): opsi kunci bernilai <b>pasti benar</b> di seluruh model yang memenuhi premis, sedangkan keempat pengecoh memiliki skenario tandingan.</li>
    <li>Tidak ada soal yang menarik kesimpulan partikular (&ldquo;Sebagian&rdquo;) hanya dari premis-premis universal (&ldquo;Semua&rdquo;), sehingga bebas dari asumsi eksistensi tersembunyi.</li>
  </ul>
</div>
<div class="card top-blue">
  <div class="ct">\u2713 Validitas Logis vs. Kebenaran Faktual</div>
  <ul class="small" style="margin:0">
    <li><b>Soal 3</b> secara khusus menguji kemampuan siswa memisahkan <i>validitas bentuk penalaran</i> dari <i>pengetahuan biologi sehari-hari</i>.</li>
    <li><b>Soal 4</b> memastikan siswa tidak memaksakan kesimpulan ketika dua kelompok hanya berbagi predikat yang sama.</li>
    <li>Seluruh soal murni membahas <b>silogisme kategorik</b> tanpa mencampurkannya dengan logika kondisional (jika\u2013maka).</li>
  </ul>
</div>
</div>

{box("Pedoman Umpan Balik Cepat untuk Guru", "<p class='small' style='margin:0'>Saat membahas jawaban siswa di kelas, selalu minta siswa menyebutkan: <b>(1) Apa term tengahnya?</b> dan <b>(2) Premis mana yang menjamin kata kuantitas (Semua/Sebagian/Tidak ada) pada jawabanmu?</b> Dua pertanyaan singkat ini langsung membongkar 90% kesalahan umum siswa.</p>", "key")}
'''
    return page("Kunci Jawaban", html, toc=("10", "Answer Key", "Tabel ringkasan kunci jawaban, pola logis, dan validasi"))


def checklist_page():
    groups = [
        ("A. AKURASI KONTEN AKADEMIK (CONTENT ACCURACY)", [
            "Menjelaskan silogisme secara tepat sebagai penalaran deduktif (dari premis menuju konklusi yang sahih).",
            "Membedakan peran premis mayor, premis minor, term tengah (penghubung), dan konklusi tanpa tertukar.",
            "Menjelaskan makna kata 'Sebagian' secara akurat (minimal satu anggota, bukan harus setengah atau mayoritas).",
            "Membedakan dengan tegas antara validitas logis (mengikuti premis) dan kebenaran faktual (pengetahuan pribadi).",
            "Menjaga pembahasan tetap pada silogisme kategorik (tidak mencampuradukkan dengan implikasi kondisional 'jika\u2013maka').",
        ]),
        ("B. PENYAMPAIAN MATERI (TEACHING DELIVERY)", [
            "Menyampaikan proposisi sentral dengan jelas: kesimpulan logis harus mengikuti informasi dalam premis.",
            "Menggunakan bahasa Indonesia yang natural, lugas, komunikatif, dan sesuai dengan tingkat siswa SMA/UTBK.",
            "Menghubungkan penjelasan verbal dengan representasi visual (diagram himpunan bersarang & dua lingkaran terpisah).",
            "Memperkenalkan dan memodelkan strategi tiga langkah IDENTIFY \u2013 CONNECT \u2013 VERIFY secara sistematis.",
        ]),
        ("C. INTERAKSI KELAS (STUDENT INTERACTION)", [
            "Membuka sesi dengan pertanyaan pemantik (kasus Rani) yang memancing rasa ingin tahu dan partisipasi cepat.",
            "Menggunakan teknik cek respons cepat di setiap segmen (angkat tangan, tunjuk jari 1/2, jempol atas/bawah).",
            "Menanggapi jawaban siswa yang kurang tepat secara konstruktif menggunakan uji 'skenario tandingan'.",
            "Mencatat atau mengapresiasi siswa yang berpartisipasi pada area Nama Siswa (\u2605) di kolom kiri papan tulis.",
        ]),
        ("D. MANAJEMEN WAKTU 20 MENIT (TIME MANAGEMENT)", [
            "Menjaga durasi pembukaan & pengantar konsep tidak melebihi 5 menit pertama (00:00\u201305:00).",
            "Memberikan porsi waktu utama (4 menit penuh, 08:00\u201312:00) pada perbandingan Contoh Valid vs. Invalid.",
            "Memberikan waktu latihan terbimbing & mandiri (15:00\u201318:00) serta menutup kelas tepat waktu pada menit ke-20.",
        ]),
        ("E. PENGELOLAAN PAPAN TULIS TIGA KOLOM (BOARD MANAGEMENT)", [
            "Menyiapkan garis pemisah 3 kolom, header, identitas, agenda, dan kosakata SEBELUM sesi dimulai.",
            "Konsisten menerapkan kode warna spidol: Hitam (teks/istilah), Biru (judul/poin/konsep), Merah (anotasi/panah/arti/konklusi).",
            "Menulis sambil berbicara (tidak membelakangi siswa dalam diam lebih dari 15 detik) dengan ukuran tulisan terbaca.",
            "Membiarkan papan tulis akhir tetap utuh, bersih, terorganisasi, dan memuat kotak INTI MATERI saat sesi berakhir.",
        ]),
    ]
    rows = ""
    for gtitle, items in groups:
        rows += (
            f'<tr class="grp"><td colspan="2">{gtitle}</td>'
            f'<td class="sc">1</td><td class="sc">2</td><td class="sc">3</td><td class="sc">4</td>'
            f'<td style="width:22mm">Catatan</td></tr>'
        )
        for idx, it in enumerate(items, 1):
            rows += (
                f'<tr><td class="b"><span class="box-sq"></span></td>'
                f'<td>{idx}. {it}</td>'
                f'<td class="sc"><span class="box-sq"></span></td>'
                f'<td class="sc"><span class="box-sq"></span></td>'
                f'<td class="sc"><span class="box-sq"></span></td>'
                f'<td class="sc"><span class="box-sq"></span></td>'
                f'<td></td></tr>'
            )

    html = sec("11", "Teaching Evaluation Checklist", "Daftar Periksa Evaluasi Microteaching",
               "Instrumen observasi mandiri atau rekan sejawat untuk sesi microteaching 20 menit") + f'''
<p class="small mut" style="margin-bottom:2mm"><b>Catatan Penggunaan (Asumsi):</b> Instrumen ini merupakan panduan evaluasi instruksional mandiri untuk membantu guru memeriksa kesiapan dan kualitas penyampaian materi (<i>bukan</i> rubrik penilaian resmi Brain Academy \u2013 Ruangguru). Skala: <b>1</b> = Perlu Perbaikan, <b>2</b> = Cukup, <b>3</b> = Baik, <b>4</b> = Sangat Baik.</p>

<table class="tbl compact cl" style="font-size:8.1pt">
{rows}
</table>

<div class="grid2" style="margin-top:2.5mm">
<div class="card top-navy">
  <div class="ct">Rekapitulasi Skor &amp; Refleksi</div>
  <div class="small">
    <b>Total Skor:</b> ______ / 80 &nbsp;&bull;&nbsp; <b>Persentase:</b> ______ %<br>
    <b>Target Kesiapan Mengajar:</b> \u2265 68 poin (\u2265 85%) dengan seluruh indikator pada Bagian A (Akurasi Konten) minimal bernilai 3.
  </div>
</div>
<div class="card top-gold">
  <div class="ct">Catatan Observer / Refleksi Diri</div>
  <div class="small mut" style="line-height:1.9">
    Kekuatan utama sesi ini: ....................................................................................<br>
    Satu hal yang perlu ditingkatkan: .....................................................................
  </div>
</div>
</div>
'''
    return page("Evaluasi Mengajar", html, toc=("11", "Teaching Evaluation Checklist", "Instrumen evaluasi akurasi, penyampaian, interaksi, waktu, dan papan"))


def quick_reference_page():
    def sm(x, w="26mm"):
        return x.replace("<svg ", f"<svg style='width:{w};height:auto;display:block;margin:0 auto' ", 1)

    html = sec("12", "Quick Reference Sheet", "Lembar Referensi Cepat (1 Halaman)",
               "Ringkasan padat definisi, pola kategorik, rumus rantai logis, strategi 3 langkah, dan kesalahan umum") + f'''
<div class="quote" style="padding:2.5mm 4mm;margin:0 0 2.8mm;font-size:10.4pt">
  <span>PRINSIP UTAMA:</span> &ldquo;Kesimpulan yang logis harus mengikuti informasi dalam premis, bukan sekadar berdasarkan asumsi atau pengetahuan pribadi.&rdquo;
</div>

<div class="grid2">
<div>
  <h2 style="margin-top:0">1. Definisi &amp; Struktur Dasar</h2>
  <table class="tbl compact" style="font-size:8.1pt">
    <tr><th style="width:24mm">Istilah</th><th>Arti Ringkas</th></tr>
    <tr><td><b>Silogisme</b></td><td>Penalaran deduktif (umum \u2192 khusus) yang menarik konklusi dari dua premis.</td></tr>
    <tr><td><b>Premis Mayor</b></td><td>Pernyataan dasar yang bersifat umum (memuat predikat konklusi).</td></tr>
    <tr><td><b>Premis Minor</b></td><td>Pernyataan dasar kedua/khusus (memuat subjek konklusi).</td></tr>
    <tr><td><b>Term Tengah</b></td><td>Kategori penghubung yang muncul di kedua premis, <u>tidak</u> di konklusi.</td></tr>
    <tr><td><b>Konklusi (\u2234)</b></td><td>Kesimpulan akhir yang wajib mengikuti seluruh premis.</td></tr>
    <tr><td><b>Valid (Sahih)</b></td><td>Mustahil premis-premisnya benar tetapi konklusinya salah.</td></tr>
  </table>
  <div class="box plain" style="padding:1.8mm 2.6mm;margin-bottom:2.2mm;text-align:center;font-weight:700;color:var(--navy)">
    Rumus: <span class="blue">Premis 1</span> + <span class="blue">Premis 2</span> <span class="red">\u2192</span> <span class="navy">Konklusi (\u2234)</span>
  </div>
</div>

<div>
  <h2 style="margin-top:0">2. Empat Pernyataan Kategorik (A, E, I, O)</h2>
  <table class="tbl compact" style="font-size:8pt">
    <tr><th class="c" style="width:8mm">Kode</th><th>Struktur</th><th>Arti &amp; Aturan Balik</th><th class="c" style="width:28mm">Visual</th></tr>
    <tr><td class="c"><b>A</b></td><td><b>Semua S adalah P</b></td><td>S \u2282 P.<br><span class="no">\u2717 Tidak boleh dibalik</span></td><td>{sm(aeio("A", 140, 72))}</td></tr>
    <tr><td class="c"><b>E</b></td><td><b>Tidak ada S yang P</b></td><td>S &amp; P terpisah.<br><span class="ok">\u2713 Boleh dibalik</span></td><td>{sm(aeio("E", 140, 72))}</td></tr>
    <tr><td class="c"><b>I</b></td><td><b>Sebagian S adalah P</b></td><td>Min. 1 S di P.<br><span class="ok">\u2713 Boleh dibalik</span></td><td>{sm(aeio("I", 140, 72))}</td></tr>
    <tr><td class="c"><b>O</b></td><td><b>Sebagian S bukan P</b></td><td>Min. 1 S di luar P.<br><span class="no">\u2717 Tidak boleh dibalik</span></td><td>{sm(aeio("O", 140, 72))}</td></tr>
  </table>
</div>
</div>

<h2 style="margin-top:1.5mm">3. Pola Hubungan Premis yang Sering Muncul</h2>
<table class="tbl compact" style="font-size:8.1pt">
  <tr><th style="width:36mm">Nama Pola</th><th>Bentuk Premis</th><th style="width:52mm">Kesimpulan yang Pasti</th><th class="c" style="width:18mm">Status</th></tr>
  <tr><td><b>Rantai Universal</b></td><td>Semua A adalah B + Semua B adalah C</td><td><b>\u2234 Semua A adalah C</b> (A \u2282 B \u2282 C)</td><td class="c"><span class="ok">Valid \u2713</span></td></tr>
  <tr><td><b>Universal + Partikular</b></td><td>Semua B adalah C + Sebagian A adalah B</td><td><b>\u2234 Sebagian A adalah C</b></td><td class="c"><span class="ok">Valid \u2713</span></td></tr>
  <tr><td><b>Negatif + Universal</b></td><td>Tidak ada B yang C + Semua A adalah B</td><td><b>\u2234 Tidak ada A yang C</b></td><td class="c"><span class="ok">Valid \u2713</span></td></tr>
  <tr><td><b>Negatif + Partikular</b></td><td>Tidak ada B yang C + Sebagian A adalah B</td><td><b>\u2234 Sebagian A bukan C</b></td><td class="c"><span class="ok">Valid \u2713</span></td></tr>
  <tr><td><b>Universal + Partikular Negatif</b></td><td>Semua A adalah B + Sebagian C bukan B</td><td><b>\u2234 Sebagian C bukan A</b></td><td class="c"><span class="ok">Valid \u2713</span></td></tr>
  <tr><td><b>Term Tengah di Predikat</b></td><td>Semua A adalah C + Semua B adalah C</td><td><b class="red">Tidak ada kesimpulan pasti A\u2013B</b></td><td class="c"><span class="no">Terbuka \u2717</span></td></tr>
  <tr><td><b>Dua Premis Partikular</b></td><td>Sebagian A adalah B + Sebagian B adalah C</td><td><b class="red">Tidak ada kesimpulan pasti A\u2013C</b></td><td class="c"><span class="no">Terbuka \u2717</span></td></tr>
</table>

<div class="grid2" style="margin-top:2mm">
<div>
  <h2 style="margin-top:0">4. Strategi Tiga Langkah</h2>
  <div class="card top-navy" style="padding:2mm 2.6mm;margin-bottom:1.6mm">
    <div class="small"><b class="navy">1. IDENTIFY (Kenali):</b> Tandai subjek, predikat, dan garisbawahi kata kunci kuantitas (<u>Semua</u>, <u>Tidak ada</u>, <u>Sebagian</u>, <u>bukan</u>).</div>
  </div>
  <div class="card top-blue" style="padding:2mm 2.6mm;margin-bottom:1.6mm">
    <div class="small"><b class="blue">2. CONNECT (Hubungkan):</b> Temukan <b>term tengah</b> dan gambar lingkaran himpunannya. Pastikan term tengah menyambungkan rantai.</div>
  </div>
  <div class="card top-red" style="padding:2mm 2.6mm">
    <div class="small"><b class="red">3. VERIFY (Uji):</b> Uji konklusi dengan <i>skenario tandingan</i>. Tolak segala asumsi atau fakta luar yang tidak tertulis di premis.</div>
  </div>
</div>

<div>
  <h2 style="margin-top:0">5. Tiga Kesalahan Logis yang Wajib Dihindari</h2>
  <div class="card top-red" style="padding:2mm 2.6mm">
    <ol class="small" style="margin:0;padding-left:4.2mm">
      <li style="margin-bottom:1.2mm"><b>Membalik pernyataan universal:</b><br>&ldquo;Semua A adalah B&rdquo; <b class="red">\u2260</b> &ldquo;Semua B adalah A&rdquo;.</li>
      <li style="margin-bottom:1.2mm"><b>Menyamakan kelompok yang berbagi kategori:</b><br>&ldquo;Semua A adalah C&rdquo; &amp; &ldquo;Semua B adalah C&rdquo; <b class="red">\u2260</b> &ldquo;A adalah B&rdquo;.</li>
      <li style="margin-bottom:0"><b>Menambahkan asumsi / pengetahuan pribadi:</b><br>Pernyataan yang benar di dunia nyata tetap <b>invalid</b> bila tidak dapat diturunkan dari premis yang diberikan.</li>
    </ol>
  </div>
</div>
</div>
'''
    return page("Referensi Cepat", html, toc=("12", "Quick Reference Sheet", "Ringkasan 1 halaman: definisi, pola, strategi, dan kesalahan umum"))
