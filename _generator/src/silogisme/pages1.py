# -*- coding: utf-8 -*-
from svgkit import *


def sec(no, kick, title, sub=None):
    s = f'<div class="sec"><div class="secno">{no}</div><div><div class="kick">{kick}</div><h1 style="margin:0">{title}</h1>'
    if sub:
        s += f'<div class="mut" style="font-size:9.4pt">{sub}</div>'
    return s + "</div></div>"


def page(section, html, toc=None, cover=False):
    return dict(section=section, html=html, toc=toc, cover=cover)


def cover_page():
    deco = svg(300, 300,
               '<circle cx="110" cy="130" r="100" fill="#2878B5" fill-opacity=".38" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>'
               '<circle cx="190" cy="130" r="100" fill="#D9A441" fill-opacity=".22" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>'
               '<circle cx="150" cy="200" r="100" fill="#D71920" fill-opacity=".20" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>'
               '<text x="150" y="150" text-anchor="middle" fill="#fff" fill-opacity=".9" style="font-size:44px;font-weight:800">\u2234</text>',
               "", "width:112mm;height:112mm")
    html = f'''
<div class="deco">{deco}</div>
<div class="brand">BRAIN ACADEMY <span>\u2013</span> RUANGGURU</div>
<div class="ct">
  <span class="tag">Microteaching &middot; 20 Menit</span>
  <h1 class="big">Silogisme</h1>
  <div class="bar"></div>
  <div class="sub">Strategi Menarik Kesimpulan secara Logis dan Sistematis</div>
  <div class="sub2">Materi Ajar dan Panduan Papan Tulis &mdash; Penalaran Umum (PU) untuk persiapan UTBK-SNBT</div>
</div>
<div class="meta">
  <div>Mata pelajaran<b>Penalaran Umum</b></div>
  <div>Subtopik<b>Penarikan Kesimpulan Logis</b></div>
  <div>Durasi<b>20 menit</b></div>
  <div>Media<b>Papan tulis fisik</b></div>
</div>
<div class="disc">Dokumen ini disusun untuk keperluan microteaching. Seluruh soal latihan bersifat orisinal dan bukan soal resmi Ruangguru maupun UTBK-SNBT.</div>
'''
    return page("", html, cover=True)


