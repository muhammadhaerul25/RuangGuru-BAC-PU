# -*- coding: utf-8 -*-
from svgkit import *
from pages1 import sec, page
from pages2 import syl, box
from board import build_board


def strategy1():
    html = sec("05", "Problem-Solving Strategy", "Strategi IDENTIFY \u2013 CONNECT \u2013 VERIFY", "Tiga langkah yang mudah diingat untuk setiap soal silogisme") + '''
<div class="pipeline">
<div class="p" style="background:#123B5D">IDENTIFY</div><div class="ar">\u2192</div>
<div class="p" style="background:#2878B5">CONNECT</div><div class="ar">\u2192</div>
<div class="p" style="background:#D71920">VERIFY</div>
</div>
<p class="lead" style="text-align:center;margin-bottom:3.4mm"><i>Kenali materinya \u2192 Sambungkan premisnya \u2192 Uji kesimpulannya</i></p>

<div class="step s1"><div class="sn">1</div><div class="sb"><div class="st">IDENTIFY &mdash; Kenali</div>
<ul>
<li><b>Subjek dan kategori utama:</b> siapa/apa saja yang dibicarakan? Beri simbol singkat (K, M, H).</li>
<li><b>Informasi tiap premis:</b> tuliskan sebagai hubungan, misalnya K \u2282 M, M \u2282 H.</li>
<li><b>Kata kunci penting:</b> garisbawahi <u>Semua</u>, <u>Tidak ada</u>, <u>Sebagian</u>, <u>bukan</u>. Kata kunci menentukan arah hubungan.</li>
</ul>
<div class="qk navy">\u2753 Pertanyaan kunci: &ldquo;Ada berapa kategori dan apa yang dikatakan masing-masing premis?&rdquo;</div></div></div>

<div class="step s2"><div class="sn">2</div><div class="sb"><div class="st">CONNECT &mdash; Hubungkan</div>
<ul>
<li><b>Cari term tengah:</b> kategori yang muncul di <i>kedua</i> premis tetapi tidak di konklusi.</li>
<li><b>Tentukan hubungan antarkategori:</b> di dalam, terpisah, atau beririsan; gambar lingkarannya.</li>
<li><b>Telusuri sambungan logis:</b> apakah term tengah benar-benar menyambungkan subjek dengan predikat? Jika term tengah hanya predikat di kedua premis, hubungannya <u>terbuka</u>.</li>
</ul>
<div class="qk blue">\u2753 Pertanyaan kunci: &ldquo;Lewat kategori mana kedua premis bertemu?&rdquo;</div></div></div>

<div class="step s3"><div class="sn">3</div><div class="sb"><div class="st">VERIFY &mdash; Uji</div>
<ul>
<li><b>Uji konklusi yang diusulkan:</b> apakah mengikuti dari <u>kedua</u> premis, bukan salah satu saja?</li>
<li><b>Cari skenario tandingan:</b> adakah gambaran di mana semua premis benar tetapi konklusi salah? Jika ada, tolak.</li>
<li><b>Tolak asumsi:</b> setiap informasi pada konklusi harus dapat ditunjuk ke premis tertentu. Buang pengetahuan pribadi.</li>
</ul>
<div class="qk red">\u2753 Pertanyaan kunci: &ldquo;Premis nomor berapa yang menjamin kata-kata dalam konklusi ini?&rdquo;</div></div></div>

<h2>Tabel Keputusan Cepat</h2>
<table class="tbl compact">
<tr><th style="width:50mm">Jika Anda melihat\u2026</th><th>Kemungkinan hasil</th></tr>
<tr><td>Rantai &ldquo;Semua A \u2192 B&rdquo; dan &ldquo;Semua B \u2192 C&rdquo;</td><td>Valid: <b>Semua A adalah C</b>. Kebalikannya (Semua C adalah A) tidak valid.</td></tr>
<tr><td>&ldquo;Semua B \u2192 C&rdquo; dan &ldquo;Sebagian A adalah B&rdquo;</td><td>Valid: <b>Sebagian A adalah C</b> (tetap &ldquo;sebagian&rdquo;).</td></tr>
<tr><td>&ldquo;Tidak ada B yang C&rdquo; dan &ldquo;Semua A adalah B&rdquo;</td><td>Valid: <b>Tidak ada A yang C</b>.</td></tr>
<tr><td>Dua premis dengan term tengah sebagai <i>predikat</i> kedua-duanya (Semua A adalah C; Semua B adalah C)</td><td><b>Tidak ada kesimpulan pasti</b> tentang A dan B.</td></tr>
<tr><td>Dua premis &ldquo;Sebagian\u2026&rdquo; (Sebagian A adalah B; Sebagian B adalah C)</td><td><b>Tidak ada kesimpulan pasti</b> tentang A dan C.</td></tr>
</table>
'''
    return page("Strategi Penyelesaian", html, toc=("5", "Problem-Solving Strategy", "Identify \u2013 Connect \u2013 Verify dan contoh terapan"))


