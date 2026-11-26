# -*- coding: utf-8 -*-
from svgkit import *
from pages1 import sec, page


def syl(rows, bad=False):
    """rows = [(label, text)]"""
    r = "".join(f'<div class="r"><span class="t">{a}</span><span>{b}</span></div>' for a, b in rows)
    return f'<div class="syl{" bad" if bad else ""}">{r}</div>'


def box(title, body, kind=""):
    return f'<div class="box {kind}"><div class="bt">{title}</div>{body}</div>'


def module1():
    d = nested(["Bernapas dengan paru-paru", "Mamalia", "Paus"], 250, 150)
    html = sec("04", "Core Learning Material \u00b7 Modul 1", "Pengantar Silogisme", "Definisi, istilah kunci, dan struktur dasar penalaran") + f'''
<h2>1.1 Definisi Silogisme</h2>
<p><b>Silogisme</b> adalah bentuk <b>penalaran deduktif</b> yang menarik <b>satu konklusi</b> dari <b>dua premis</b> yang saling berhubungan melalui satu kategori yang sama. Penalaran <b>deduktif</b> bergerak dari pernyataan <i>umum</i> ke kesimpulan <i>khusus</i>: jika premis benar dan bentuk penalarannya valid, konklusi <b>pasti</b> benar.</p>

<h2>1.2 Istilah Penting</h2>
<table class="tbl compact">
<tr><th style="width:30mm">Istilah</th><th>Pengertian</th><th style="width:52mm">Contoh</th></tr>
<tr><td><b>Premis</b></td><td>Pernyataan yang diterima benar sebagai dasar penarikan kesimpulan.</td><td>&ldquo;Semua mamalia bernapas dengan paru-paru.&rdquo;</td></tr>
<tr><td><b>Premis mayor</b></td><td>Premis yang lebih umum; memuat <i>predikat</i> konklusi.</td><td>&ldquo;Semua mamalia bernapas dengan paru-paru.&rdquo;</td></tr>
<tr><td><b>Premis minor</b></td><td>Premis yang menyebut kasus lebih khusus; memuat <i>subjek</i> konklusi.</td><td>&ldquo;Paus adalah mamalia.&rdquo;</td></tr>
<tr><td><b>Konklusi</b></td><td>Pernyataan hasil penalaran yang harus mengikuti <i>kedua</i> premis (ditandai \u2234, dibaca &ldquo;maka / jadi&rdquo;).</td><td>&ldquo;Paus bernapas dengan paru-paru.&rdquo;</td></tr>
<tr><td><b>Term tengah</b></td><td>Kategori yang muncul di kedua premis tetapi <u>tidak</u> di konklusi; menjadi &ldquo;jembatan&rdquo;.</td><td>&ldquo;Mamalia&rdquo;</td></tr>
</table>

<h2>1.3 Struktur Dasar</h2>
<div class="flow">
<div class="n a">Premis 1<small>(mayor, umum)</small></div><div class="op">+</div>
<div class="n b">Premis 2<small>(minor, khusus)</small></div><div class="op">\u2192</div>
<div class="n c">Konklusi<small>(\u2234 hasil penalaran)</small></div>
</div>
{box("Catatan peran kalimat", "<p class='small' style='margin:0'>Peran premis ditentukan oleh <b>fungsi</b> kalimat, bukan urutan penyajiannya. Dalam soal, premis minor bisa ditulis lebih dulu. Pernyataan tentang satu individu (misalnya &ldquo;Paus adalah mamalia&rdquo;) diperlakukan sebagai hubungan keanggotaan: paus termasuk dalam kelompok mamalia.</p>")}

<h2>1.4 Contoh Pengantar</h2>
<div class="grid2" style="align-items:center">
<div>
{syl([("Premis 1", "Semua mamalia bernapas menggunakan paru-paru."), ("Premis 2", "Paus adalah mamalia."), ("Konklusi", "<span class='k'>\u2234 Paus bernapas menggunakan paru-paru.</span>")])}
</div>
<div>{d}<div class="caption">Paus \u2282 Mamalia \u2282 Hewan yang bernapas dengan paru-paru</div></div>
</div>

<h3>Mengapa konklusi ini mengikuti secara logis?</h3>
<ol class="small">
<li>Premis 1 menyatakan bahwa <b>seluruh</b> anggota kelompok mamalia memiliki ciri &ldquo;bernapas dengan paru-paru&rdquo;. Tidak ada mamalia yang dikecualikan.</li>
<li>Premis 2 menempatkan paus <b>di dalam</b> kelompok mamalia.</li>
<li>Karena paus berada di dalam kelompok yang seluruh anggotanya memiliki ciri tersebut, paus <b>tidak mungkin tidak</b> memilikinya. Konklusi tidak menambahkan informasi baru; ia hanya membuat eksplisit apa yang sudah terkandung dalam premis.</li>
</ol>
{box("Kunci pemahaman: valid \u2260 benar secara faktual", "<p class='small' style='margin:0'>Validitas menilai <b>hubungan antara premis dan konklusi</b>, bukan benar-tidaknya premis di dunia nyata. Pada contoh ini, kebetulan premis dan konklusi juga benar secara faktual. Pada Modul 4 dan Soal 3, kita akan melihat konklusi yang valid padahal premisnya tidak sesuai kenyataan.</p>", "key")}
'''
    return page("Modul 1 \u00b7 Pengantar", html, toc=("4", "Core Learning Material", "Modul 1\u20135: pengantar hingga kesalahan umum"))