def overview_page():
    obj = [
        ("Menjelaskan", "konsep silogisme sebagai bentuk penalaran deduktif."),
        ("Mengidentifikasi", "premis, premis mayor, premis minor, dan konklusi."),
        ("Mengenali", "pernyataan kategorik (A, E, I, O) dan hubungan logisnya."),
        ("Menentukan", "apakah suatu kesimpulan valid secara logis."),
        ("Menerapkan", "strategi sistematis IDENTIFY \u2013 CONNECT \u2013 VERIFY untuk menyelesaikan soal silogisme."),
        ("Mengidentifikasi", "kesalahan umum dalam menarik kesimpulan logis."),
    ]
    ol = "".join(f'<tr><td class="c" style="width:9mm"><span class="num" style="width:6mm;height:6mm;background:#2878B5">{i+1}</span></td>'
                 f'<td><b class="navy">{v}</b> {t}</td></tr>' for i, (v, t) in enumerate(obj))
    html = sec("02", "Document Overview", "Ringkasan Dokumen", "Konteks, target siswa, dan tujuan pembelajaran") + f'''
<h2>Konteks Pembelajaran</h2>
<table class="tbl compact">
<tr><th style="width:42mm">Parameter</th><th>Spesifikasi</th></tr>
<tr><td><b>Institusi</b></td><td>Brain Academy \u2013 Ruangguru</td></tr>
<tr><td><b>Mata pelajaran</b></td><td>Penalaran Umum (PU)</td></tr>
<tr><td><b>Topik utama</b></td><td>Silogisme</td></tr>
<tr><td><b>Subtopik</b></td><td>Penarikan Kesimpulan Logis</td></tr>
<tr><td><b>Target peserta</b></td><td>Siswa SMA / persiapan UTBK-SNBT</td></tr>
<tr><td><b>Durasi mengajar</b></td><td>20 menit</td></tr>
<tr><td><b>Media</b></td><td>Papan tulis fisik (tata letak tiga kolom gaya Ruangguru)</td></tr>
<tr><td><b>Metode</b></td><td>Interaktif, visual, dan berbasis masalah (problem-based learning)</td></tr>
<tr><td><b>Luaran</b></td><td>Materi ajar dan panduan papan tulis (PDF)</td></tr>
</table>

<h2>Target Siswa</h2>
<p>Siswa kelas XI\u2013XII SMA/sederajat yang mempersiapkan UTBK-SNBT. Siswa <b>tidak memerlukan</b> pengetahuan logika formal; cukup mampu membaca pernyataan bahasa Indonesia dengan cermat dan menggambar lingkaran himpunan sederhana.</p>

<h2>Tujuan Pembelajaran</h2>
<p style="margin-bottom:1mm">Pada akhir sesi, siswa mampu:</p>
<table class="tbl compact" style="margin-top:0"><tbody>{ol}</tbody></table>

<div class="quote"><span>Proposisi sentral:</span><br>&ldquo;Kesimpulan yang logis harus mengikuti informasi dalam premis, bukan sekadar berdasarkan asumsi atau pengetahuan pribadi.&rdquo;</div>

<h2>Cakupan dan Asumsi (Dilabeli)</h2>
<div class="grid2">
<div class="box"><div class="bt">Cakupan materi</div>
<ul class="small" style="margin:0">
<li><b>Silogisme kategorik</b> (Semua / Tidak ada / Sebagian). Pola <i>kondisional</i> (&ldquo;Jika \u2026 maka \u2026&rdquo;) sengaja <b>tidak</b> dibahas agar dua jenis penalaran tidak tercampur.</li>
<li>Fokus pada pemahaman konsep, bukan istilah logika formal lanjutan (figur, mood, dll.).</li>
</ul></div>
<div class="box gold"><div class="bt">Asumsi yang digunakan</div>
<ul class="small" style="margin:0">
<li>Kata <b>&ldquo;Sebagian&rdquo;</b> = minimal satu anggota; bukan setengah atau mayoritas.</li>
<li>&ldquo;Semua S adalah P&rdquo; <b>tidak otomatis menjamin</b> bahwa S ada.</li>
<li>Tanggal, nama guru, dan nama siswa dikosongkan sebagai tempat isian.</li>
<li>Instrumen evaluasi bersifat contoh, <b>bukan</b> rubrik resmi Ruangguru.</li>
</ul></div>
</div>
'''
    return page("Ringkasan Dokumen", html, toc=("2", "Document Overview", "Konteks, target siswa, tujuan pembelajaran"))