def strategy2():
    d = nested(["Teliti", "Menyukai logika", "Klub coding"], 270, 170, colors=[NAVY, BLUE, RED])
    html = sec("05", "Problem-Solving Strategy", "Contoh Terapan Tiga Langkah", "Satu soal dikerjakan utuh dengan IDENTIFY \u2013 CONNECT \u2013 VERIFY") + f'''
<div class="box plain" style="border-left-color:#123B5D"><div class="bt">Soal (konteks: pendidikan)</div>
<div class="syl" style="margin:1mm 0 1.6mm"><div class="r"><span class="t">Premis 1</span><span>Semua siswa klub coding menyukai logika.</span></div>
<div class="r"><span class="t">Premis 2</span><span>Semua siswa yang menyukai logika adalah siswa yang teliti.</span></div></div>
<p style="margin:0">Manakah kesimpulan yang <b>valid</b>?<br>
<b>(1)</b> Semua siswa klub coding adalah siswa yang teliti.<br>
<b>(2)</b> Semua siswa yang teliti adalah anggota klub coding.</p></div>

<div class="step s1"><div class="sn">1</div><div class="sb"><div class="st">IDENTIFY</div>
<ul>
<li>Kategori: <b>K</b> = siswa klub coding, <b>L</b> = menyukai logika, <b>T</b> = siswa yang teliti.</li>
<li>Premis 1: <b>K \u2282 L</b>. Premis 2: <b>L \u2282 T</b>.</li>
<li>Kata kunci: &ldquo;<u>Semua</u>&rdquo; pada kedua premis (tidak ada &ldquo;sebagian&rdquo; atau &ldquo;tidak ada&rdquo;).</li>
<li>Kandidat konklusi: (1) K \u2282 T; (2) T \u2282 K.</li>
</ul></div></div>

<div class="step s2"><div class="sn">2</div><div class="sb"><div class="st">CONNECT</div>
<div class="grid2" style="align-items:center">
<ul>
<li>Term tengah: <b>&ldquo;menyukai logika&rdquo; (L)</b>. Ia muncul di kedua premis dan tidak di konklusi.</li>
<li>L adalah predikat di Premis 1 dan subjek di Premis 2, sehingga <b>menyambung</b> rantai.</li>
<li>Rantai: <b class="red">K</b> \u2282 <b class="blue">L</b> \u2282 <b class="navy">T</b>, maka K \u2282 T.</li>
</ul>
<div>{d}</div>
</div></div></div>

<div class="step s3"><div class="sn">3</div><div class="sb"><div class="st">VERIFY</div>
<table class="tbl compact" style="margin:0 0 1.2mm">
<tr><th style="width:30mm">Kandidat</th><th>Uji skenario tandingan</th><th style="width:22mm" class="c">Status</th></tr>
<tr><td><b>(1)</b> K \u2282 T</td><td>Bisakah ada siswa klub coding yang tidak teliti? Tidak: K di dalam L, L di dalam T.</td><td class="c"><span class="ok">Valid \u2713</span></td></tr>
<tr><td><b>(2)</b> T \u2282 K</td><td>Bisakah ada siswa teliti yang bukan anggota klub coding? Bisa (T lebih luas dari K). Ini <b>membalik rantai</b>.</td><td class="c"><span class="no">Invalid \u2717</span></td></tr>
</table>
<div class="qk red">Jawaban: <b>(1)</b>. Setiap kata pada konklusi dapat ditunjuk ke premis: K di P1, T di P2, dihubungkan oleh L.</div></div></div>

{box("Pola yang bisa dibawa pulang", "<p class='small' style='margin:0'>Soal \u2018pilih kesimpulan yang valid\u2019 hampir selalu menyediakan <b>satu jawaban yang mengikuti rantai</b> dan beberapa <b>pengecoh yang membalik arah, menggeneralisasi, atau menambah informasi</b>. VERIFY adalah langkah yang membuang pengecoh.</p>", "gold")}
'''
    return page("Strategi Penyelesaian", html)


# ====================================================================== WHITEBOARD
def wb1():
    board = build_board(True)
    html = sec("06", "Whiteboard Blueprint", "Mockup Papan Tulis Lengkap", "Kondisi akhir papan pada menit ke-20, dengan nomor urutan menulis") + f'''
<div style="margin:-1mm 0 0"><div class="legend">
<span><span class="bdg b">B1</span> Sebelum kelas</span>
<span><span class="bdg l">1</span> Ditulis langsung (urutan)</span>
<span><span class="bdg a">A</span> Setelah kelas</span>
<span class="mut small">\u2022 Putar halaman 90\u00b0 berlawanan arah jarum jam agar papan terbaca.</span></div></div>
<div class="rot">{board}</div>
'''
    return page("Whiteboard Blueprint", html, toc=("6", "Whiteboard Blueprint", "Mockup tiga kolom, spesifikasi kolom, konvensi warna"))


