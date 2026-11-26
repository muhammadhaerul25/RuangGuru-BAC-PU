# -*- coding: utf-8 -*-
"""3 Halaman Panduan Papan Tulis & Script Mengajar per Siklus Papan:
- Halaman Siklus 1: Visual Papan 1/3 (00:00-12:00) + Teks Papan & Script Kata demi Kata
- Halaman Siklus 2: Visual Papan 2/3 (12:00-16:30) + Teks Papan & Script Contoh Soal 1 & Contoh Soal 2
- Halaman Siklus 3: Visual Papan 3/3 (16:30-20:00) + Teks Papan & Script Contoh Soal 3 & Penutup
"""
from pages1 import sec, page
from board import build_board_state1, build_board_state2, build_board_state3


def _embed_board(svg_str, width_mm=104):
    return svg_str.replace(
        'width="1000" height="672"',
        f'style="width:{width_mm}mm;height:auto;display:block;margin:0 auto;border-radius:1.6mm;box-shadow:0 .4mm 1.5mm rgba(0,0,0,.2)"'
    )


def cycle1_page():
    b1 = _embed_board(build_board_state1(), 100)
    html = sec("07", "Whiteboard Cycle 1/3 & Script (00:00\u201312:00)",
               "Layout Papan 1/3 & Script: Konsep, Valid vs. Invalid",
               "Siklus Papan Pertama: Opening, Konsep Dasar, Pola A\u2013E\u2013I\u2013O, Contoh Kontras, dan 3 Kesalahan Umum") + f'''
<div class="grid2" style="grid-template-columns:1.12fr .88fr;align-items:center;margin-bottom:2mm">
  <div>{b1}</div>
  <div class="card top-navy" style="padding:2mm 2.6mm">
    <div class="ct"><span class="chip">SIKLUS PAPAN 1 / 3</span> &nbsp;Menit 00:00\u201312:00</div>
    <ul class="small" style="margin:0;padding-left:4mm">
      <li><b>Persiapan Sebelum Kelas (6 mnt):</b> Garis 3 kolom + header, Tanggal, Identitas Guru, Agenda 1\u20133, Kotak \u2605 Nama Siswa, dan seluruh Kosakata di Kolom Kanan sudah tertulis.</li>
      <li><b>Yang Ditulis Langsung di Papan 1/3:</b> Judul <b>SILOGISME</b>, Pertanyaan Pembuka (Rani), 4 Poin Konsep + Rumus, Pola A\u2013E\u2013I\u2013O, Contoh 1 (Valid \u2713), Contoh 2 (Invalid \u2717), dan Kotak 3 Kesalahan Umum.</li>
      <li><b>Kode Spidol:</b> <b>Hitam</b> = kalimat premis/istilah; <b class="blue">Biru</b> = judul, nomor, term tengah; <b class="red">Merah</b> = kata kunci kuantitas, panah, label, coretan, &amp; konklusi.</li>
    </ul>
  </div>
</div>

<table class="tbl compact" style="font-size:7.6pt">
<tr>
  <th style="width:18mm">Waktu</th>
  <th style="width:65mm">Teks Persis yang Ditulis di Papan (Papan 1/3)</th>
  <th>Script Verbal Guru (Kata demi Kata) &amp; Aksi</th>
</tr>
<tr>
  <td class="mono"><b>00:00\u201302:00</b><br>Opening</td>
  <td>
    <b>[HEADER TENGAH \u2013 BIRU]</b> <b class="blue"><u>SILOGISME</u></b> (garis bawah merah)<br>
    <b>[KIRI \u2013 MERAH]</b> <b class="red"><u>Pertanyaan Pembuka</u></b><br>
    <b>[HITAM]</b> Semua dokter adalah lulusan kedokteran. Rani adalah lulusan kedokteran. Apakah pasti Rani seorang dokter?<br>
    <b>[MERAH]</b> <span class="red">Pasti? \u2192 cek premisnya!</span>
  </td>
  <td>
    &ldquo;Selamat sore teman-teman Brain Academy! Coba jawab teka-teki 10 detik di kolom kiri ini: <i>Semua dokter adalah lulusan kedokteran. Rani adalah lulusan kedokteran. Apakah PASTI Rani seorang dokter?</i> Tangan kiri = pasti, tangan kanan = belum tentu! Kenapa terbelah? Karena kita sering menebak pakai asumsi. Hari ini kita belajar <b>SILOGISME</b> agar kesimpulan kita 100% sahih. Di akhir sesi, kalian sendiri yang akan membuktikan jawaban kasus Rani!&rdquo;
  </td>
</tr>
<tr>
  <td class="mono"><b>02:00\u201305:00</b><br>Konsep Dasar</td>
  <td>
    <b>[TENGAH ATAS]</b> <b class="blue">1.</b> Pengertian Silogisme &nbsp; <b class="blue">2.</b> Premis &amp; Kesimpulan<br>
    <b class="blue">3.</b> Pola Penalaran &nbsp; <b class="blue">4.</b> Strategi Penyelesaian<br>
    <b>[RUMUS]</b> <b><u>Premis 1 + Premis 2</u></b> <b class="red">\u2192</b> <b class="blue">Konklusi</b> <span class="red">(deduktif: umum \u2192 khusus)</span>
  </td>
  <td>
    &ldquo;Lihat kolom Kosakata di kanan: <b>Silogisme</b> adalah penalaran <i>deduktif</i> (umum ke khusus). Rumusnya: <b>Premis 1 + Premis 2 \u2192 Konklusi (\u2234)</b>. Premis umum disebut <b>Mayor</b>, premis khusus disebut <b>Minor</b>. Contoh lisan: <i>Semua mamalia bernapas dengan paru-paru; Paus adalah mamalia; \u2234 Paus bernapas dengan paru-paru.</i> Kata <i>mamalia</i> menjadi jembatan atau <b>term tengah</b>.&rdquo; <i>(Tulis Siswa 1 \u2605 di Kolom Kiri).</i>
  </td>
</tr>
<tr>
  <td class="mono"><b>05:00\u201308:00</b><br>Struktur A\u2013E\u2013I\u2013O</td>
  <td>
    <b>A:</b> <u>Semua</u> S adalah P &nbsp;&nbsp; <b>E:</b> <u>Tidak ada</u> S yang P<br>
    <b>I:</b> <u>Sebagian</u> S adalah P &nbsp; <b>O:</b> <u>Sebagian</u> S bukan P<br>
    <span class="red">*Catatan: &ldquo;Sebagian&rdquo; = minimal 1 anggota (bukan harus setengah!)</span><br>
    <b class="blue"><u>CONTOH 1: VALID</u></b> <b class="red">\u2713</b><br>
    <span class="red"><u>Semua</u></span> kucing adalah <span class="blue"><u>mamalia</u></span>. <span class="red">\u2192 Premis Mayor</span><br>
    <span class="red"><u>Semua</u></span> <span class="blue"><u>mamalia</u></span> adalah hewan. <span class="red">\u2192 Premis Minor</span><br>
    <i>(+ Diagram 3 lingkaran bersarang: Hewan \u2283 Mamalia \u2283 Kucing)</i>
  </td>
  <td>
    &ldquo;Ada 4 kalimat kategorik: <b>A, E, I, O</b>. Ingat aturan emas ini: <b>&lsquo;Sebagian&rsquo;</b> artinya <b>minimal satu anggota</b>, bukan harus separuh! Kalau ada 1 saja siswa yang atlet, <i>&lsquo;Sebagian siswa adalah atlet&rsquo;</i> sudah benar.<br>
    Lihat <b>Contoh 1</b>: kita garis bawahi <span class="red"><u>Semua</u></span> dengan merah dan term tengah <span class="blue"><u>mamalia</u></span> dengan biru. Lingkaran Kucing berada di dalam Mamalia, dan Mamalia di dalam Hewan.&rdquo; <i>(Centang <span class="red">\u2713</span> Agenda 1 &amp; 2).</i>
  </td>
</tr>
<tr>
  <td class="mono"><b>08:00\u201312:00</b><br>Valid vs. Invalid</td>
  <td>
    <b class="red">\u2234</b> <b>Semua kucing adalah hewan.</b> <span class="red">\u2192 Konklusi \u2713</span><br>
    <b class="blue"><u>CONTOH 2: INVALID</u></b> <b class="red">\u2717</b><br>
    <span class="red"><u>Semua</u></span> kucing adalah <span class="blue"><u>mamalia</u></span>. <span class="red">\u2192 Premis Mayor</span><br>
    <span class="red"><u>Semua</u></span> anjing adalah <span class="blue"><u>mamalia</u></span>. <span class="red">\u2192 Premis Minor</span><br>
    <b class="red">\u2234</b> <s style="text-decoration-color:#d71920"><b>Semua kucing adalah anjing.</b></s> <span class="red">\u2192 Konklusi \u2717</span><br>
    <span class="red">Term tengah di predikat dua kali \u2192 hubungan TERBUKA!</span><br>
    <i>(+ Diagram kucing ? anjing di dalam Mamalia &amp; Kotak <b>3 KESALAHAN UMUM</b>)</i>
  </td>
  <td>
    &ldquo;Maka pada Contoh 1, <b>\u2234 Semua kucing adalah hewan</b> bersifat <b>VALID (\u2713)</b>. Sekarang lihat <b>Contoh 2</b>: <i>Semua kucing adalah mamalia; Semua anjing adalah mamalia.</i> Apakah semua kucing adalah anjing? <b>TIDAK!</b> <i>(Coret merah!)</i> Karena term tengah <u>mamalia</u> berada di posisi predikat dua kali, lingkaran kucing dan anjing bisa terpisah total di dalam Mamalia! Catat 3 Kesalahan Umum di kotak bawah ini agar kalian tidak pernah terjebak.&rdquo;
  </td>
</tr>
</table>
'''
    return page("Layout Papan 1/3 & Script", html)