def lessonplan_page1():
    segs = [("00:00\u201302:00", "Opening & Engagement", "Salam dan pertanyaan logis pembuka", 2, "#123B5D"),
            ("02:00\u201305:00", "Concept Introduction", "Definisi, premis, dan konklusi", 3, "#1a4f78"),
            ("05:00\u201308:00", "Logical Structure", "Pernyataan kategorik dan hubungan", 3, "#2878B5"),
            ("08:00\u201312:00", "Comparative Examples", "Valid vs. invalid", 4, "#D71920"),
            ("12:00\u201315:00", "Problem-Solving Strategy", "Identify, Connect, Verify", 3, "#1a4f78"),
            ("15:00\u201318:00", "Practice", "Latihan terbimbing & mandiri", 3, "#2878B5"),
            ("18:00\u201320:00", "Review & Closing", "Ringkasan dan cek pemahaman", 2, "#123B5D")]
    rows = "".join(f'<tr><td class="mono">{a}</td><td><b>{b}</b></td><td>{c}</td><td class="c">{d} menit</td></tr>' for a, b, c, d, _ in segs)
    bar = "".join(f'<div style="flex:{d};background:{col}">{["Opening","Konsep","Struktur","Valid vs Invalid","Strategi","Latihan","Review"][i]}<br>{d}\u2032</div>' for i, (_, _, _, d, col) in enumerate(segs))
    html = sec("03", "Lesson Plan", "Rencana Pembelajaran 20 Menit", "Alur waktu, struktur sesi, dan prinsip pengelolaan kelas") + f'''
<h2>Linimasa Pembelajaran</h2>
<table class="tbl">
<tr><th style="width:27mm">Waktu</th><th style="width:48mm">Sesi</th><th>Konten utama</th><th class="c" style="width:20mm">Durasi</th></tr>
{rows}
</table>
<div class="tbar">{bar}</div>
<div class="tscale"><span style="flex:2">0</span><span style="flex:3">2</span><span style="flex:3">5</span><span style="flex:4">8</span><span style="flex:3">12</span><span style="flex:3">15</span><span style="flex:2">18</span><span>20 menit</span></div>

<h2>Alur Gagasan</h2>
<div class="flow">
<div class="n a">Hook<small>Intuisi vs. bukti</small></div><div class="op">\u2192</div>
<div class="n b">Konsep<small>Premis \u2192 konklusi</small></div><div class="op">\u2192</div>
<div class="n b">Struktur<small>A \u00b7 E \u00b7 I \u00b7 O</small></div><div class="op">\u2192</div>
<div class="n c">Valid vs Invalid<small>Inti sesi</small></div><div class="op">\u2192</div>
<div class="n a">Strategi<small>3 langkah</small></div><div class="op">\u2192</div>
<div class="n b">Latihan<small>Terapkan</small></div>
</div>

<h2>Prinsip Pengelolaan Sesi</h2>
<div class="grid2">
<div class="card top-blue"><div class="ct">Prioritas konseptual</div><p class="small" style="margin:0">Hanya <b>satu ide besar</b>: kesimpulan harus mengikuti premis. Segmen Comparative Examples (4 menit) adalah puncak sesi; jangan dipangkas.</p></div>
<div class="card top-red"><div class="ct">Menulis sambil berbicara</div><p class="small" style="margin:0">Setiap aksi papan tulis disertai narasi. Hindari diam lebih dari \u00b115 detik saat menulis; total waktu menulis langsung \u2248 10,5 menit (lihat Panduan Menulis di Papan).</p></div>
<div class="card top-navy"><div class="ct">Interaksi rutin</div><p class="small" style="margin:0">Satu pertanyaan interaktif tiap segmen: angkat tangan, tunjuk jari 1/2, jempol atas/bawah, atau jawaban satu kata.</p></div>
<div class="card top-gold"><div class="ct">Penanda waktu</div><p class="small" style="margin:0">Letakkan jam/penanda waktu di meja. Titik periksa: <b>08:00</b> (Contoh 1 sudah di papan), <b>12:00</b> (Contoh 2 selesai), <b>15:00</b> (mulai latihan).</p></div>
</div>

<h2>Rencana Cadangan Waktu</h2>
<table class="tbl compact">
<tr><th style="width:55mm">Kondisi</th><th>Tindakan</th></tr>
<tr><td>Terlambat 1\u20132 menit pada 08:00</td><td>Lewati penjelasan kata &ldquo;deduktif&rdquo; di papan; sebutkan lisan saja. Gambar diagram bersarang tanpa label tambahan.</td></tr>
<tr><td>Terlambat pada 12:00</td><td>Gabungkan tiga kesalahan umum menjadi satu kalimat ringkas; jalankan IDENTIFY\u2013CONNECT\u2013VERIFY hanya pada Contoh 2.</td></tr>
<tr><td>Terlambat pada 15:00</td><td>Lakukan latihan terbimbing saja (barista); soal mandiri dijadikan tugas rumah (Soal 3 di bank soal).</td></tr>
<tr><td>Lebih cepat dari rencana</td><td>Tambahkan satu soal mandiri tambahan (Soal 2) dan minta satu siswa menjelaskan alasan jawabannya.</td></tr>
</table>
'''
    return page("Rencana Pembelajaran", html, toc=("3", "Lesson Plan", "Linimasa 20 menit dan detail tujuh segmen"))