def wb2():
    html = sec("06", "Whiteboard Blueprint", "Struktur, Proporsi, dan Konvensi Warna", "Cara memindahkan mockup ke papan tulis fisik") + f'''
<h2>Struktur Papan</h2>
<div class="colbar"><div style="flex:24.4;background:#2878B5">KIRI \u00b7 Info Kelas & Agenda<br><span style="font-weight:500">\u2248 24%</span></div><div style="flex:48.9;background:#123B5D">TENGAH \u00b7 Materi Utama<br><span style="font-weight:500">\u2248 49% (terlebar)</span></div><div style="flex:26.7;background:#D71920">KANAN \u00b7 Kosakata<br><span style="font-weight:500">\u2248 27%</span></div></div>
<p class="small mut">Garis vertikal tebal berwarna hitam / navy memisahkan tiga kolom. <b>Satu garis horizontal tebal</b> memisahkan header (tinggi \u2248 14% papan) dari area utama. Kolom kiri tersempit, kolom tengah terlebar, kolom kanan berukuran sedang. Bingkai papan berwarna perak/abu metalik.</p>
<table class="tbl compact">
<tr><th style="width:46mm">Ukuran (asumsi papan 240 \u00d7 120 cm)</th><th>Kiri</th><th>Tengah</th><th>Kanan</th><th>Header</th></tr>
<tr><td>Perkiraan dimensi</td><td class="c">\u2248 58 cm</td><td class="c">\u2248 117 cm</td><td class="c">\u2248 64 cm</td><td class="c">\u2248 17 cm tinggi</td></tr>
</table>
<p class="small mut" style="margin-top:-1.4mm"><b>Asumsi:</b> ukuran papan 240 \u00d7 120 cm. Jika ukuran papan berbeda, pertahankan <i>proporsi</i> (24 : 49 : 27) dan sesuaikan tinggi huruf secara proporsional.</p>

<h2>Konvensi Warna Spidol</h2>
<table class="tbl compact">
<tr><th style="width:26mm">Warna</th><th>Dipakai untuk</th><th style="width:60mm">Di papan ini</th></tr>
<tr><td><span class="mk" style="background:#1b1b1f"></span><b>Hitam</b></td><td>Teks umum, premis, istilah kosakata, garis tipis, isi latihan.</td><td>Kalimat contoh, istilah (Silogisme, Premis\u2026)</td></tr>
<tr><td><span class="mk" style="background:#1c5fd0"></span><b>Biru</b></td><td>Judul utama, konsep penting, nomor poin, nama kotak strategi.</td><td>SILOGISME, 1\u20134, IDENTIFY\u2026</td></tr>
<tr><td><span class="mk" style="background:#d71920"></span><b>Merah</b></td><td>Penekanan, anotasi, terjemahan/arti, panah, konklusi kunci.</td><td>\u2234, \u2713, \u2717, arti kosakata, panah, coretan</td></tr>
<tr><td><span class="mk" style="background:#0d2240"></span><b>Navy/hitam tebal</b></td><td>Garis pemisah kolom dan header (pakai penggaris).</td><td>Pemisah 3 kolom & header</td></tr>
</table>

<h2>Hierarki Tulisan</h2>
<table class="tbl compact">
<tr><th style="width:36mm">Level</th><th style="width:28mm">Tinggi huruf*</th><th>Penerapan</th></tr>
<tr><td><b>Judul utama</b></td><td class="c">\u2248 9\u201310 cm</td><td>&ldquo;SILOGISME&rdquo; (biru, tengah, digarisbawahi merah).</td></tr>
<tr><td><b>Subjudul</b></td><td class="c">\u2248 4\u20135 cm</td><td>KOSAKATA, Pertanyaan Pembuka, Agenda Belajar, CONTOH 1/2, LATIHAN.</td></tr>
<tr><td><b>Contoh (menonjol)</b></td><td class="c">\u2248 3,5 cm</td><td>Kalimat premis dan konklusi pada Contoh 1 & 2.</td></tr>
<tr><td><b>Penjelasan (padat)</b></td><td class="c">\u2248 2,5\u20133 cm</td><td>Label, pola A\u2013E\u2013I\u2013O, anotasi, isi agenda.</td></tr>
<tr><td><b>Kosakata</b></td><td class="c">\u2248 3 cm</td><td>Istilah hitam, arti merah, baris pendek dan sejajar (Istilah : Arti).</td></tr>
</table>
<p class="small mut" style="margin-top:-1.4mm">*Untuk papan 240 \u00d7 120 cm; terbaca dari barisan belakang sekitar 6\u20138 m. Tinggi huruf adalah rekomendasi (asumsi), bukan standar resmi.</p>

<h2>Referensi Visual dan Lingkungan</h2>
<ul class="small">
<li>Dinding kelas berwarna <b>turquoise dan putih</b>; penghapus <b>hijau kecil</b> di pojok kanan bawah ledge papan; bingkai perak/abu metalik. Elemen ini hanya <i>referensi visual</i> pada mockup dan tidak mempengaruhi isi pembelajaran.</li>
<li>Pada foto kelas yang diambil dari sudut samping, papan tampak sedikit miring (perspektif). Mockup di sini ditampilkan <b>frontal</b> agar teks tetap terbaca dan dapat dicetak.</li>
<li>Penghapus hijau diletakkan di ledge kanan bawah agar mudah dijangkau, tetapi <b>jangan dipakai</b> selama sesi kecuali ada kesalahan penulisan.</li>
</ul>
'''
    return page("Whiteboard Blueprint", html)


def _spec_table(rows):
    tr = ""
    for code, el, text, color, order, ann in rows:
        tr += f'<tr><td class="c mono">{code}</td><td><b>{el}</b></td><td>{text}</td><td>{color}</td><td>{order}</td><td>{ann}</td></tr>'
    return ('<table class="tbl compact" style="font-size:8pt"><tr><th class="c" style="width:9mm">No.</th><th style="width:21mm">Elemen</th>'
            '<th>Teks persis yang ditulis</th><th style="width:22mm">Warna</th><th style="width:25mm">Urutan & waktu</th><th style="width:30mm">Anotasi / panah</th></tr>' + tr + '</table>')