def module2():
    rows = [("A", "Universal Afirmatif", "Semua S adalah P", "Semua kucing adalah mamalia.", "Seluruh anggota S berada di dalam P."),
            ("E", "Universal Negatif", "Tidak ada S yang P", "Tidak ada ikan yang merupakan mamalia.", "S dan P tidak memiliki anggota bersama."),
            ("I", "Partikular Afirmatif", "Sebagian S adalah P", "Sebagian siswa adalah atlet.", "Minimal satu S berada di dalam P."),
            ("O", "Partikular Negatif", "Sebagian S bukan P", "Sebagian siswa bukan atlet.", "Minimal satu S berada di luar P.")]
    tr = ""
    for k, n, s, e, m in rows:
        tr += (f'<tr><td class="c" style="width:12mm"><span class="num" style="width:7.4mm;height:7.4mm;background:{"#123B5D" if k in "AE" else "#2878B5"};font-size:11pt">{k}</span></td>'
               f'<td style="width:56mm"><b class="navy">{n}</b><br><span class="small mut">{m}</span></td>'
               f'<td style="width:34mm"><b>{s}</b><br><span class="small">{e}</span></td>'
               f'<td style="width:38mm">{aeio(k, 150, 86).replace("<svg ", "<svg style=\'width:34mm;height:auto\' ", 1)}</td></tr>')
    html = sec("04", "Core Learning Material \u00b7 Modul 2", "Pernyataan Kategorik", "Empat proposisi dasar dalam penalaran silogistik") + f'''
<p>Silogisme kategorik tersusun dari pernyataan yang menghubungkan dua kategori, yaitu <b>subjek (S)</b> dan <b>predikat (P)</b>. Terdapat empat bentuk dasar yang kita kenal dengan kode <b>A, E, I, O</b>.</p>
<table class="tbl">
<tr><th class="c">Kode</th><th>Jenis & arti</th><th>Struktur & contoh</th><th>Diagram</th></tr>
{tr.replace('<td style="width:34mm"><b>Semua S adalah P</b><br><span class="small">Seluruh anggota S berada di dalam P.</span></td>','<td style="width:34mm"><b>Semua S adalah P</b></td>')}
</table>
<div class="small mut" style="margin-top:-2mm;margin-bottom:2mm">Tanda <b class="red">\u00d7</b> pada diagram menandai wilayah yang <i>pasti</i> berisi minimal satu anggota. Contoh di tabel: A = &ldquo;Semua kucing adalah mamalia&rdquo;, E = &ldquo;Tidak ada ikan yang merupakan mamalia&rdquo;, I = &ldquo;Sebagian siswa adalah atlet&rdquo;, O = &ldquo;Sebagian siswa bukan atlet&rdquo;.</div>

<h2>Makna Kata &ldquo;Sebagian&rdquo;</h2>
<div class="grid2">
{box("Dalam logika, sebagian berarti\u2026", "<p class='small' style='margin:0'><b>Minimal satu anggota</b>. Bukan harus setengah, bukan harus mayoritas. &ldquo;Sebagian siswa adalah atlet&rdquo; tetap benar bila hanya ada <u>satu</u> siswa atlet.</p>")}
{box("Dua hal yang <u>tidak</u> boleh diasumsikan", "<ul class='small' style='margin:0'><li>&ldquo;Sebagian S adalah P&rdquo; tidak otomatis berarti &ldquo;Sebagian S bukan P&rdquo;.</li><li>&ldquo;Sebagian&rdquo; tidak berarti &ldquo;tidak semua&rdquo;.</li></ul>", "warn")}
</div>

<h2>Pernyataan Mana yang Boleh Dibalik?</h2>
<table class="tbl compact">
<tr><th style="width:32mm">Bentuk</th><th style="width:34mm">Dapat dibalik?</th><th>Penjelasan & contoh</th></tr>
<tr><td><b>E</b> &ndash; Tidak ada S yang P</td><td><span class="ok">\u2713 Ya</span></td><td>Sama dengan &ldquo;Tidak ada P yang S&rdquo;. Tidak ada ikan yang mamalia \u21d4 tidak ada mamalia yang ikan.</td></tr>
<tr><td><b>I</b> &ndash; Sebagian S adalah P</td><td><span class="ok">\u2713 Ya</span></td><td>Sama dengan &ldquo;Sebagian P adalah S&rdquo;. Sebagian siswa adalah atlet \u21d4 sebagian atlet adalah siswa.</td></tr>
<tr><td><b>A</b> &ndash; Semua S adalah P</td><td><span class="no">\u2717 Tidak</span></td><td>&ldquo;Semua kucing adalah mamalia&rdquo; \u2260 &ldquo;Semua mamalia adalah kucing&rdquo;.</td></tr>
<tr><td><b>O</b> &ndash; Sebagian S bukan P</td><td><span class="no">\u2717 Tidak</span></td><td>&ldquo;Sebagian siswa bukan atlet&rdquo; \u2260 &ldquo;Sebagian atlet bukan siswa&rdquo;.</td></tr>
</table>
{box("Catatan konvensi materi", "<p class='small' style='margin:0'>Materi ini memakai tafsir yang hati-hati: &ldquo;Semua S adalah P&rdquo; <b>tidak otomatis menjamin</b> bahwa S memiliki anggota. Karena itu, dari pernyataan &ldquo;Semua \u2026&rdquo; saja kita tidak menyimpulkan &ldquo;Sebagian \u2026&rdquo;. Seluruh soal pada bank soal telah diuji agar kunci jawabannya tetap benar baik dengan tafsir ini maupun dengan tafsir yang mengasumsikan kategori tidak kosong.</p>", "gold")}
'''
    return page("Modul 2 \u00b7 Pernyataan Kategorik", html)