def _seg(time, name, dur, rows):
    r = "".join(f'<tr><td class="k {"rd" if k in ("Aksi papan tulis",) else ""}">{k}</td><td>{v}</td></tr>' for k, v in rows)
    return f'<div class="seg"><div class="sh"><span class="tm">{time}</span><span class="nm">{name}</span><span class="du">{dur}</span></div><table>{r}</table></div>'


def lessonplan_page2():
    s1 = _seg("00:00\u201302:00", "1 \u00b7 Opening & Engagement", "2 menit", [
        ("Tujuan", "Menarik perhatian, mengaktifkan intuisi logis siswa, dan memperkenalkan agenda belajar."),
        ("Konsep utama", "Kesimpulan yang &ldquo;terasa benar&rdquo; belum tentu pasti benar; penalaran harus bertumpu pada informasi yang diberikan."),
        ("Prompt guru", "<q>&ldquo;Selamat sore, adik-adik! Jawab dalam 10 detik: <b>Semua dokter adalah lulusan kedokteran. Rani adalah lulusan kedokteran. Apakah PASTI Rani seorang dokter?</b> Tangan kiri = pasti, tangan kanan = belum tentu.&rdquo;</q> Tindak lanjut: <q>&ldquo;Apa yang membuatmu yakin? Hari ini kita belajar memastikan, bukan menebak.&rdquo;</q>"),
        ("Respons siswa", "Sebagian: &ldquo;Pasti, Kak&rdquo; (intuisi). Sebagian: &ldquo;Belum tentu, Rani bisa bekerja di bidang lain.&rdquo; Guru tidak menyalahkan; janjikan pembuktian di akhir sesi."),
        ("Aksi papan tulis", "Tulis judul <b>SILOGISME</b> (20 dtk) dan pertanyaan pembuka di kolom kiri (40 dtk). Tunjuk agenda 1\u20133 yang sudah tertulis."),
    ])
    s2 = _seg("02:00\u201305:00", "2 \u00b7 Concept Introduction", "3 menit", [
        ("Tujuan", "Siswa dapat mendefinisikan silogisme serta menyebut premis mayor, premis minor, dan konklusi."),
        ("Konsep utama", "Silogisme = penalaran deduktif (umum \u2192 khusus) yang menarik satu konklusi dari dua premis. Rumus: <b>Premis 1 + Premis 2 \u2192 Konklusi</b>. Contoh pengantar: mamalia\u2013paus\u2013paru-paru."),
        ("Prompt guru", "<q>&ldquo;Semua mamalia bernapas dengan paru-paru. Paus adalah mamalia. Paus bernapas dengan apa?&rdquo;</q> \u2192 <q>&ldquo;Dari mana kamu tahu? Kalimat mana yang umum, mana yang menyebut kasus tertentu?&rdquo;</q>"),
        ("Respons siswa", "&ldquo;Paru-paru, Kak!&rdquo; &mdash; &ldquo;Karena paus termasuk mamalia.&rdquo; &mdash; &ldquo;Yang umum: semua mamalia\u2026; yang khusus: paus.&rdquo;"),
        ("Aksi papan tulis", "Tulis 4 konsep utama dan rumus <b>Premis 1 + Premis 2 \u2192 Konklusi</b> (75 dtk). Contoh paus disampaikan lisan sambil menunjuk rumus agar papan tetap lega."),
    ])
    s3 = _seg("05:00\u201308:00", "3 \u00b7 Logical Structure", "3 menit", [
        ("Tujuan", "Siswa mengenali empat bentuk pernyataan kategorik, memahami &ldquo;sebagian&rdquo; = minimal satu, dan membaca hubungan kategori lewat himpunan bersarang."),
        ("Konsep utama", "A (Semua S adalah P), E (Tidak ada S yang P), I (Sebagian S adalah P), O (Sebagian S bukan P). Kucing \u2282 Mamalia \u2282 Hewan. Term tengah (penghubung)."),
        ("Prompt guru", "<q>&ldquo;Kalau &lsquo;Sebagian siswa adalah atlet&rsquo;, minimal ada berapa atlet?&rdquo;</q> \u2192 <q>&ldquo;Kucing ada di dalam lingkaran apa? Mamalia di dalam apa? Jadi kucing pasti di dalam lingkaran\u2026?&rdquo;</q>"),
        ("Respons siswa", "&ldquo;Minimal satu orang!&rdquo; (jika ada yang menjawab &lsquo;setengahnya&rsquo;, koreksi dengan contoh). &mdash; &ldquo;Kucing di dalam mamalia, mamalia di dalam hewan, jadi kucing di dalam hewan.&rdquo;"),
        ("Aksi papan tulis", "Tulis baris pola A\u2013E\u2013I\u2013O (60 dtk); tulis Premis 1 dan 2 Contoh 1 dan gambar diagram bersarang mini (75 dtk); beri label <b>Premis Mayor/Minor</b>, panah merah, dan garis bawah kata kunci (45 dtk)."),
    ])
    html = sec("03", "Lesson Plan", "Detail Segmen 1\u20133", "Tujuan, konsep, prompt guru, respons siswa, dan aksi papan tulis") + s1 + s2 + s3
    return page("Rencana Pembelajaran", html)