def wb3():
    left = [
        ("L1", "Tanggal (header)", "<b>Tanggal: ..../..../20..</b> &mdash; isi dengan tanggal mengajar, tulisan tangan.", "Biru tebal", "<span class='bdg b'>B2</span> Sebelum kelas \u00b7 \u224820 dtk", "Opsional: garis bawah tipis merah."),
        ("L2", "Identitas guru", "<b>Hari, Tgl : ........</b><br><b>Guru : Kak ........</b><br>lalu garis pemisah horizontal tipis.", "Hitam", "<span class='bdg b'>B2</span> Sebelum kelas \u00b7 \u224830 dtk", "Garis tipis hitam sepanjang kolom."),
        ("L3", "Pertanyaan pembuka", "<b>Pertanyaan Pembuka</b> (label)<br>&ldquo;Semua dokter adalah lulusan kedokteran. Rani adalah lulusan kedokteran. Apakah pasti Rani seorang dokter?&rdquo;<br><b>Pasti? \u2192 cek premisnya!</b>", "Label merah; kalimat hitam; catatan merah", "<span class='bdg l'>1b</span> Langsung \u00b7 00:20\u201301:00 (40 dtk)", "Garis bawah merah pada label; panah \u2192 pada catatan."),
        ("L4", "Agenda belajar", "<b>Agenda Belajar</b><br>1. Memahami silogisme<br>2. Mengenali pola logis<br>3. Menentukan kesimpulan yang valid", "Judul biru; nomor biru; isi hitam", "<span class='bdg b'>B4</span> Sebelum kelas \u00b7 \u224845 dtk", "Garis bawah biru; centang merah \u2713 per butir saat penutup (opsional)."),
        ("L5", "Area nama siswa", "\u2605 <b>Nama Siswa</b><br>Kotak berisi <b>tiga kolom kecil</b> yang dibiarkan kosong (placeholder). Nama diisi saat kelas berlangsung.", "Bintang merah; teks & kotak hitam", "<span class='bdg b'>B5</span> Sebelum kelas \u00b7 \u224830 dtk", "Garis putus-putus tipis sebagai baris nama."),
    ]
    right = [
        ("R1", "Judul kolom", "<b>KOSAKATA</b><br><b>(Vocabulary)</b> kecil di bawahnya.", "Biru tebal; (Vocabulary) merah", "<span class='bdg b'>B3</span> Sebelum kelas \u00b7 \u224815 dtk", "Garis bawah merah tebal."),
        ("R2", "Daftar kosakata (7 baris)", "Silogisme : Penalaran deduktif<br>Premis : Pernyataan dasar<br>Mayor : Premis utama<br>Minor : Premis kedua<br>Konklusi : Kesimpulan<br>Valid : Sahih<br>Deduktif : Umum ke khusus", "<b>Istilah &amp; titik dua: hitam</b><br><b class='red'>Arti: merah</b>", "<span class='bdg b'>B3</span> Sebelum kelas \u00b7 \u22482,5 mnt", "Titik dua sejajar vertikal; garis putus-putus tipis antarbaris."),
        ("R3", "Catatan simbol", "<b>\u2234 = maka / jadi</b>", "Merah", "<span class='bdg b'>B3</span> Sebelum kelas \u00b7 \u224810 dtk", "\u2014"),
        ("R4", "Inti materi (penutup)", "<b>INTI MATERI</b><br>Kesimpulan logis HARUS mengikuti PREMIS, bukan asumsi atau pengetahuan pribadi.<br>(dalam kotak)", "Judul merah; teks biru; PREMIS bergaris bawah merah; kotak merah (sorot emas opsional)", "<span class='bdg a'>A</span> Setelah kelas \u00b7 18:00\u201319:00 (60 dtk)", "Kotak merah tebal; tanda tangan akhir sesi."),
    ]
    html = sec("06", "Whiteboard Blueprint", "Spesifikasi Kolom Kiri dan Kanan", "Teks persis, warna spidol, urutan & waktu, serta anotasi") + f'''
<h2>Kolom Kiri \u2014 Informasi Kelas dan Agenda Belajar</h2>
<p class="small mut" style="margin-bottom:1.5mm">Kolom tersempit. Berisi identitas kelas, pertanyaan pembuka, agenda, dan area nama siswa. Header memuat tanggal mengajar tulisan tangan.</p>
{_spec_table(left)}
<h2>Kolom Kanan \u2014 Kosakata Pendukung</h2>
<p class="small mut" style="margin-bottom:1.5mm">Kolom berukuran sedang. Daftar pendek, sejajar, format <b>Istilah : Arti</b>. Sisi kiri (istilah) hitam; sisi kanan (arti) merah.</p>
{_spec_table(right)}
{box("Catatan kelayakan", "<p class='small' style='margin:0'>Seluruh isi kolom kiri dan kanan, kecuali <b>pertanyaan pembuka (L3)</b> dan <b>kotak Inti Materi (R4)</b>, sudah tertulis sebelum siswa masuk. Dengan begitu, waktu menulis langsung 20 menit hanya dipakai untuk konten yang berkembang bersama penjelasan.</p>", "gold")}
'''
    return page("Whiteboard Blueprint", html)


def wb4():
    mid = [
        ("C1", "Judul utama", "<b>SILOGISME</b> (huruf besar, tengah, digarisbawahi).", "Biru tebal; garis bawah merah", "<span class='bdg l'>1a</span> 00:00\u201300:20 (20 dtk)", "Garis bawah tebal merah; tulis di header tengah."),
        ("C2", "Empat konsep utama", "1. Pengertian Silogisme \u00b7 2. Premis &amp; Kesimpulan<br>3. Pola Penalaran \u00b7 4. Strategi Penyelesaian", "Nomor biru; teks hitam", "<span class='bdg l'>2</span> 02:00\u201303:15 (\u224840 dtk)", "Tunjuk tiap butir sambil menyebutkan; tak perlu penjelasan tertulis."),
        ("C3", "Rumus dasar", "<b>Premis 1 + Premis 2 \u2192 Konklusi</b><br>(deduktif: umum \u2192 khusus)", "Hitam tebal (+ garis bawah biru); \u2192 merah; Konklusi biru; catatan merah", "<span class='bdg l'>2</span> 03:15\u201304:30 (\u224835 dtk)", "Panah merah \u2192; garis bawah biru di bawah rumus."),
        ("C4", "Pola A \u00b7 E \u00b7 I \u00b7 O", "A: Semua S adalah P \u00b7 E: Tidak ada S yang P<br>I: Sebagian S adalah P \u00b7 O: Sebagian S bukan P", "Hitam (kode boleh biru)", "<span class='bdg l'>3</span> 05:00\u201306:00 (60 dtk)", "Garis bawah merah pada kata Semua / Tidak ada / Sebagian."),
        ("C5", "Contoh 1 (valid)", "<b>CONTOH 1: VALID \u2713</b><br>Semua kucing adalah mamalia.<br>Semua mamalia adalah hewan.<br>\u2234 Semua kucing adalah hewan.<br>+ diagram himpunan bersarang Hewan \u2283 Mamalia \u2283 Kucing", "Judul biru; kalimat hitam; \u2234 &amp; \u2713 merah; diagram biru/hitam/merah", "<span class='bdg l'>3</span> Premis + diagram 06:00\u201307:15<br><span class='bdg l'>4</span> Label & panah 07:15\u201308:00<br><span class='bdg l'>5</span> Konklusi 08:00\u201308:40", "Panah merah \u2192 &lsquo;Premis Mayor&rsquo;, &lsquo;Premis Minor&rsquo;, &lsquo;Konklusi \u2713&rsquo;; garis bawah <b>Semua</b> (merah) dan <b>mamalia</b> (biru; term tengah)."),
        ("C6", "Contoh 2 (invalid)", "<b>CONTOH 2: INVALID \u2717</b><br>Semua kucing adalah mamalia.<br>Semua anjing adalah mamalia.<br>\u2234 Semua kucing adalah anjing.<br>Term tengah sama \u2260 kelompok sama!", "Judul biru; kalimat hitam; coretan, \u2717 &amp; anotasi merah", "<span class='bdg l'>6</span> 08:40\u201310:30 (110 dtk)", "Coret konklusi dengan garis merah; diagram dua lingkaran terpisah dan tanda &lsquo;?&rsquo;."),
        ("C7", "Strategi", "<b>IDENTIFY \u2192 CONNECT \u2192 VERIFY</b><br>(tiga kotak; di bawah tiap kotak kata kunci: subjek &amp; kata kunci / cari term tengah / uji kesimpulan)", "Nama langkah biru; kata kunci hitam; panah merah", "<span class='bdg l'>7</span> 12:00\u201313:00 (60 dtk)", "Panah merah antar kotak; tunjuk saat menerapkan ke Contoh 2."),
        ("C8", "Area latihan", "<b>LATIHAN</b> &mdash; Mana yang valid?<br>P1: Semua barista adalah pekerja kafe.<br>P2: Semua pekerja kafe dapat membuat kopi.<br>a) Semua barista dapat membuat kopi.<br>b) Semua yang dapat membuat kopi adalah barista.", "Judul merah; premis hitam; pilihan biru", "<span class='bdg l'>8</span> 15:00\u201315:50 (50 dtk)", "Lingkari jawaban a) dengan merah; tulis alasan singkat (CONNECT) di samping."),
    ]
    html = sec("06", "Whiteboard Blueprint", "Spesifikasi Kolom Tengah", "Kolom terlebar dan area instruksional utama") + f'''
<p class="small mut" style="margin-bottom:1.5mm">Susunan dari atas ke bawah: judul \u2192 empat konsep \u2192 rumus \u2192 pola A\u2013E\u2013I\u2013O \u2192 dua contoh yang kontras \u2192 strategi \u2192 area latihan. Area latihan dipesan di bagian bawah (\u2248 18% tinggi area utama), cukup untuk satu soal dan jawaban siswa.</p>
{_spec_table(mid)}
{box("Cara membaca label pada contoh", "<div class='grid3'><div><b>Premis Mayor</b><br><span class='small'>Premis umum (baris pertama). Memuat predikat konklusi.</span></div><div><b>Premis Minor</b><br><span class='small'>Premis kedua. Memuat subjek konklusi (atau menyambungkan).</span></div><div><b>Konklusi \u2713 / \u2717</b><br><span class='small'>Hasil penalaran dan status validitasnya.</span></div></div>", "plain")}
'''
    return page("Whiteboard Blueprint", html)