def cycle2_page():
    b2 = _embed_board(build_board_state2(), 100)
    html = sec("07", "Whiteboard Cycle 2/3 & Script (12:00\u201316:30)",
               "Layout Papan 2/3 & Script: Strategi + Contoh Soal 1 & 2",
               "Siklus Papan Kedua: Menghapus area tengah untuk menulis Strategi I\u2013C\u2013V serta membahas Contoh Soal 1 dan Contoh Soal 2") + f'''
<div class="grid2" style="grid-template-columns:1.12fr .88fr;align-items:center;margin-bottom:2mm">
  <div>{b2}</div>
  <div class="card top-blue" style="padding:2mm 2.6mm">
    <div class="ct"><span class="chip blue">SIKLUS PAPAN 2 / 3</span> &nbsp;Menit 12:00\u201316:30</div>
    <ul class="small" style="margin:0;padding-left:4mm">
      <li><b>Transisi Papan (15 detik):</b> Hapus <u>hanya</u> isi Kolom Tengah di bawah judul <b>SILOGISME</b>. Kolom Kiri dan Kolom Kanan tidak disentuh!</li>
      <li><b>Bagian Atas Kolom Tengah:</b> Gambar 3 kotak strategi <b>1. IDENTIFY \u2192 2. CONNECT \u2192 3. VERIFY</b>. Kotak ini dipertahankan sampai akhir kelas.</li>
      <li><b>Dua Contoh Soal di Papan:</b> Bahas <b>Contoh Soal 1</b> (Universal + Partikular) dan <b>Contoh Soal 2</b> (Negatif + Partikular) lengkap dengan diagram lingkaran &amp; coretan pengecoh.</li>
    </ul>
  </div>
</div>

<table class="tbl compact" style="font-size:7.6pt">
<tr>
  <th style="width:18mm">Waktu</th>
  <th style="width:65mm">Teks Persis yang Ditulis di Papan (Papan 2/3)</th>
  <th>Script Verbal Guru (Kata demi Kata) &amp; Aksi</th>
</tr>
<tr>
  <td class="mono"><b>12:00\u201313:15</b><br>Strategi 3 Langkah</td>
  <td>
    <i>[Hapus isi Kolom Tengah di bawah garis header]</i><br>
    <b>[3 KOTAK STRATEGI \u2013 BIRU &amp; PANAH MERAH]</b><br>
    <b class="blue">[1. IDENTIFY]</b> <span class="red">\u2192</span> <b class="blue">[2. CONNECT]</b> <span class="red">\u2192</span> <b class="blue">[3. VERIFY]</b><br>
    <span class="small">subjek &amp; kata kunci &nbsp;&nbsp;&nbsp; cari term tengah &nbsp;&nbsp;&nbsp; uji kesimpulan</span>
  </td>
  <td>
    &ldquo;Kakak hapus bagian tengah sebentar ya, sementara Kolom Kiri dan Kosakata tetap kita pakai. Supaya kalian bisa menjawab soal silogisme dalam 30 detik tanpa ragu, gunakan 3 langkah ini: <b>1. IDENTIFY</b> (garis bawahi kata kunci &amp; simbolkan kategori), <b>2. CONNECT</b> (cari term tengah &amp; gambar lingkarannya), lalu <b>3. VERIFY</b> (uji kesimpulan dan coret jebakan)!&rdquo;
  </td>
</tr>
<tr>
  <td class="mono"><b>13:15\u201315:00</b><br><b>Contoh Soal 1</b><br>(A + I \u2192 I)</td>
  <td>
    <b class="blue"><u>CONTOH SOAL 1</u></b> <span class="red">(Universal + Partikular)</span><br>
    <b>P1:</b> <span class="red"><u>Semua</u></span> <span class="blue"><u>siswa olimpiade (O)</u></span> ikut latihan pekanan (T).<br>
    <b>P2:</b> <span class="red"><u>Sebagian</u></span> anggota robotika (R) adalah <span class="blue"><u>siswa olimpiade (O)</u></span>.<br>
    <b>1. IDENTIFY:</b> Kata kunci <span class="red">Semua + Sebagian</span><br>
    <b>2. CONNECT:</b> Term tengah = <b class="blue">O</b> (O \u2282 T, R iris O)<br>
    <i>[Gambar lingkaran T memuat O, lalu R memotong O dengan tanda <span class="red">\u00d7</span>]</i><br>
    <b>3. VERIFY:</b> Hanya <span class="red">sebagian R</span> masuk T!<br>
    <b>\u2234 Sebagian anggota R ikut latihan (T).</b> <b class="red">\u2713 VALID</b><br>
    <span class="red">Jebakan a:</span> <s>Semua anggota R ikut latihan.</s> <span class="red">(Sebagian \u2260 Semua \u2717)</span><br>
    <span class="red">Jebakan b:</span> <s>Semua peserta latihan adalah R.</s> <span class="red">(Membalik P1 \u2717)</span>
  </td>
  <td>
    &ldquo;Kita langsung terapkan pada <b>Contoh Soal 1</b>! <i>P1: Semua siswa olimpiade ikut latihan pekanan. P2: Sebagian anggota robotika adalah siswa olimpiade.</i><br>
    Ayo langkah pertama, <b>IDENTIFY</b>: apa kata kuncinya? <span class="red"><u>Semua</u></span> di P1 dan <span class="red"><u>Sebagian</u></span> di P2! Langkah kedua, <b>CONNECT</b>: mana term tengah yang muncul dua kali? <span class="blue"><u>Siswa olimpiade (O)</u></span>! Kita gambar lingkaran O di dalam lingkaran Latihan (T). Karena sebagian anggota Robotika (R) adalah O, lingkaran R memotong O&mdash;kita beri tanda silang merah (<span class="red">\u00d7</span>) di irisannya.<br>
    Langkah ketiga, <b>VERIFY</b>: tanda <span class="red">\u00d7</span> itu otomatis berada di dalam lingkaran T, artinya <b>\u2234 Sebagian anggota robotika ikut latihan pekanan (\u2713 VALID)</b>! Kalau ada opsi <i>&lsquo;Semua anggota robotika ikut latihan&rsquo;</i>, kita coret merah karena mengubah Sebagian menjadi Semua!&rdquo;
  </td>
</tr>
<tr>
  <td class="mono"><b>15:00\u201316:30</b><br><b>Contoh Soal 2</b><br>(E + I \u2192 O)</td>
  <td>
    <b class="blue"><u>CONTOH SOAL 2</u></b> <span class="red">(Negatif Universal + Partikular)</span><br>
    <b>P1:</b> <span class="red"><u>Tidak ada</u></span> <span class="blue"><u>peserta ujian daring (P)</u></span> yg boleh buka buku (B).<br>
    <b>P2:</b> <span class="red"><u>Sebagian</u></span> pelajar kelas XII (X) adalah <span class="blue"><u>peserta ujian daring (P)</u></span>.<br>
    <b>1. IDENTIFY:</b> Kata kunci <span class="red">Tidak ada (E) + Sebagian (I)</span><br>
    <b>2. CONNECT:</b> Term tengah = <b class="blue">P</b> (P pisah dari B)<br>
    <i>[Gambar lingkaran P terpisah dari B; X memotong P dengan tanda <span class="red">\u00d7</span>]</i><br>
    <b>3. VERIFY:</b> X yang di P pasti di luar B!<br>
    <b>\u2234 Sebagian pelajar XII tidak boleh buka buku.</b> <b class="red">\u2713</b><br>
    <span class="red">Jebakan a:</span> <s>Semua pelajar XII tak boleh buka buku.</s> <span class="red">(\u2717)</span><br>
    <span class="red">Jebakan b:</span> <s>Sebagian pelajar XII boleh buka buku.</s> <span class="red">(Asumsi \u2717)</span>
  </td>
  <td>
    &ldquo;Sekarang <b>Contoh Soal 2</b> di bawahnya: bagaimana kalau premis pertamanya negatif? <i>P1: Tidak ada peserta ujian daring yang boleh buka buku. P2: Sebagian pelajar kelas XII adalah peserta ujian daring.</i><br>
    <b>IDENTIFY</b>: <span class="red"><u>Tidak ada</u></span> dan <span class="red"><u>Sebagian</u></span>. <b>CONNECT</b>: term tengahnya adalah <span class="blue"><u>peserta ujian daring (P)</u></span>. Kita gambar lingkaran P terpisah total dari lingkaran Buka Buku (B). Lalu lingkaran Pelajar XII (X) memotong P di tanda <span class="red">\u00d7</span>.<br>
    <b>VERIFY</b>: pelajar kelas XII pada tanda <span class="red">\u00d7</span> berada di dalam P yang terlarang buka buku. Maka kesimpulan yang sahih adalah: <b>\u2234 Sebagian pelajar kelas XII tidak boleh buka buku (\u2713)</b>! Jangan terjebak memilih <i>&lsquo;Sebagian pelajar XII boleh buka buku&rsquo;</i> karena premis tidak memberi informasi apa pun tentang pelajar XII di luar P!&rdquo; <i>(Tulis Siswa 2 \u2605 di Kolom Kiri).</i>
  </td>
</tr>
</table>
'''
    return page("Layout Papan 2/3 & Script", html)