def lessonplan_page3():
    s4 = _seg("08:00\u201312:00", "4 \u00b7 Comparative Examples", "4 menit \u2605 inti sesi", [
        ("Tujuan", "Siswa dapat membedakan kesimpulan valid dan invalid serta menjelaskan alasannya; mengenali tiga kesalahan umum."),
        ("Konsep utama", "Valid = kesimpulan <i>pasti</i> benar bila premis benar. Contoh 1 valid (rantai himpunan). Contoh 2 invalid (term tengah sama \u2260 kelompok sama). Tiga kesalahan umum: membalik &ldquo;Semua&rdquo;, menyamakan kelompok yang berbagi kategori, menambah asumsi."),
        ("Prompt guru", "<q>&ldquo;Apakah &lsquo;Semua kucing adalah hewan&rsquo; pasti mengikuti premis?&rdquo;</q> \u2192 <q>&ldquo;Contoh 2: kucing mamalia, anjing mamalia. Apakah semua kucing adalah anjing? Bisakah kamu membayangkan situasi di mana premis benar tetapi kesimpulan salah?&rdquo;</q>"),
        ("Respons siswa", "&ldquo;Valid, kucing di dalam mamalia di dalam hewan.&rdquo; &mdash; &ldquo;Tidak, Kak! Kucing dan anjing sama-sama mamalia tapi beda.&rdquo; &mdash; &ldquo;Dua lingkaran itu tidak harus berimpit.&rdquo;"),
        ("Aksi papan tulis", "Tulis konklusi \u2234 Contoh 1 dan \u2713 (40 dtk). Tulis Contoh 2, coret konklusinya dengan merah, tambahkan anotasi &ldquo;Term tengah sama \u2260 kelompok sama!&rdquo; dan diagram dua lingkaran terpisah (110 dtk)."),
    ])
    s5 = _seg("12:00\u201315:00", "5 \u00b7 Problem-Solving Strategy", "3 menit", [
        ("Tujuan", "Siswa dapat menerapkan IDENTIFY \u2013 CONNECT \u2013 VERIFY secara runtut."),
        ("Konsep utama", "Tiga langkah: kenali kategori dan kata kunci; temukan term tengah dan hubungkan; uji kesimpulan dengan &ldquo;skenario tandingan&rdquo;."),
        ("Prompt guru", "<q>&ldquo;Supaya tidak menebak, kita pakai tiga langkah.&rdquo;</q> Terapkan pada Contoh 2: <q>&ldquo;IDENTIFY: kategori dan kata kuncinya? CONNECT: term tengahnya apa? VERIFY: konklusi itu terikat premis atau tidak?&rdquo;</q>"),
        ("Respons siswa", "&ldquo;Kucing, anjing, mamalia; kata kunci &lsquo;semua&rsquo;.&rdquo; &mdash; &ldquo;Term tengah: mamalia.&rdquo; &mdash; &ldquo;Tidak terikat, jadi ditolak.&rdquo;"),
        ("Aksi papan tulis", "Tulis tiga kotak <b>IDENTIFY \u2192 CONNECT \u2192 VERIFY</b> beserta kata kunci singkat (60 dtk). Jalankan ketiga langkah pada Contoh 2 sambil menunjuk, tanpa menulis ulang."),
    ])
    s6 = _seg("15:00\u201318:00", "6 \u00b7 Practice", "3 menit", [
        ("Tujuan", "Siswa mempraktikkan strategi; guru memeriksa pemahaman secara langsung."),
        ("Konsep utama", "Latihan terbimbing (barista) \u2192 latihan mandiri (Soal 3 pada bank soal: validitas vs. kebenaran)."),
        ("Prompt guru", "<q>&ldquo;Mana yang valid, (a) atau (b)? Jawab dengan jari 1 atau 2. Jelaskan lewat langkah CONNECT.&rdquo;</q> Mandiri (60 dtk): <q>&ldquo;Kerjakan Soal 3, tulis huruf jawaban A\u2013E.&rdquo;</q>"),
        ("Respons siswa", "&ldquo;(a) valid; (b) membalik pernyataan.&rdquo; &mdash; Term tengah: pekerja kafe. Soal 3: &ldquo;D, karena menurut premis semua mamalia bertelur, walau di dunia nyata tidak.&rdquo;"),
        ("Aksi papan tulis", "Tulis latihan di area LATIHAN (50 dtk); lingkari jawaban (a) dengan spidol merah. Soal mandiri dibacakan atau ditampilkan pada kartu/lembar soal."),
    ])
    s7 = _seg("18:00\u201320:00", "7 \u00b7 Review & Closing", "2 menit", [
        ("Tujuan", "Mengonsolidasi ide inti, memeriksa pemahaman akhir, dan menutup dengan pesan kunci."),
        ("Konsep utama", "Ringkasan: struktur silogisme, valid vs. invalid, tiga langkah, tiga jebakan. Proposisi sentral."),
        ("Prompt guru", "Cek cepat (jempol atas = valid, bawah = invalid): <q>&ldquo;Semua A adalah B; Semua B adalah C \u2192 Semua A adalah C?&rdquo;</q> (valid) <q>&ldquo;Semua A adalah C; Semua B adalah C \u2192 Semua A adalah B?&rdquo;</q> (invalid) <q>&ldquo;Semua P adalah Q; Sebagian R adalah P \u2192 Sebagian R adalah Q?&rdquo;</q> (valid). Tutup: <q>&ldquo;Satu kalimat: apa yang membuat kesimpulan itu logis?&rdquo;</q>"),
        ("Respons siswa", "Jempol atas/bawah sesuai pola; satu kalimat: &ldquo;Karena mengikuti premis, bukan asumsi atau pengetahuan pribadi.&rdquo; Kembali ke pertanyaan pembuka: &ldquo;Rani belum tentu dokter.&rdquo;"),
        ("Aksi papan tulis", "Tulis kotak <b>INTI MATERI</b> di kolom kanan bawah (60 dtk), centang agenda belajar di kolom kiri, dan rapikan papan."),
    ])
    html = sec("03", "Lesson Plan", "Detail Segmen 4\u20137", "Lanjutan rencana pembelajaran") + s4 + s5 + s6 + s7
    return page("Rencana Pembelajaran", html)