# ====================================================================== BOARD GUIDE
def bg1():
    def li(items):
        return "<ul class='small' style='margin:0;padding-left:4.4mm'>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

    before = [
        ("B1", "Gambar <b>dua garis vertikal tebal</b> (hitam/navy) memakai penggaris \u2192 tiga kolom: kiri \u2248 24%, tengah \u2248 49%, kanan \u2248 27%. Gambar <b>satu garis horizontal tebal</b> sebagai pemisah header (\u2248 14% tinggi papan)."),
        ("B2", "Tulis <b>tanggal</b> (header kiri), lalu <b>hari/tanggal</b> dan <b>nama guru</b>, dan garis pemisah tipis."),
        ("B3", "Tulis seluruh <b>kosakata</b> di kolom kanan (hitam: istilah; merah: arti), lengkap dengan &ldquo;\u2234 = maka / jadi&rdquo;."),
        ("B4", "Tulis <b>Agenda Belajar</b> (3 butir) di kolom kiri."),
        ("B5", "Gambar kotak <b>area nama siswa</b> (\u2605 + tiga kolom kecil, kosong)."),
        ("\u25a1", "<b>Sisakan ruang kosong</b> untuk judul, contoh, strategi, dan latihan di kolom tengah. Jangan menulis apa pun di sana."),
    ]
    during = [
        ("1", "00:00\u201301:00", "Tulis <b>SILOGISME</b> lalu <b>pertanyaan pembuka</b> di kolom kiri.", "&ldquo;Mari kita lihat apakah pasti&hellip;&rdquo;"),
        ("2", "02:00\u201304:30", "Tulis <b>4 konsep</b> dan definisi/rumus <b>Premis 1 + Premis 2 \u2192 Konklusi</b>.", "&ldquo;Premis adalah\u2026 konklusi adalah\u2026&rdquo;"),
        ("3", "05:00\u201307:15", "Tulis pola A\u2013E\u2013I\u2013O, lalu <b>Premis 1 dan Premis 2</b> Contoh 1 dan gambar diagram bersarang.", "&ldquo;Kucing masuk mamalia, mamalia masuk hewan.&rdquo;"),
        ("4", "07:15\u201308:00", "Tambahkan <b>panah merah, label Mayor/Minor, garis bawah</b> kata kunci.", "&ldquo;Perhatikan kata Semua dan term tengah.&rdquo;"),
        ("5", "08:00\u201308:40", "Tulis <b>konklusi valid</b> (\u2234 \u2026) dan tanda \u2713.", "&ldquo;Kesimpulan ini terikat kedua premis.&rdquo;"),
        ("6", "08:40\u201310:30", "Tulis <b>Contoh 2 (invalid)</b>, coret konklusi, anotasi, diagram terpisah.", "&ldquo;Bisakah premis benar tapi kesimpulan salah?&rdquo;"),
        ("7", "12:00\u201313:00", "Tulis <b>IDENTIFY \u2192 CONNECT \u2192 VERIFY</b> beserta kata kunci.", "&ldquo;Tiga langkah supaya tidak menebak.&rdquo;"),
        ("8", "15:00\u201315:50", "Tulis <b>soal latihan</b> di area LATIHAN.", "&ldquo;Silakan jawab dengan jari 1 atau 2.&rdquo;"),
    ]
    dr = "".join(f"<tr><td class='c'><span class='bdg l'>{n}</span></td><td class='mono'>{t}</td><td>{a}</td><td class='small'><i>{s}</i></td></tr>" for n, t, a, s in during)
    br = "".join(f"<tr><td class='c'><span class='bdg b'>{n}</span></td><td>{t}</td></tr>" for n, t in before)
    html = sec("07", "Board-Writing Guide", "Panduan Menulis di Papan", "Pembagian jelas antara persiapan dan penulisan langsung") + f'''
<div class="grid2" style="grid-template-columns:1fr;gap:0">
<h2><span class="chip">SEBELUM KELAS</span>&nbsp; Persiapan (\u2248 6\u20138 menit, tanpa siswa)</h2>
<table class="tbl compact"><tbody>{br}</tbody></table>

<h2><span class="chip gold">SELAMA KELAS</span>&nbsp; Ditulis langsung bersama penjelasan</h2>
<table class="tbl compact"><tr><th class="c" style="width:10mm">No.</th><th style="width:24mm">Waktu</th><th>Tindakan di papan</th><th style="width:50mm">Narasi pendamping</th></tr>{dr}</table>

<h2><span class="chip red">SETELAH KELAS</span>&nbsp; Penutup (18:00\u201320:00)</h2>
<table class="tbl compact"><tbody>
<tr><td class='c'><span class='bdg a'>A</span></td><td>Tulis <b>kotak Inti Materi</b> di kolom kanan bawah (merah/biru): &ldquo;Kesimpulan logis HARUS mengikuti PREMIS, bukan asumsi atau pengetahuan pribadi.&rdquo; Garis bawahi <b>PREMIS</b> dengan merah.</td></tr>
<tr><td class='c'><span class='bdg a'>A</span></td><td>Centang (\u2713 merah) tiga butir Agenda Belajar. <b>Jangan menghapus</b> apa pun; biarkan papan utuh dan rapi sebagai ringkasan visual.</td></tr>
<tr><td class='c'><span class='bdg a'>A</span></td><td>Rapikan alat (spidol, penggaris) dan pastikan tulisan terbaca dari barisan belakang.</td></tr>
</tbody></table>
</div>
'''
    return page("Panduan Menulis di Papan", html, toc=("7", "Board-Writing Guide", "Sebelum, selama, dan setelah kelas; waktu menulis"))