def module3():
    big = nested(["Hewan", "Mamalia", "Kucing"], 300, 190)
    mini = (aeio("A", 150, 86), aeio("E", 150, 86), aeio("I", 150, 86))
    def sm(x): return x.replace("<svg ", "<svg style='width:100%;height:auto' ", 1)
    html = sec("04", "Core Learning Material \u00b7 Modul 3", "Hubungan Logis antar Premis", "Membaca hubungan kategori secara visual dan verbal") + f'''
<p>Dua kategori hanya dapat berhubungan dengan tiga cara dasar. Menggambarkan hubungan ini dengan lingkaran membuat penalaran jadi <b>terlihat</b>, bukan sekadar dibayangkan.</p>
<div class="grid3">
<div class="card top-navy"><div class="ct">Di dalam (A)</div>{sm(mini[0])}<p class="small" style="margin:0">Semua kucing adalah mamalia.</p></div>
<div class="card top-blue"><div class="ct">Terpisah (E)</div>{sm(mini[1])}<p class="small" style="margin:0">Tidak ada ikan yang mamalia.</p></div>
<div class="card top-red"><div class="ct">Beririsan (I / O)</div>{sm(mini[2])}<p class="small" style="margin:0">Sebagian siswa adalah atlet.</p></div>
</div>

<h2>Himpunan Bersarang: Kucing \u2282 Mamalia \u2282 Hewan</h2>
<div class="grid2" style="align-items:center">
<div>
{syl([("Premis 1", "Semua kucing adalah mamalia."), ("Premis 2", "Semua mamalia adalah hewan."), ("Konklusi", "<span class='k'>\u2234 Semua kucing adalah hewan.</span>")])}
<p class="small">Simbol <b>\u2282</b> dibaca &ldquo;termasuk dalam&rdquo;. Kucing \u2282 Mamalia berarti seluruh kucing berada di dalam kelompok mamalia.</p>
</div>
<div>{big}<div class="caption">Diagram himpunan bersarang (nested set)</div></div>
</div>

<h2>Cara Membaca Diagram</h2>
<div class="grid3">
<div class="card"><div class="ct">\u2460 Secara visual</div><p class="small" style="margin:0">Lingkaran <b class="red">Kucing</b> berada seluruhnya di dalam lingkaran <b class="blue">Mamalia</b>. Lingkaran Mamalia berada seluruhnya di dalam lingkaran <b class="navy">Hewan</b>.</p></div>
<div class="card"><div class="ct">\u2461 Secara verbal</div><p class="small" style="margin:0">&ldquo;Kucing masuk mamalia. Mamalia masuk hewan. Maka kucing masuk hewan.&rdquo; Mamalia adalah <b>term tengah</b> (jembatan).</p></div>
<div class="card"><div class="ct">\u2462 Aturan transitif</div><p class="small" style="margin:0">Jika A \u2282 B dan B \u2282 C, maka <b>A \u2282 C</b>. Berlaku untuk rantai &ldquo;Semua \u2026&rdquo; yang disambung term tengah.</p></div>
</div>

<h2>Dua Pola Penghubung yang Perlu Dikenali</h2>
<table class="tbl compact">
<tr><th style="width:45mm">Pola</th><th>Premis</th><th style="width:48mm">Konklusi yang pasti</th></tr>
<tr><td><b>Rantai universal</b><br><span class="small mut">A \u2282 B \u2282 C</span></td><td>Semua kucing adalah mamalia. Semua mamalia adalah hewan.</td><td><b>Semua kucing adalah hewan.</b></td></tr>
<tr><td><b>Universal + partikular</b><br><span class="small mut">sebagian A di dalam B \u2282 C</span></td><td>Semua penulis esai adalah pembaca aktif. Sebagian anggota OSIS adalah penulis esai.</td><td><b>Sebagian anggota OSIS adalah pembaca aktif.</b></td></tr>
<tr><td><b>Negatif + universal</b><br><span class="small mut">A \u2282 B, B terpisah dari C</span></td><td>Tidak ada ular yang berkaki. Semua piton adalah ular.</td><td><b>Tidak ada piton yang berkaki.</b></td></tr>
</table>
{box("Jika tidak ada term tengah yang menyambung\u2026", "<p class='small' style='margin:0'>\u2026 tidak ada konklusi yang pasti. Dua premis yang tidak terhubung oleh kategori bersama tidak dapat dipaksa menghasilkan kesimpulan. Pada pola ketika term tengah hanya muncul sebagai <i>predikat</i> di kedua premis, hubungan kedua subjek tetap terbuka (lihat Modul 4 dan 5).</p>", "warn")}
'''
    return page("Modul 3 \u00b7 Hubungan Logis", html)