def cycle3_page():
    b3 = _embed_board(build_board_state3(), 100)
    html = sec("07", "Whiteboard Cycle 3/3 & Script (16:30\u201320:00)",
               "Layout Papan 3/3 & Script: Contoh Soal 3 & Penutup",
               "Siklus Papan Ketiga: Pembahasan Contoh Soal 3 (Tantangan 3 Premis UTBK), Jawaban Kasus Rani, dan Kotak Inti Materi") + f'''
<div class="grid2" style="grid-template-columns:1.12fr .88fr;align-items:center;margin-bottom:2mm">
  <div>{b3}</div>
  <div class="card top-red" style="padding:2mm 2.6mm">
    <div class="ct"><span class="chip red">SIKLUS PAPAN 3 / 3</span> &nbsp;Menit 16:30\u201320:00</div>
    <ul class="small" style="margin:0;padding-left:4mm">
      <li><b>Transisi Papan (15 detik):</b> <u>Biarkan</u> 3 kotak <b>IDENTIFY \u2192 CONNECT \u2192 VERIFY</b> tetap di atas Kolom Tengah! Hapus hanya kotak Contoh Soal 1 &amp; 2 di bawahnya.</li>
      <li><b>Contoh Soal 3 (Level Challenge):</b> Soal rantai 3 premis bergaya UTBK-SNBT beserta eliminasi 4 opsi di papan tulis.</li>
      <li><b>Penutup Mengikat (Loop Closure):</b> Menjawab tuntas Pertanyaan Pembuka (kasus Rani), menulis kotak <b>INTI MATERI</b> di Kolom Kanan bawah, dan mencentang Agenda 3 (\u2713).</li>
    </ul>
  </div>
</div>

<table class="tbl compact" style="font-size:7.6pt">
<tr>
  <th style="width:18mm">Waktu</th>
  <th style="width:65mm">Teks Persis yang Ditulis di Papan (Papan 3/3)</th>
  <th>Script Verbal Guru (Kata demi Kata) &amp; Aksi</th>
</tr>
<tr>
  <td class="mono"><b>16:30\u201318:30</b><br><b>Contoh Soal 3</b><br>(Challenge: 3 Premis)</td>
  <td>
    <i>[Hapus area Soal 1 &amp; 2; pertahankan 3 kotak Strategi di atas!]</i><br>
    <b class="red"><u>CONTOH SOAL 3 \u2014 CHALLENGE</u></b> <span class="blue">(Rantai 3 Premis)</span><br>
    <b>P1:</b> <span class="red"><u>Semua</u></span> <span class="blue"><u>lulusan try out (L)</u></span> adalah siswa <span class="blue"><u>disiplin belajar (D)</u></span>.<br>
    <b>P2:</b> <span class="red"><u>Semua</u></span> siswa <span class="blue"><u>disiplin belajar (D)</u></span> mengatur jadwal harian (J).<br>
    <b>P3:</b> <span class="red"><u>Sebagian</u></span> anggota klp. belajar (K) adalah <span class="blue"><u>lulusan try out (L)</u></span>.<br>
    <b>1. IDENTIFY:</b> L, D, J, K | <span class="red">Semua (2x) + Sebagian</span><br>
    <b>2. CONNECT:</b> P1+P2 (lewat D): <span class="red">L \u2282 D \u2282 J \u2192 L \u2282 J</span><br>
    &nbsp;&nbsp;&nbsp;&nbsp;+ P3 (lewat L): <b>Sebagian K masuk L &amp; J!</b><br>
    <i>[Gambar 3 lingkaran bersarang J \u2283 D \u2283 L dipotong K (<span class="red">\u00d7</span>)]</i><br>
    <b>3. VERIFY:</b> Uji opsi terhadap rantai L \u2282 D \u2282 J:<br>
    <s>a) Semua anggota K disiplin belajar.</s> <span class="red">\u2717 (Sebagian \u2260 Semua)</span><br>
    <s>b) Semua pengatur jadwal lulus try out.</s> <span class="red">\u2717 (Membalik J \u2282 L)</span><br>
    <b class="blue">c) Sebagian anggota K mengatur jadwal harian.</b> <b class="red">\u2713 VALID!</b><br>
    <s>d) Sebagian anggota K TIDAK mengatur jadwal.</s> <span class="red">\u2717 (Asumsi luar!)</span><br>
    <b>\u2234 Jawaban C: Sebagian anggota K mengatur jadwal harian.</b>
  </td>
  <td>
    &ldquo;Sekarang kita masuk ke <b>Papan 3</b> untuk <b>Contoh Soal 3 (Level Challenge UTBK)</b>! Bagaimana kalau soalnya punya <b>3 premis</b>? Jangan panik, kita sambung bertahap pakai 3 kotak strategi di atas!<br>
    <b>1. IDENTIFY</b>: ada 4 kategori (L, D, J, K) dengan kata kunci <span class="red"><u>Semua</u></span>, <span class="red"><u>Semua</u></span>, dan <span class="red"><u>Sebagian</u></span>.<br>
    <b>2. CONNECT</b>: kita sambung P1 dan P2 dulu lewat term tengah <span class="blue"><u>disiplin belajar (D)</u></span>. Karena semua L adalah D, dan semua D mengatur jadwal (J), terbentuk rantai bersarang: <b>L \u2282 D \u2282 J</b>. Artinya seluruh L berada di dalam J! Sekarang sambungkan P3 lewat term tengah kedua yaitu <span class="blue"><u>lulusan try out (L)</u></span>: sebagian kelompok belajar (K) masuk ke lingkaran terdalam L (tanda <span class="red">\u00d7</span>), sehingga otomatis ikut berada di dalam D dan J!<br>
    <b>3. VERIFY</b>: mari kita uji opsi a sampai d! Opsi (a) kita coret merah karena mengubah <i>Sebagian</i> jadi <i>Semua</i>. Opsi (b) kita coret karena membalik arah rantai dari J ke L. Opsi (d) kita coret karena menebak anggota K di luar L. Maka yang 100% valid adalah <b>(c) Sebagian anggota kelompok belajar mengatur jadwal harian (\u2713)</b>!&rdquo; <i>(Tulis Siswa 3 \u2605 di Kolom Kiri).</i>
  </td>
</tr>
<tr>
  <td class="mono"><b>18:30\u201320:00</b><br>Jawaban Kasus Rani &amp; Penutup</td>
  <td>
    <b>[KOTAK BAWAH TENGAH]</b><br>
    <b class="blue"><u>JAWABAN PERTANYAAN PEMBUKA (KASUS RANI):</u></b><br>
    P1: Semua dokter (D) lulusan kedokteran (L) \u2192 <b class="blue">D \u2282 L</b><br>
    P2: Rani lulusan kedokteran (L) \u2192 <b class="blue">Rani \u2208 L</b><br>
    <span class="red">CONNECT:</span> L di predikat 2x \u2192 Rani bisa di luar D!<br>
    <b>\u2234 &ldquo;Rani pasti dokter&rdquo; = <span class="red">INVALID \u2717 (Belum tentu!)</span></b><br>
    <b>[KOLOM KIRI]</b> Tulis <b class="red">\u2717 Belum tentu! (D \u2282 L)</b> &amp; centang <span class="red">\u2713</span> Agenda 3.<br>
    <b>[KOLOM KANAN BAWAH \u2013 KOTAK MERAH]</b><br>
    <b class="red">INTI MATERI:</b> <b class="blue">Kesimpulan logis HARUS mengikuti <span class="red"><u>PREMIS</u></span>, bukan asumsi atau pengetahuan pribadi.</b>
  </td>
  <td>
    &ldquo;Terakhir, kita kembali ke <b>Pertanyaan Pembuka tentang Rani</b>! <i>Semua dokter adalah lulusan kedokteran</i> berarti lingkaran Dokter (D) ada di dalam lingkaran Lulusan Kedokteran (L). <i>Rani adalah lulusan kedokteran</i> berarti Rani ada di dalam lingkaran besar L. Apakah Rani wajib berada di dalam lingkaran kecil Dokter? <b>TIDAK!</b> Term tengah L ada di predikat dua kali, sehingga Rani bisa berada di luar lingkaran Dokter. Jadi <i>&lsquo;Rani pasti dokter&rsquo;</i> adalah <b>INVALID (\u2717)</b>!<br>
    Kakak tutup dengan menulis kotak <b>INTI MATERI</b> di pojok kanan bawah: <b>Kesimpulan yang logis HARUS mengikuti informasi dalam PREMIS, bukan sekadar asumsi atau pengetahuan pribadi.</b> Ketiga agenda belajar kita hari ini selesai (<span class="red">\u2713</span>). Terima kasih teman-teman, sampai jumpa!&rdquo;
  </td>
</tr>
</table>
'''
    return page("Layout Papan 3/3 & Script", html)