def bg2():
    sched = [
        ("Sebelum kelas", "B1\u2013B5", "Garis kolom & header, tanggal, identitas, kosakata, agenda, area nama", "Semua kolom", "Hitam, biru, merah", "\u2248 6\u20138 mnt (di luar sesi)"),
        ("00:00\u201300:20", "1a", "Judul SILOGISME", "Tengah (header)", "Biru + garis merah", "20 dtk"),
        ("00:20\u201301:00", "1b", "Pertanyaan pembuka + catatan", "Kiri", "Hitam + merah", "40 dtk"),
        ("02:00\u201304:30", "2", "4 konsep + rumus", "Tengah", "Biru, hitam, merah", "75 dtk"),
        ("05:00\u201306:00", "3", "Pola A\u2013E\u2013I\u2013O", "Tengah", "Hitam", "60 dtk"),
        ("06:00\u201307:15", "3", "Premis Contoh 1 + diagram bersarang", "Tengah", "Hitam, biru, merah", "75 dtk"),
        ("07:15\u201308:00", "4", "Label, panah, garis bawah", "Tengah", "Merah, biru", "45 dtk"),
        ("08:00\u201308:40", "5", "Konklusi valid + \u2713", "Tengah", "Hitam tebal + merah", "40 dtk"),
        ("08:40\u201310:30", "6", "Contoh 2 + coretan + diagram", "Tengah", "Hitam, biru, merah", "110 dtk"),
        ("12:00\u201313:00", "7", "Tiga kotak strategi", "Tengah", "Biru, hitam, merah", "60 dtk"),
        ("15:00\u201315:50", "8", "Soal latihan", "Tengah", "Hitam, biru, merah", "50 dtk"),
        ("18:00\u201319:00", "A", "Kotak Inti Materi + centang agenda", "Kanan, kiri", "Merah, biru", "60 dtk"),
    ]
    tr = "".join(f"<tr><td class='mono'>{a}</td><td class='c'>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td class='c'>{f}</td></tr>" for a, b, c, d, e, f in sched)
    html = sec("07", "Board-Writing Guide", "Waktu Menulis dan Anotasi", "Urutan, durasi, dan katalog panah/anotasi yang konsisten") + f'''
<h2>Jadwal Menulis Langsung</h2>
<table class="tbl compact">
<tr><th style="width:26mm">Waktu</th><th class="c" style="width:12mm">Kode</th><th>Aktivitas di papan</th><th style="width:25mm">Kolom</th><th style="width:30mm">Warna</th><th class="c" style="width:22mm">Durasi</th></tr>
{tr}
<tr><td colspan="5" style="text-align:right"><b>Total menulis langsung (di dalam 20 menit)</b></td><td class="c"><b>\u2248 635 dtk (\u2248 10,6 mnt)</b></td></tr>
</table>
<p class="small mut" style="margin-top:-1.6mm">Tulis sambil berbicara. Sisa \u2248 9,4 menit digunakan untuk dialog, tanya jawab, dan latihan siswa.</p>

<h2>Katalog Panah dan Anotasi</h2>
<table class="tbl compact">
<tr><th style="width:36mm">Jenis</th><th style="width:34mm">Bentuk</th><th style="width:20mm">Warna</th><th>Dipakai untuk</th></tr>
<tr><td><b>Panah lurus pendek</b></td><td>\u2192</td><td class="red">Merah</td><td>Menghubungkan baris premis dengan labelnya (Premis Mayor / Minor / Konklusi), dan tanda \u2192 pada rumus.</td></tr>
<tr><td><b>Garis bawah kata kunci</b></td><td>_____</td><td><span class="red">Merah</span> / <span class="blue">biru</span></td><td>Merah di bawah <b>Semua / Tidak ada / Sebagian</b>; biru di bawah <b>term tengah</b> (mamalia).</td></tr>
<tr><td><b>Coretan konklusi</b></td><td>\u2501\u2501\u2501</td><td class="red">Merah</td><td>Menandai konklusi invalid pada Contoh 2, plus \u2717.</td></tr>
<tr><td><b>Tanda sahih</b></td><td>\u2713</td><td class="red">Merah</td><td>Konklusi valid (Contoh 1) dan centang agenda.</td></tr>
<tr><td><b>Tanda tanya diagram</b></td><td>?</td><td class="red">Merah</td><td>Di antara lingkaran kucing dan anjing: hubungan tidak ditentukan premis.</td></tr>
<tr><td><b>Kotak penekanan</b></td><td>\u25ad</td><td class="red">Merah</td><td>Inti Materi (kolom kanan bawah); area latihan memakai garis putus-putus navy.</td></tr>
<tr><td><b>Garis pemisah</b></td><td>\u2501\u2501</td><td>Navy / hitam tebal</td><td>Tiga kolom dan header; gunakan penggaris sebelum kelas.</td></tr>
</table>

<h2>Daftar Perlengkapan</h2>
<div class="grid3">
<div class="card top-navy"><div class="ct">Spidol</div><p class="small" style="margin:0">Hitam tebal & sedang, biru tebal, merah tebal, cadangan tiap warna. Spidol navy opsional untuk garis pemisah.</p></div>
<div class="card top-blue"><div class="ct">Alat bantu</div><p class="small" style="margin:0">Penggaris panjang \u2265 1,2 m, penunjuk (atau jari), penghapus kecil, jam atau pengatur waktu di meja.</p></div>
<div class="card top-red"><div class="ct">Kartu soal</div><p class="small" style="margin:0">Cetak Soal 3 (latihan mandiri) dan pertanyaan cek cepat sebagai kartu pegangan guru.</p></div>
</div>
{box("Menjaga papan tetap layak 20 menit", "<ul class='small' style='margin:0'><li>Seluruh konten di kolom kiri dan kanan sudah tertulis sebelum siswa datang; hanya kolom tengah yang berkembang.</li><li>Gunakan huruf blok dan singkatan seperlunya (\u2234, \u2713, \u2717, \u2260) untuk menghemat waktu tulis.</li><li>Bila waktu mepet, hapus lebih dulu <i>anotasi</i> yang opsional (diagram contoh 2 dan catatan kecil); jangan hapus premis dan konklusi.</li></ul>", "gold")}
'''
    return page("Panduan Menulis di Papan", html)