def module4():
    html = sec("04", "Core Learning Material \u00b7 Modul 4", "Valid vs. Invalid", "Inti sesi microteaching: kapan sebuah kesimpulan benar-benar mengikuti premis?") + f'''
<div class="cmp">
<div class="cc v"><div class="ch">CONTOH A \u2014 VALID <span style="float:right">\u2713</span></div><div class="cb">
{syl([("Premis 1", "Semua kucing adalah mamalia."), ("Premis 2", "Semua mamalia adalah hewan."), ("Konklusi", "<span class='k'>\u2234 Semua kucing adalah hewan.</span>")])}
{compare_valid(250, 136).replace("<svg ", "<svg class='dg' style='width:76%;height:auto' ", 1)}
<div class="caption"><b class="blue">Premis memaksa</b> kucing berada di dalam hewan.</div>
</div></div>
<div class="cc i"><div class="ch">CONTOH B \u2014 INVALID <span style="float:right">\u2717</span></div><div class="cb">
{syl([("Premis 1", "Semua kucing adalah mamalia."), ("Premis 2", "Semua anjing adalah mamalia."), ("Diusulkan", "<span class='k'>\u2234 Semua kucing adalah anjing.</span>")], bad=True)}
{compare_invalid(250, 136).replace("<svg ", "<svg class='dg' style='width:76%;height:auto' ", 1)}
<div class="caption"><b class="red">Premis tidak menentukan</b> posisi kucing terhadap anjing.</div>
</div></div>
</div>

<h2>Mengapa Contoh B Tidak Valid?</h2>
<ol class="small">
<li><b>Identifikasi.</b> Kucing dan anjing sama-sama berada di dalam mamalia. Mamalia berada di posisi <u>predikat</u> pada kedua premis.</li>
<li><b>Hubungan.</b> Premis hanya mengatakan kedua kelompok itu &ldquo;masuk ke dalam&rdquo; mamalia. Tidak ada premis yang menyebut hubungan <i>langsung</i> antara kucing dan anjing.</li>
<li><b>Uji skenario tandingan.</b> Bayangkan kucing dan anjing sebagai dua lingkaran terpisah di dalam mamalia. Kedua premis tetap benar, tetapi &ldquo;Semua kucing adalah anjing&rdquo; salah. Jadi kesimpulan itu <b>tidak dijamin</b> oleh premis.</li>
</ol>
<div class="grid2" style="align-items:center">
<div>
{claim_invalid(250, 136).replace("<svg ", "<svg class='dg' style='width:72%;height:auto' ", 1)}
<div class="caption">Yang <i>diklaim</i> konklusi: kucing berada di dalam anjing. Premis tidak menjamin gambaran ini.</div>
</div>
<div>
{box("Uji Skenario Tandingan", "<p class='small' style='margin:0'><b>Pertanyaan kunci:</b> &ldquo;Bisakah saya membayangkan situasi di mana <u>semua premis benar</u> tetapi konklusi salah?&rdquo;<br><b class='blue'>Bisa</b> \u2192 konklusi <b>invalid</b>.<br><b class='blue'>Tidak bisa</b> \u2192 konklusi <b>valid</b>.</p>", "key")}
</div>
</div>

<h2>Perbandingan Ringkas</h2>
<table class="tbl compact">
<tr><th style="width:44mm">Aspek</th><th>Contoh A (valid)</th><th>Contoh B (invalid)</th></tr>
<tr><td><b>Posisi term tengah</b></td><td>Predikat di P1, subjek di P2: <b>menyambung</b> rantai.</td><td>Predikat di <b>kedua</b> premis: tidak menyambung.</td></tr>
<tr><td><b>Hubungan subjek\u2013predikat konklusi</b></td><td>Ditentukan premis (kucing \u2282 hewan).</td><td>Tidak ditentukan premis (kucing\u2013anjing terbuka).</td></tr>
<tr><td><b>Skenario tandingan</b></td><td>Tidak ada.</td><td>Ada: kucing dan anjing terpisah.</td></tr>
<tr><td><b>Status konklusi</b></td><td><span class="ok">Valid \u2713</span></td><td><span class="no">Invalid \u2717</span></td></tr>
</table>
{box("Pembeda penting: konklusi invalid belum tentu salah", "<p class='small' style='margin:0'>&ldquo;Semua kucing adalah anjing&rdquo; juga salah secara faktual, tetapi alasan penolakannya dalam logika adalah <b>tidak mengikuti premis</b>, bukan karena bertentangan dengan fakta. Sebuah konklusi bisa saja benar di dunia nyata namun tetap invalid jika tidak ditopang premis.</p>", "gold")}
'''
    return page("Modul 4 \u00b7 Valid vs. Invalid", html)