# ====================================================================== WORKED EXAMPLES
def we_card(no, title, prem, cand, ident, conn, ver, diag, verdict, verdict_kind="ok"):
    pr = "".join(f'<div class="r"><span class="t">{a}</span><span>{b}</span></div>' for a, b in prem)
    cd = "".join(f"<li>{c}</li>" for c in cand)
    return f'''<div class="seg" style="margin-bottom:3mm"><div class="sh"><span class="tm">Contoh {no}</span><span class="nm">{title}</span></div>
<div style="padding:2.2mm 3mm">
<div class="grid2" style="grid-template-columns:1.25fr .75fr;align-items:center">
<div><div class="syl" style="margin:0">{pr}</div><ul class="small" style="margin:1.4mm 0 0;padding-left:4.4mm"><b>Kandidat konklusi:</b>{cd}</ul></div>
<div>{diag}</div></div>
<table class="tbl compact" style="margin:1.8mm 0 1.2mm">
<tr><td class="k" style="width:20mm"><b class="navy">IDENTIFY</b></td><td>{ident}</td></tr>
<tr><td><b class="blue">CONNECT</b></td><td>{conn}</td></tr>
<tr><td><b class="red">VERIFY</b></td><td>{ver}</td></tr></table>
<div style="font-weight:700;font-size:9pt" class="{ 'blue' if verdict_kind=='ok' else 'red'}">{verdict}</div></div></div>'''


def sz(x, w="100%"):
    return x.replace("<svg ", f"<svg style='width:{w};height:auto;display:block;margin:0 auto' ", 1)


def we1():
    d1 = svg(220, 120, ell(110, 60, 100, 52, NAVY, .07, NAVY, 1.8) + txt(110, 22, "Pembaca aktif", 10.5, NAVY, weight="700")
             + ell(110, 72, 62, 34, BLUE, .15, BLUE, 1.8) + txt(104, 52, "Penulis esai", 10, BLUE, weight="700")
             + ell(152, 82, 32, 22, RED, .18, RED, 1.8) + txt(160, 86, "OSIS", 9.5, RED, weight="700") + cross(134, 82, 4.5, RED, 2))
    d2 = svg(220, 120, ell(78, 60, 62, 46, BLUE, .12, BLUE, 1.8) + txt(78, 24, "Ular", 11, BLUE, weight="700")
             + ell(78, 74, 30, 22, NAVY, .2, NAVY, 1.8) + txt(78, 78, "Piton", 10, NAVY, weight="700")
             + ell(168, 60, 40, 42, RED, .1, RED, 1.8) + txt(168, 56, "Berkaki", 10.5, RED, weight="700"))
    c1 = we_card(1, "Universal + partikular (hasil tetap &ldquo;sebagian&rdquo;)",
                 [("Premis 1", "Semua penulis esai adalah pembaca aktif."), ("Premis 2", "Sebagian anggota OSIS adalah penulis esai.")],
                 ["(a) Sebagian anggota OSIS adalah pembaca aktif.", "(b) Semua anggota OSIS adalah pembaca aktif."],
                 "Kategori: penulis esai (E), pembaca aktif (R), anggota OSIS (O). P1: E \u2282 R. P2: sebagian O berada di E. Kata kunci: <u>Semua</u>, <u>Sebagian</u>.",
                 "Term tengah: <b>penulis esai</b>. Anggota OSIS yang berada di E otomatis berada di R (karena E \u2282 R).",
                 "(a) Tidak ada skenario tandingan \u2192 <b>valid</b>. (b) Premis 2 hanya menjamin <i>sebagian</i> O berada di E; anggota OSIS lain mungkin bukan pembaca aktif \u2192 <b>invalid</b>.",
                 sz(d1), "Jawaban: (a). Hasil tetap berbentuk &ldquo;sebagian&rdquo; karena premis partikular membatasi jaminan.")
    c2 = we_card(2, "Negatif + universal",
                 [("Premis 1", "Tidak ada ular yang berkaki."), ("Premis 2", "Semua piton adalah ular.")],
                 ["(a) Tidak ada piton yang berkaki.", "(b) Sebagian piton berkaki."],
                 "Kategori: ular (U), berkaki (B), piton (P). P1: U dan B terpisah total. P2: P \u2282 U. Kata kunci: <u>Tidak ada</u>, <u>Semua</u>.",
                 "Term tengah: <b>ular</b>. Piton berada di dalam U, dan U terpisah dari B, sehingga P ikut terpisah dari B.",
                 "(a) Tidak ada skenario tandingan \u2192 <b>valid</b>. (b) <b>Bertentangan</b> dengan hubungan P dan B \u2192 invalid (tidak boleh dipilih).",
                 sz(d2), "Jawaban: (a). Sifat &ldquo;terpisah&rdquo; menurun ke seluruh anggota subkelompok.")
    html = sec("08", "Worked Examples", "Contoh Terapan Rinci (1/2)", "Penalaran langkah demi langkah dengan IDENTIFY \u2013 CONNECT \u2013 VERIFY") + c1 + c2 + box("Mengapa kedua contoh ini penting?", "<p class='small' style='margin:0'>Contoh 1 menunjukkan bahwa premis partikular <b>membatasi</b> kesimpulan menjadi partikular. Contoh 2 menunjukkan bahwa sifat negatif (&ldquo;tidak ada&rdquo;) <b>diwariskan</b> dari kelompok besar ke kelompok bagiannya.</p>", "gold")
    return page("Contoh Terapan", html, toc=("8", "Worked Examples", "Empat contoh dengan penalaran rinci"))


def we2():
    d3 = svg(240, 120, ell(60, 56, 44, 38, BLUE, .15, BLUE, 1.8) + txt(60, 38, "Siswa", 11, BLUE, weight="700")
             + ell(115, 66, 42, 36, NAVY, .12, NAVY, 1.8) + txt(115, 82, "Atlet", 11, NAVY, weight="700")
             + ell(176, 56, 44, 38, RED, .12, RED, 1.8) + txt(188, 38, "Penyanyi", 10.5, RED, weight="700") + txt(120, 14, "S dan Penyanyi bisa terpisah", 9, RED, weight="700"))
    d4 = svg(240, 120, ell(120, 62, 108, 52, NAVY, .07, NAVY, 1.8) + txt(120, 28, "Lulusan kedokteran", 10.5, NAVY, weight="700")
             + ell(78, 76, 33, 25, BLUE, .15, BLUE, 1.8) + txt(78, 80, "Dokter", 10.5, BLUE, weight="700")
             + ell(168, 76, 29, 24, RED, .15, RED, 1.8) + txt(168, 73, "Rani", 10.5, RED, weight="700") + txt(168, 85, "(?)", 9.5, RED, weight="700") + txt(124, 80, "?", 18, RED, weight="800"))
    c3 = we_card(3, "Dua premis \u201cSebagian\u201d \u2192 tidak ada kesimpulan pasti",
                 [("Premis 1", "Sebagian siswa adalah atlet."), ("Premis 2", "Sebagian atlet adalah penyanyi.")],
                 ["(a) Sebagian siswa adalah penyanyi.", "(b) Tidak ada kesimpulan pasti tentang siswa dan penyanyi."],
                 "Kategori: siswa (S), atlet (A), penyanyi (Y). P1: S dan A beririsan. P2: A dan Y beririsan. Kata kunci: <u>Sebagian</u> (dua kali).",
                 "Term tengah: <b>atlet</b>. Namun irisan S\u2013A dan irisan A\u2013Y bisa berada di <i>bagian atlet yang berbeda</i>.",
                 "Skenario tandingan: siswa-atlet adalah atlet yang bukan penyanyi, sedangkan atlet-penyanyi bukan siswa. Kedua premis benar, tetapi (a) salah \u2192 (a) <b>invalid</b>.",
                 sz(d3), "Jawaban: (b). Dua premis partikular tidak pernah menjamin sambungan.")
    c4 = we_card(4, "Kembali ke pertanyaan pembuka (Rani)",
                 [("Premis 1", "Semua dokter adalah lulusan kedokteran."), ("Premis 2", "Rani adalah lulusan kedokteran.")],
                 ["(a) Rani adalah seorang dokter.", "(b) Belum dapat dipastikan apakah Rani seorang dokter."],
                 "Kategori: dokter (D), lulusan kedokteran (G), Rani (R). P1: D \u2282 G. P2: R berada di G. Kata kunci: <u>Semua</u>.",
                 "Term tengah: <b>lulusan kedokteran</b>, tetapi ia hanya berperan sebagai <u>predikat</u> di P1 dan P2 (bukan menyambung D dengan R).",
                 "Skenario tandingan: Rani lulusan kedokteran yang memilih menjadi peneliti (bukan dokter). Premis benar, (a) salah \u2192 (a) <b>invalid</b>.",
                 sz(d4), "Jawaban: (b). Ini adalah kesalahan &ldquo;membalik Semua&rdquo;: yang benar hanya D \u2282 G, bukan G \u2282 D.", verdict_kind="no")
    html = sec("08", "Worked Examples", "Contoh Terapan Rinci (2/2)", "Dua contoh pada pola kesimpulan tidak pasti") + c3 + c4 + box("Rangkuman pola &ldquo;tidak ada kesimpulan pasti&rdquo;", "<ul class='small' style='margin:0'><li><b>Term tengah hanya predikat</b> di kedua premis (Contoh 4, Modul 4).</li><li><b>Dua premis &ldquo;Sebagian&rdquo;</b> (Contoh 3).</li><li>Jawaban &ldquo;tidak ada kesimpulan pasti&rdquo; adalah <b>jawaban yang sah</b>; jangan memaksakan kesimpulan.</li></ul>", "key")
    return page("Contoh Terapan", html)