def module5():
    def sm(x, w="44mm"): return x.replace("<svg ", f"<svg style='width:{w};height:auto' ", 1)
    # mini diagrams
    d1 = svg(170, 96, ell(85, 50, 46, 40, NAVY, .08, NAVY, 1.8) + ell(85, 58, 24, 22, BLUE, .22, BLUE, 1.8)
             + txt(85, 20, "Atlet", 11, NAVY) + txt(85, 62, "Pelari", 10, BLUE) + txt(85, 76, "maraton", 9, BLUE)
             + cross(150, 18, 7, RED, 2.6))
    d2 = svg(170, 96, ell(85, 48, 62, 42, NAVY, .08, NAVY, 1.8) + txt(85, 20, "Berbaterai", 11, NAVY)
             + ell(55, 58, 24, 20, BLUE, .2, BLUE, 1.8) + txt(55, 56, "Mobil", 9, BLUE) + txt(55, 66, "listrik", 9, BLUE)
             + ell(116, 58, 24, 20, RED, .16, RED, 1.8) + txt(116, 62, "Ponsel", 9, RED) + txt(85, 62, "?", 16, RED, weight="800"))
    d3 = svg(170, 96, ell(56, 54, 40, 34, BLUE, .15, BLUE, 1.8) + txt(56, 58, "Paus", 12, BLUE)
             + ell(132, 54, 32, 28, NAVY, .08, NAVY, 1.8, "4 3") + txt(132, 50, "hidup", 10, NAVY) + txt(132, 62, "di laut", 10, NAVY)
             + txt(95, 16, "tak ada di premis", 8.5, RED, weight="700"))
    html = sec("04", "Core Learning Material \u00b7 Modul 5", "Kesalahan Logis yang Sering Terjadi", "Tiga jebakan utama dan satu bonus yang harus dikenali siswa") + f'''
<div class="mist"><div class="mn">1</div><div class="mb">
<div class="mt">Membalik pernyataan universal</div>
<p style="margin:0 0 1mm"><b>Salah:</b> Semua A adalah B \u21d2 Semua B adalah A. &nbsp;<b>Benar:</b> Semua A adalah B hanya berarti A berada di dalam B.</p>
<div class="syl bad" style="margin:1mm 0"><div class="r"><span class="t">Premis</span><span>Semua pelari maraton adalah atlet.</span></div><div class="r"><span class="t">Keliru</span><span><b class="red">\u2234 Semua atlet adalah pelari maraton.</b></span></div></div>
<p class="small" style="margin:0"><b>Cara menghindar:</b> gambar lingkaran. Lingkaran pelari ada di dalam lingkaran atlet, bukan sebaliknya (masih ada perenang, pesepak bola, dll.).</p>
</div><div class="dgm">{sm(d1)}</div></div>

<div class="mist"><div class="mn">2</div><div class="mb">
<div class="mt">Menyamakan kelompok yang berbagi satu kategori</div>
<p style="margin:0 0 1mm"><b>Salah:</b> Semua A adalah C dan Semua B adalah C \u21d2 A = B. &nbsp;Kesamaan satu ciri tidak membuat dua kelompok identik.</p>
<div class="syl bad" style="margin:1mm 0"><div class="r"><span class="t">Premis</span><span>Semua mobil listrik menggunakan baterai.</span></div><div class="r"><span class="t">Premis</span><span>Semua ponsel menggunakan baterai.</span></div><div class="r"><span class="t">Keliru</span><span><b class="red">\u2234 Semua mobil listrik adalah ponsel.</b></span></div></div>
<p class="small" style="margin:0"><b>Cara menghindar:</b> periksa posisi term tengah. Jika ia hanya predikat di kedua premis, kedua subjek tidak terhubung.</p>
</div><div class="dgm">{sm(d2)}</div></div>

<div class="mist"><div class="mn">3</div><div class="mb">
<div class="mt">Menambahkan asumsi atau pengetahuan di luar premis</div>
<p style="margin:0 0 1mm"><b>Salah:</b> memakai fakta yang &ldquo;benar&rdquo; tetapi tidak tertulis. Konklusi harus <u>ditopang premis</u>, bukan pengetahuan pribadi.</p>
<div class="syl bad" style="margin:1mm 0"><div class="r"><span class="t">Premis</span><span>Semua paus adalah mamalia.</span></div><div class="r"><span class="t">Premis</span><span>Semua mamalia menyusui anaknya.</span></div><div class="r"><span class="t">Keliru</span><span><b class="red">\u2234 Paus hidup di laut.</b> <span class="small">(benar secara fakta, tidak ada di premis)</span></span></div></div>
<p class="small" style="margin:0"><b>Cara menghindar:</b> tanyakan &ldquo;Di premis nomor berapa informasi ini tertulis?&rdquo; Jika tidak ada, konklusi itu tidak valid.</p>
</div><div class="dgm">{sm(d3)}</div></div>

<div class="mist" style="border-color:#D9A441"><div class="mn" style="background:#D9A441;color:#123B5D">+</div><div class="mb">
<div class="mt">Bonus: membaca &ldquo;sebagian&rdquo; sebagai &ldquo;semua&rdquo;</div>
<div class="syl bad" style="margin:1mm 0"><div class="r"><span class="t">Premis</span><span>Sebagian siswa adalah atlet.</span></div><div class="r"><span class="t">Keliru</span><span><b class="red">\u2234 Semua siswa adalah atlet</b> / <b class="red">Sebagian siswa bukan atlet</b>.</span></div></div>
<p class="small" style="margin:0">&ldquo;Sebagian&rdquo; hanya menjamin minimal satu. Premis tidak berbicara tentang siswa lainnya.</p>
</div></div>

{box("Ringkasan: valid tidak sama dengan benar", "<table class='tbl compact' style='margin:1mm 0 0'><tr><th></th><th>Konklusi valid</th><th>Konklusi invalid</th></tr><tr><td><b>Faktual benar</b></td><td>Contoh: Paus bernapas dengan paru-paru.</td><td>Contoh: Paus hidup di laut (tidak ditopang premis).</td></tr><tr><td><b>Faktual salah</b></td><td>Contoh: Semua kelelawar bertelur (jika semua mamalia diandaikan bertelur).</td><td>Contoh: Semua kucing adalah anjing.</td></tr></table>", "key")}
'''
    return page("Modul 5 \u00b7 Kesalahan Umum", html)
