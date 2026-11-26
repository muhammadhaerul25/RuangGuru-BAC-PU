# -*- coding: utf-8 -*-
"""Generator Slide Deck Widescreen 16:9 Terpisah (PDF Slide & PPTX):
- Slides_Whiteboard_and_Script_PU_Silogisme_Brain_Academy.pdf
- Slides_Whiteboard_and_Script_PU_Silogisme_Brain_Academy.pptx

Menampilkan 3 siklus layout papan tulis tiga kolom Ruangguru, tulisan persis di papan,
script mengajar kata demi kata (word-for-word), dan 3 contoh soal yang dibahas di papan.
"""
import pathlib
import subprocess
import pymupdf

from board import build_board_state1, build_board_state2, build_board_state3

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

SLIDE_CSS = """
@page { size: 297mm 167.0625mm; margin: 0; }
:root{
  --navy:#123B5D;--blue:#2878B5;--red:#D71920;--gold:#D9A441;
  --lg:#F3F5F7;--ink:#1d2b3a;--mut:#5a6b7b;--line:#d5dce2;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;font-family:"Segoe UI","Inter",Arial,sans-serif;color:var(--ink);font-size:10.5pt;line-height:1.36;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{width:297mm;height:167.0625mm;position:relative;overflow:hidden;break-after:page;page-break-after:always;background:#fff}
.slide:last-child{break-after:auto;page-break-after:auto}
.shdr{position:absolute;top:0;left:0;right:0;height:15.5mm;background:var(--navy);color:#fff;display:flex;align-items:center;padding:0 10mm;justify-content:space-between;border-bottom:1.1mm solid var(--gold)}
.shdr .stitle{font-size:14pt;font-weight:800;letter-spacing:.01em;display:flex;align-items:center;gap:3mm}
.shdr .sbadge{background:var(--gold);color:var(--navy);font-weight:800;font-size:8.5pt;padding:.8mm 2.8mm;border-radius:4mm;text-transform:uppercase;letter-spacing:.06em}
.shdr .smeta{font-size:8.5pt;color:#c7d8e8;font-weight:600}
.sbody{position:absolute;top:18.5mm;left:10mm;right:10mm;bottom:10.5mm}
.sftr{position:absolute;bottom:0;left:0;right:0;height:8mm;background:var(--lg);border-top:.25mm solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:0 10mm;font-size:7.8pt;color:var(--mut)}
.sftr b{color:var(--navy)}
/* cover slide */
.slide.cover{background:linear-gradient(135deg,#0a2339 0%,#123B5D 58%,#1e6091 100%);color:#fff}
.cover-wrap{position:absolute;inset:12mm 14mm;display:grid;grid-template-columns:1.08fr .92fr;gap:8mm;align-items:center}
.cover-tag{display:inline-block;border:.4mm solid var(--gold);color:var(--gold);padding:1mm 3.5mm;border-radius:5mm;font-size:8.5pt;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-bottom:3mm}
.cover-h1{font-size:28pt;font-weight:800;line-height:1.08;margin:0 0 3mm;color:#fff}
.cover-sub{font-size:13pt;color:#e0ecf6;margin:0 0 4mm;font-weight:500}
.cover-bar{width:28mm;height:1.5mm;background:var(--gold);border-radius:1mm;margin-bottom:4mm}
.cover-pills{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin-top:4mm}
.cpill{background:rgba(255,255,255,.1);border:.25mm solid rgba(255,255,255,.22);border-radius:2mm;padding:2.2mm 3mm;font-size:8.8pt}
.cpill b{display:block;color:var(--gold);font-size:7.6pt;text-transform:uppercase;letter-spacing:.08em}
/* components */
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:4.5mm;height:100%}
.cols-board{display:grid;grid-template-columns:1.28fr .72fr;gap:4.5mm;height:100%;align-items:center}
.cols-q{display:grid;grid-template-columns:.96fr 1.04fr;gap:4.5mm;height:100%}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm}
.panel{border:.3mm solid var(--line);border-radius:2.4mm;background:#fff;padding:3mm 3.6mm;display:flex;flex-direction:column}
.panel.navy{border-top:1.2mm solid var(--navy)}
.panel.blue{border-top:1.2mm solid var(--blue)}
.panel.red{border-top:1.2mm solid var(--red)}
.panel.gold{border-top:1.2mm solid var(--gold);background:#fdfaf2}
.panel.board-bg{background:#fafcfd;border:.4mm solid var(--navy);border-top:1.4mm solid var(--navy)}
.ptitle{font-size:10.6pt;font-weight:800;color:var(--navy);margin:0 0 2mm;padding-bottom:1.2mm;border-bottom:.25mm solid var(--lg);display:flex;align-items:center;justify-content:space-between}
.red{color:var(--red)}.blue{color:var(--blue)}.navy{color:var(--navy)}.mut{color:var(--mut)}
.chip{display:inline-block;padding:.4mm 2.4mm;border-radius:4mm;font-size:7.8pt;font-weight:800;background:var(--navy);color:#fff}
.chip.blue{background:var(--blue);color:#fff}.chip.red{background:var(--red);color:#fff}.chip.gold{background:var(--gold);color:var(--navy)}
.hand{font-family:Kalam,'Segoe Print',cursive;font-size:10.4pt;line-height:1.38;background:#fff;border:.35mm solid #9aa5b1;border-left:1.3mm solid var(--navy);border-radius:1.8mm;padding:2.2mm 3mm;margin-bottom:2mm}
.script-box{background:#f4f8fc;border-left:1.3mm solid var(--blue);border-radius:1.8mm;padding:2.2mm 3mm;margin-bottom:2mm;font-size:9.3pt;line-height:1.36}
.script-box.red-b{background:#fdf3f3;border-left-color:var(--red)}
.script-box.gold-b{background:#fbf5e6;border-left-color:var(--gold)}
.script-box .st{font-weight:800;color:var(--navy);font-size:8.6pt;text-transform:uppercase;letter-spacing:.04em;margin-bottom:.7mm;display:flex;justify-content:space-between}
.script-box q{quotes:none;font-style:italic;color:#13283c}
table{border-collapse:collapse;width:100%}
.stbl{font-size:8.9pt}
.stbl th{background:var(--navy);color:#fff;padding:1.5mm 2.2mm;text-align:left;font-weight:700;border:.2mm solid var(--navy)}
.stbl td{padding:1.4mm 2.2mm;border:.2mm solid var(--line);vertical-align:top}
.stbl tr:nth-child(even) td{background:var(--lg)}
.stbl td.c,.stbl th.c{text-align:center}
ul,ol{margin:0;padding-left:4.8mm}
li{margin-bottom:1mm}
.small{font-size:8.7pt;line-height:1.32}
.mk{display:inline-block;width:2.8mm;height:2.8mm;border-radius:50%;margin-right:1mm;vertical-align:-.3mm}
"""


def _slide(num, total, badge_txt, title, meta, body_html):
    return f'''<div class="slide">
  <div class="shdr">
    <div class="stitle"><span class="sbadge">{badge_txt}</span><span>{title}</span></div>
    <div class="smeta">{meta}</div>
  </div>
  <div class="sbody">{body_html}</div>
  <div class="sftr">
    <span><b>BRAIN ACADEMY \u2013 RUANGGURU</b> &middot; Panduan Papan Tulis Tiga Kolom, Script Mengajar &amp; 3 Contoh Soal Silogisme</span>
    <span><b>Slide {num} / {total}</b></span>
  </div>
</div>'''


def build_all_slides():
    b1_svg = build_board_state1()
    b2_svg = build_board_state2()
    b3_svg = build_board_state3()

    def b_fit(svg_str, max_h="134mm"):
        return svg_str.replace(
            'width="1000" height="672"',
            f'style="width:100%;max-height:{max_h};height:auto;display:block;margin:0 auto;border-radius:2mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.22)"'
        )

    slides_raw = []

    # ----------------------------------------------------------------- SLIDE 1: COVER
    s1 = f'''<div class="slide cover">
  <div class="cover-wrap">
    <div>
      <div style="font-weight:800;letter-spacing:.18em;font-size:9pt;color:#c7d8e8;margin-bottom:4mm">BRAIN ACADEMY <span style="color:var(--gold)">\u2013</span> RUANGGURU</div>
      <span class="cover-tag">Slide Deck Panduan Papan Tulis &amp; Script &middot; 20 Menit</span>
      <h1 class="cover-h1">SILOGISME:<br>Panduan Papan Tulis &amp; Script Mengajar</h1>
      <div class="cover-bar"></div>
      <p class="cover-sub">3 Siklus Layout Papan Tulis Tiga Kolom, Naskah Verbal Kata demi Kata (<i>Word-for-Word</i>), dan Pembahasan 3 Contoh Soal di Papan</p>
      <div class="cover-pills">
        <div class="cpill"><b>Struktur Papan</b>3 Kolom Ruangguru (Kiri 24% &middot; Tengah 49% &middot; Kanan 27%)</div>
        <div class="cpill"><b>Rotasi Materi</b>3 Siklus Kolom Tengah (Papan 1/3, 2/3, dan 3/3)</div>
        <div class="cpill"><b>Latihan di Papan</b>3 Contoh Soal Berjenjang + Kasus Pembuka (Rani)</div>
        <div class="cpill"><b>Kode Spidol</b>Hitam (Teks) &middot; Biru (Judul/Konsep) &middot; Merah (Kunci/Panah)</div>
      </div>
    </div>
    <div>{b_fit(b1_svg, "128mm")}</div>
  </div>
</div>'''
    slides_raw.append(s1)

    # ----------------------------------------------------------------- SLIDE 2: ARSITEKTUR 3 SIKLUS PAPAN
    s2_body = '''<div class="cols2">
  <div class="panel navy">
    <div class="ptitle"><span>1. Aturan Bingkai Permanen vs. Area Berganti</span><span class="chip">Manajemen Papan</span></div>
    <p class="small" style="margin:0 0 2mm">Agar papan tulis fisik tidak penuh sesak selama 20 menit namun struktur tiga kolom Ruangguru tetap rapi:</p>
    <table class="stbl" style="margin-bottom:2.2mm">
      <tr><th style="width:36mm">Area Papan</th><th>Status Selama 20 Menit</th></tr>
      <tr><td><b>Garis 3 Kolom &amp; Header</b></td><td><b class="navy">PERMANEN</b> (Digambar sebelum kelas dengan penggaris, spidol navy/hitam tebal).</td></tr>
      <tr><td><b>Kolom Kiri (24%)</b></td><td><b class="navy">PERMANEN</b> (Tanggal, Identitas Guru, Pertanyaan Pembuka Rani, Agenda 1\u20133, Kotak \u2605 Nama Siswa). Hanya ditambah centang <b class="red">\u2713</b> &amp; nama siswa.</td></tr>
      <tr><td><b>Kolom Kanan (27%)</b></td><td><b class="navy">PERMANEN</b> (Judul KOSAKATA + 7 baris <b>Istilah hitam</b> : <span class="red">Arti merah</span>). Pada menit 18:30 ditambah kotak <b class="red">INTI MATERI</b> di bawahnya.</td></tr>
      <tr><td><b>Header Tengah</b></td><td><b class="blue">PERMANEN</b>: Judul besar <b class="blue"><u>SILOGISME</u></b> (biru, garis bawah merah).</td></tr>
      <tr><td><b>Isi Kolom Tengah (49%)</b></td><td><b class="red">BERGANTI 3 KALI</b> mengikuti 3 siklus pembelajaran (Papan 1/3 \u2192 Papan 2/3 \u2192 Papan 3/3).</td></tr>
    </table>
    <div class="ptitle" style="margin-top:1mm"><span>2. Konvensi Warna Spidol</span><span class="chip gold">Wajib Konsisten</span></div>
    <div class="small" style="display:grid;grid-template-columns:1fr 1fr;gap:1.5mm 3mm">
      <div><span class="mk" style="background:#1b1b1f"></span><b>Hitam:</b> Kalimat premis, istilah kosakata, teks umum.</div>
      <div><span class="mk" style="background:#1c5fd0"></span><b class="blue">Biru:</b> Judul, subjudul, nomor, <u>term tengah</u>, kotak strategi.</div>
      <div><span class="mk" style="background:#d71920"></span><b class="red">Merah:</b> Kata kunci (<u>Semua/Sebagian</u>), panah, arti kosakata, \u2234, \u2713, \u2717.</div>
      <div><span class="mk" style="background:#0d2240"></span><b>Navy/Hitam Tebal:</b> Garis pembagi 3 kolom &amp; garis header.</div>
    </div>
  </div>

  <div class="panel blue">
    <div class="ptitle"><span>3. Peta 3 Siklus Kolom Tengah (20 Menit)</span><span class="chip blue">3 Kali Layout</span></div>
    <div class="script-box" style="margin-bottom:2.2mm">
      <div class="st"><span><span class="chip">PAPAN 1 / 3</span> &nbsp;Menit 00:00 \u2013 12:00 (12 Menit)</span><span>Konsep &amp; Valid vs. Invalid</span></div>
      <ul class="small">
        <li><b>00:00\u201302:00:</b> Tulis judul <b class="blue">SILOGISME</b> &amp; Pertanyaan Pembuka (kasus Rani) di Kolom Kiri.</li>
        <li><b>02:00\u201305:00:</b> Tulis 4 Poin Konsep &amp; Rumus <b>Premis 1 + Premis 2 \u2192 Konklusi</b>.</li>
        <li><b>05:00\u201308:00:</b> Tulis 4 Pola Kategorik (<b>A, E, I, O</b>), catatan <i>&ldquo;Sebagian = min. 1&rdquo;</i>, &amp; Premis Contoh 1.</li>
        <li><b>08:00\u201312:00:</b> Tulis Konklusi <b>Contoh 1 (Valid \u2713)</b>, <b>Contoh 2 (Invalid \u2717)</b>, diagram, &amp; <b>3 Kesalahan Umum</b>.</li>
      </ul>
    </div>
    <div class="script-box" style="margin-bottom:2.2mm">
      <div class="st"><span><span class="chip blue">PAPAN 2 / 3</span> &nbsp;Menit 12:00 \u2013 16:30 (4,5 Menit)</span><span>Strategi + Contoh Soal 1 &amp; 2</span></div>
      <ul class="small">
        <li><b>Transisi 1 (12:00):</b> Hapus <u>hanya</u> isi Kolom Tengah di bawah judul SILOGISME.</li>
        <li><b>12:00\u201313:15:</b> Gambar 3 kotak permanen <b class="blue">1. IDENTIFY \u2192 2. CONNECT \u2192 3. VERIFY</b> di atas Kolom Tengah.</li>
        <li><b>13:15\u201315:00:</b> Tulis &amp; bahas <b>Contoh Soal 1</b> (Universal + Partikular: Siswa Olimpiade &amp; Robotika).</li>
        <li><b>15:00\u201316:30:</b> Tulis &amp; bahas <b>Contoh Soal 2</b> (Negatif + Partikular: Peserta Ujian Daring &amp; Pelajar XII).</li>
      </ul>
    </div>
    <div class="script-box red-b" style="margin-bottom:0">
      <div class="st"><span><span class="chip red">PAPAN 3 / 3</span> &nbsp;Menit 16:30 \u2013 20:00 (3,5 Menit)</span><span>Contoh Soal 3 + Penutup</span></div>
      <ul class="small">
        <li><b>Transisi 2 (16:30):</b> Pertahankan 3 kotak strategi di atas; hapus hanya area Contoh Soal 1 &amp; 2.</li>
        <li><b>16:30\u201318:30:</b> Tulis &amp; bahas <b>Contoh Soal 3 (Level Challenge: Rantai 3 Premis UTBK)</b>.</li>
        <li><b>18:30\u201320:00:</b> Tulis bukti <b>Jawaban Kasus Rani (\u2717 Belum tentu dokter!)</b> + Kotak <b class="red">INTI MATERI</b> di Kolom Kanan.</li>
      </ul>
    </div>
  </div>
</div>'''
    slides_raw.append((2, "Arsitektur Papan", "Strategi 3 Siklus Layout Papan Tulis Tiga Kolom", "Manajemen Ruang Papan 20 Menit", s2_body))

    # ----------------------------------------------------------------- SLIDE 3: VISUAL PAPAN 1/3
    s3_body = f'''<div class="cols-board">
  <div>{b_fit(b1_svg, "135mm")}</div>
  <div class="panel navy" style="height:100%">
    <div class="ptitle"><span>Blueprint Visual: PAPAN 1 / 3</span><span class="chip">00:00 \u2013 12:00</span></div>
    <p class="small" style="margin:0 0 2mm">Kondisi papan tulis pada akhir menit ke-12 sebelum penghapusan pertama:</p>
    <ol class="small" style="padding-left:4.5mm">
      <li><b>Kolom Kiri:</b> Pertanyaan Pembuka (kasus Rani) sudah tertulis; Agenda 1 dan 2 sudah dicentang (<b class="red">\u2713</b>); Siswa 1 sudah mendapat bintang (<b class="red">\u2605</b>).</li>
      <li><b>Kolom Tengah Atas:</b> 4 Poin Konsep + Rumus Deduktif + 4 Pola Kategorik (A, E, I, O) + catatan merah <i>&ldquo;Sebagian = minimal 1 anggota!&rdquo;</i>.</li>
      <li><b>Kolom Tengah Tengah:</b> Perbandingan langsung <b>CONTOH 1: VALID \u2713</b> (rantai Kucing \u2282 Mamalia \u2282 Hewan) vs. <b>CONTOH 2: INVALID \u2717</b> (term tengah <i>mamalia</i> di posisi predikat dua kali, konklusi dicoret merah).</li>
      <li><b>Kolom Tengah Bawah:</b> Kotak merah <b>3 KESALAHAN UMUM</b> (Membalik &ldquo;Semua&rdquo;, Berbagi kategori, Asumsi luar).</li>
      <li><b>Kolom Kanan:</b> Daftar 7 Kosakata sudah lengkap; ruang bawah masih disiapkan untuk kotak Inti Materi saat penutup.</li>
    </ol>
    <div class="script-box gold-b" style="margin-top:auto;margin-bottom:0">
      <div class="st"><span>Tips Menulis Papan 1/3</span><span>Durasi Tulis \u2248 5,5 mnt</span></div>
      <div class="small">Selalu garis bawahi kata kuantitas (<b class="red"><u>Semua</u></b>) dengan spidol merah dan term tengah (<b class="blue"><u>mamalia</u></b>) dengan spidol biru sambil mengucapkan kalimatnya.</div>
    </div>
  </div>
</div>'''
    slides_raw.append((3, "Papan 1/3 (Visual)", "Layout Papan 1/3: Konsep Dasar & Valid vs. Invalid", "Menit 00:00 \u2013 12:00", s3_body))

    # ----------------------------------------------------------------- SLIDE 4: SCRIPT PAPAN 1/3 (PART A: 00:00-08:00)
    s4_body = '''<div class="cols-q">
  <div class="panel board-bg">
    <div class="ptitle"><span>Teks Persis yang Ditulis di Papan (00:00\u201308:00)</span><span class="chip">Papan 1/3 &middot; Bagian A</span></div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[1] HEADER TENGAH &amp; KOLOM KIRI (00:00\u201302:00)</div>
      <div style="font-size:15pt;color:#1c5fd0;font-weight:700;text-align:center;text-decoration:underline;text-decoration-color:#d71920">SILOGISME</div>
      <div><b class="red"><u>Pertanyaan Pembuka</u></b></div>
      <div>Semua dokter adalah lulusan kedokteran. Rani adalah lulusan kedokteran. Apakah pasti Rani seorang dokter?</div>
      <div><b class="red">Pasti? \u2192 cek premisnya!</b></div>
    </div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[2] KOLOM TENGAH ATAS: KONSEP &amp; RUMUS (02:00\u201305:00)</div>
      <div><b class="blue">1.</b> Pengertian Silogisme &nbsp;&nbsp; <b class="blue">2.</b> Premis &amp; Kesimpulan</div>
      <div><b class="blue">3.</b> Pola Penalaran &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b class="blue">4.</b> Strategi Penyelesaian</div>
      <div><b style="text-decoration:underline;text-decoration-color:#1c5fd0">Premis 1 + Premis 2</b> <b class="red">\u2192</b> <b class="blue">Konklusi</b> <span class="red">(deduktif: umum \u2192 khusus)</span></div>
    </div>
    <div class="hand" style="margin-bottom:0">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[3] POLA KATEGORIK &amp; PREMIS CONTOH 1 (05:00\u201308:00)</div>
      <div><b>A:</b> <u style="text-decoration-color:#d71920">Semua</u> S adalah P &nbsp;&nbsp;&nbsp;&nbsp; <b>E:</b> <u style="text-decoration-color:#d71920">Tidak ada</u> S yang P</div>
      <div><b>I:</b> <u style="text-decoration-color:#d71920">Sebagian</u> S adalah P &nbsp; <b>O:</b> <u style="text-decoration-color:#d71920">Sebagian</u> S bukan P</div>
      <div class="red"><b>*Catatan: &ldquo;Sebagian&rdquo; = minimal 1 anggota (bukan harus setengah!)</b></div>
      <div style="margin-top:1mm"><b class="blue"><u>CONTOH 1: VALID</u></b> <b class="red">\u2713</b></div>
      <div><u style="text-decoration-color:#d71920">Semua</u> kucing adalah <u style="text-decoration-color:#1c5fd0">mamalia</u>. <b class="red">\u2192 Premis Mayor</b></div>
      <div><u style="text-decoration-color:#d71920">Semua</u> <u style="text-decoration-color:#1c5fd0">mamalia</u> adalah hewan. <b class="red">\u2192 Premis Minor</b></div>
    </div>
  </div>

  <div class="panel blue">
    <div class="ptitle"><span>Script Verbal Guru (Kata demi Kata) &amp; Interaksi</span><span class="chip blue">Menit 00:00\u201308:00</span></div>
    <div class="script-box">
      <div class="st"><span>Segmen 1 &middot; Opening &amp; Hook</span><span>00:00 \u2013 02:00</span></div>
      <q>&ldquo;Selamat sore teman-teman Brain Academy! Sebelum mulai, jawab teka-teki 10 detik di kolom kiri ini: <b>Semua dokter adalah lulusan kedokteran. Rani adalah lulusan kedokteran. Apakah PASTI Rani seorang dokter?</b><br>
      Yang yakin <b>PASTI dokter</b>, angkat tangan kiri! Yang menjawab <b>BELUM TENTU</b>, angkat tangan kanan! Nah, kenapa terbelah? Karena kita sering menebak pakai perasaan. Hari ini kita belajar <b>SILOGISME</b> supaya kesimpulan kita 100% sahih. Di akhir sesi nanti, kalian sendiri yang akan membuktikan jawaban kasus Rani!&rdquo;</q>
    </div>
    <div class="script-box">
      <div class="st"><span>Segmen 2 &middot; Concept Introduction</span><span>02:00 \u2013 05:00</span></div>
      <q>&ldquo;Lirik kolom Kosakata di kanan: <b>Silogisme</b> adalah penalaran <i>deduktif</i> (dari umum ke khusus). Rumusnya: <b>Premis 1 + Premis 2 \u2192 Konklusi (\u2234)</b>. Premis umum disebut <b>Mayor</b>, premis khusus disebut <b>Minor</b>.<br>
      Contoh lisan: <i>Premis 1: Semua mamalia bernapas dengan paru-paru. Premis 2: Paus adalah mamalia.</i> Maka konklusinya apa? Tepat: <i>Paus bernapas dengan paru-paru!</i> Kata <b>mamalia</b> yang menyambungkan keduanya disebut <b>term tengah</b>.&rdquo;</q> <span class="small mut">(Tulis Siswa 1 \u2605 di Kolom Kiri).</span>
    </div>
    <div class="script-box" style="margin-bottom:0">
      <div class="st"><span>Segmen 3 &middot; Logical Structure (A\u2013E\u2013I\u2013O)</span><span>05:00 \u2013 08:00</span></div>
      <q>&ldquo;Di soal UTBK, pernyataan kategorik punya 4 bentuk: <b>A, E, I, O</b>. Satu aturan emas yang wajib dicatat: kata <b>&lsquo;Sebagian&rsquo;</b> artinya <b>minimal satu anggota</b>&mdash;bukan harus setengah! Kalau ada 1 saja siswa yang atlet, <i>&lsquo;Sebagian siswa adalah atlet&rsquo;</i> sudah benar.<br>
      Sekarang lihat <b>Contoh 1</b>: kita garis bawahi kata kuncinya (<b class="red">Semua</b>) dengan merah dan term tengahnya (<b class="blue">mamalia</b>) dengan biru. Lingkaran Kucing berada di dalam Mamalia, dan Mamalia berada di dalam Hewan.&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((4, "Script Papan 1/3 (A)", "Tulisan Papan & Script: Opening, Konsep & Pola A\u2013E\u2013I\u2013O", "Menit 00:00 \u2013 08:00", s4_body))

    # ----------------------------------------------------------------- SLIDE 5: SCRIPT PAPAN 1/3 (PART B: 08:00-12:00)
    s5_body = '''<div class="cols-q">
  <div class="panel board-bg">
    <div class="ptitle"><span>Teks Persis yang Ditulis di Papan (08:00\u201312:00)</span><span class="chip red">Papan 1/3 &middot; Bagian B</span></div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[4] KONKLUSI CONTOH 1 (VALID \u2713)</div>
      <div><b class="red">\u2234</b> <b>Semua kucing adalah hewan.</b> <b class="red">\u2192 Konklusi \u2713</b></div>
      <div class="small mut" style="font-family:'Segoe UI',Arial">+ Diagram 3 lingkaran bersarang: <b>Hewan \u2283 Mamalia \u2283 Kucing</b></div>
    </div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[5] CONTOH 2: INVALID (\u2717) &amp; DIAGRAM TERPISAH</div>
      <div><b class="blue"><u>CONTOH 2: INVALID</u></b> <b class="red">\u2717</b></div>
      <div><u style="text-decoration-color:#d71920">Semua</u> kucing adalah <u style="text-decoration-color:#1c5fd0">mamalia</u>. <b class="red">\u2192 Premis Mayor</b></div>
      <div><u style="text-decoration-color:#d71920">Semua</u> anjing adalah <u style="text-decoration-color:#1c5fd0">mamalia</u>. <b class="red">\u2192 Premis Minor</b></div>
      <div><b class="red">\u2234</b> <s style="text-decoration-color:#d71920;text-decoration-thickness:2.2px"><b>Semua kucing adalah anjing.</b></s> <b class="red">\u2192 Konklusi \u2717</b></div>
      <div class="red"><b>Term tengah di predikat dua kali \u2192 hubungan TERBUKA!</b></div>
      <div class="small mut" style="font-family:'Segoe UI',Arial">+ Diagram lingkaran besar <b>Mamalia</b> memuat lingkaran <b class="blue">kucing</b> <b class="red">?</b> <b class="red">anjing</b> terpisah.</div>
    </div>
    <div class="hand" style="margin-bottom:0;border-left-color:var(--red);background:#fff9f9">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--red);font-weight:700">[6] KOTAK 3 KESALAHAN UMUM (BAWAH KOLOM TENGAH)</div>
      <div><b class="red"><u>3 KESALAHAN UMUM (WAJIB HINDARI!):</u></b></div>
      <div><b class="blue">1. Membalik &ldquo;Semua&rdquo;:</b> Semua A adalah B <b class="red">\u2260</b> Semua B adalah A</div>
      <div><b class="blue">2. Berbagi kategori:</b> A \u2282 C dan B \u2282 C <b class="red">\u2260</b> A adalah B</div>
      <div><b class="blue">3. Asumsi luar:</b> Fakta nyata tapi tak ada di premis = <b class="red">INVALID \u2717</b></div>
    </div>
  </div>

  <div class="panel red">
    <div class="ptitle"><span>Script Verbal Guru (Kata demi Kata) &amp; Interaksi</span><span class="chip red">Menit 08:00\u201312:00 (\u2605 Inti Sesi)</span></div>
    <div class="script-box">
      <div class="st"><span>Menulis Konklusi Contoh 1 (Valid \u2713)</span><span>08:00 \u2013 09:00</span></div>
      <q>&ldquo;Karena lingkaran Kucing terkunci di dalam Mamalia, dan Mamalia terkunci di dalam Hewan, maka konklusi <b>&lsquo;\u2234 Semua kucing adalah hewan&rsquo;</b> tidak mungkin salah. Kita beri tanda centang merah: <b>Konklusi VALID (\u2713)</b>!&rdquo;</q>
    </div>
    <div class="script-box red-b">
      <div class="st"><span>Membandingkan dengan Contoh 2 (Invalid \u2717)</span><span>09:00 \u2013 10:45</span></div>
      <q>&ldquo;Sekarang perhatikan <b>Contoh 2</b>! <i>Premis 1: Semua kucing adalah mamalia. Premis 2: Semua anjing adalah mamalia.</i> Kalau ada yang menarik kesimpulan: <i>&lsquo;\u2234 Semua kucing adalah anjing&rsquo;</i>, apakah valid?<br>
      <b>TIDAK VALID!</b> <i>(Coret kalimat konklusi dengan spidol merah dan beri tanda \u2717!)</i><br>
      Kenapa tidak valid? Bukan sekadar karena di dunia nyata kucing bukan anjing, tetapi lihat posisi term tengah <b class="blue"><u>mamalia</u></b>: dia berada di ujung belakang (predikat) pada kedua premis! Kalau kita gambar lingkarannya, Kucing dan Anjing memang sama-sama masuk di dalam lingkaran besar Mamalia, tetapi posisi Kucing terhadap Anjing <b>tidak ditentukan premis (tanda tanya ?)</b>&mdash;mereka bisa berupa dua lingkaran yang terpisah!&rdquo;</q>
    </div>
    <div class="script-box gold-b" style="margin-bottom:0">
      <div class="st"><span>Merangkum 3 Kesalahan Umum</span><span>10:45 \u2013 12:00</span></div>
      <q>&ldquo;Jadi ada <b>3 Kesalahan Umum</b> yang wajib kalian hindari di UTBK:<br>
      <b>(1) Membalik kata Semua</b> (Semua A adalah B tidak berarti Semua B adalah A);<br>
      <b>(2) Menyamakan dua kelompok yang hanya berbagi kategori</b> (seperti kucing dan anjing tadi);<br>
      <b>(3) Menambahkan asumsi atau pengetahuan luar</b> yang tidak tertulis di premis!&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((5, "Script Papan 1/3 (B)", "Tulisan Papan & Script: Valid vs. Invalid & 3 Kesalahan Umum", "Menit 08:00 \u2013 12:00", s5_body))

    # ----------------------------------------------------------------- SLIDE 6: VISUAL PAPAN 2/3
    s6_body = f'''<div class="cols-board">
  <div>{b_fit(b2_svg, "135mm")}</div>
  <div class="panel blue" style="height:100%">
    <div class="ptitle"><span>Blueprint Visual: PAPAN 2 / 3</span><span class="chip blue">12:00 \u2013 16:30</span></div>
    <p class="small" style="margin:0 0 2mm">Kondisi papan tulis setelah transisi penghapusan pertama pada menit 12:00:</p>
    <ol class="small" style="padding-left:4.5mm">
      <li><b>Aksi Penghapusan (15 detik):</b> Guru menghapus <u>hanya</u> isi Kolom Tengah di bawah garis header. Kolom Kiri, Kolom Kanan, dan judul <b class="blue">SILOGISME</b> sama sekali tidak dihapus.</li>
      <li><b>Header Strategi (Atas Kolom Tengah):</b> Guru menggambar 3 kotak <b>1. IDENTIFY \u2192 2. CONNECT \u2192 3. VERIFY</b>. Tiga kotak ini menjadi panduan visual tetap saat membahas ketiga contoh soal.</li>
      <li><b>Kotak Atas (Contoh Soal 1 \u2013 Level Basic/Intermediate):</b> Menghubungkan pernyataan Universal Afirmatif (<b>Semua</b>) dan Partikular Afirmatif (<b>Sebagian</b>) beserta diagram lingkaran dan coretan 2 jebakan.</li>
      <li><b>Kotak Bawah (Contoh Soal 2 \u2013 Level Intermediate):</b> Menghubungkan pernyataan Universal Negatif (<b>Tidak ada</b>) dan Partikular Afirmatif (<b>Sebagian</b>) beserta diagram terpisah.</li>
    </ol>
    <div class="script-box" style="margin-top:auto;margin-bottom:0">
      <div class="st"><span>Kalimat Transisi Saat Menghapus Papan (12:00)</span><span>Sambil Menghapus</span></div>
      <q class="small">&ldquo;Kakak hapus bagian tengah sebentar ya, sementara Kolom Kiri dan Kosakata tetap kita pakai. Sekarang kita pasang jurus 3 langkah kita di bagian paling atas: <b>IDENTIFY \u2013 CONNECT \u2013 VERIFY</b>!&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((6, "Papan 2/3 (Visual)", "Layout Papan 2/3: Strategi 3 Langkah + Contoh Soal 1 & 2", "Menit 12:00 \u2013 16:30", s6_body))

    # ----------------------------------------------------------------- SLIDE 7: CONTOH SOAL 1 DI PAPAN 2/3
    s7_body = '''<div class="cols-q">
  <div class="panel board-bg">
    <div class="ptitle"><span>Tulisan Papan: Strategi &amp; CONTOH SOAL 1</span><span class="chip blue">Papan 2/3 &middot; Atas (12:00\u201315:00)</span></div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[1] BAGAN STRATEGI 3 LANGKAH (ATAS KOLOM TENGAH)</div>
      <div style="text-align:center">
        <b class="blue">[1. IDENTIFY: subjek &amp; kata kunci]</b> <b class="red">\u2192</b>
        <b class="blue">[2. CONNECT: cari term tengah]</b> <b class="red">\u2192</b>
        <b class="blue">[3. VERIFY: uji kesimpulan]</b>
      </div>
    </div>
    <div class="hand" style="margin-bottom:0">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[2] CONTOH SOAL 1 (UNIVERSAL + PARTIKULAR)</div>
      <div><b class="blue"><u>CONTOH SOAL 1</u></b> <b class="red">(Universal + Partikular)</b></div>
      <div><b class="blue">P1:</b> <u style="text-decoration-color:#d71920">Semua</u> <u style="text-decoration-color:#1c5fd0">siswa olimpiade (O)</u> ikut latihan pekanan (T).</div>
      <div><b class="blue">P2:</b> <u style="text-decoration-color:#d71920">Sebagian</u> anggota robotika (R) adalah <u style="text-decoration-color:#1c5fd0">siswa olimpiade (O)</u>.</div>
      <hr style="border:none;border-top:1px dashed #b8c2cc;margin:1.5mm 0">
      <div><b class="blue">1. IDENTIFY:</b> Kata kunci <b class="red">Semua + Sebagian</b> | Kategori: O, T, R</div>
      <div><b class="blue">2. CONNECT :</b> Term tengah = <b class="blue">siswa olimpiade (O)</b></div>
      <div class="small" style="font-family:'Segoe UI',Arial;color:var(--navy);margin:.5mm 0 1mm">
        <i>[Gambar di kanan kotak: Lingkaran besar <b>Latihan (T)</b> memuat lingkaran <b class="blue">O</b>; lingkaran <b class="red">R</b> memotong <b class="blue">O</b> dengan tanda silang merah <b class="red">\u00d7</b> di irisannya]</i>
      </div>
      <div><b class="red">3. VERIFY  :</b> Tanda <b class="red">\u00d7</b> otomatis di dalam T, tapi hanya <b class="red">sebagian R</b> yang masuk T!</div>
      <div style="margin-top:1mm"><b>\u2234 Sebagian anggota robotika (R) ikut latihan pekanan (T).</b> <b class="red">\u2713 VALID</b></div>
      <div><b class="red">Jebakan a:</b> <s style="text-decoration-color:#d71920">Semua anggota R ikut latihan.</s> <span class="red">(Sebagian \u2260 Semua \u2717)</span></div>
      <div><b class="red">Jebakan b:</b> <s style="text-decoration-color:#d71920">Semua peserta latihan adalah R.</s> <span class="red">(Membalik P1 \u2717)</span></div>
    </div>
  </div>

  <div class="panel blue">
    <div class="ptitle"><span>Script Verbal Guru: Strategi &amp; Contoh Soal 1</span><span class="chip blue">Menit 12:00\u201315:00</span></div>
    <div class="script-box">
      <div class="st"><span>Memperkenalkan 3 Kotak Strategi</span><span>12:00 \u2013 13:15</span></div>
      <q>&ldquo;Supaya kita tidak pernah menebak-nebak, setiap ketemu soal silogisme kita jalankan 3 kotak di atas ini:<br>
      <b>1. IDENTIFY</b>: kenali kategorinya dan garis bawahi kata kunci kuantitasnya.<br>
      <b>2. CONNECT</b>: cari term tengah yang muncul di kedua premis, lalu gambar lingkarannya.<br>
      <b>3. VERIFY</b>: uji apakah kesimpulan terkunci oleh premis, dan coret jebakannya!&rdquo;</q>
    </div>
    <div class="script-box" style="margin-bottom:0">
      <div class="st"><span>Membahas Contoh Soal 1 di Papan Tulis</span><span>13:15 \u2013 15:00</span></div>
      <q>&ldquo;Mari kita terapkan pada <b>Contoh Soal 1</b>!<br>
      <i>P1: Semua siswa olimpiade (O) ikut latihan pekanan (T).</i><br>
      <i>P2: Sebagian anggota robotika (R) adalah siswa olimpiade (O).</i><br><br>
      Ayo langkah pertama, <b>IDENTIFY</b>: apa kata kuncinya? Di P1 ada <b class="red"><u>Semua</u></b>, di P2 ada <b class="red"><u>Sebagian</u></b>!<br>
      Langkah kedua, <b>CONNECT</b>: mana term tengah yang muncul dua kali? <b class="blue"><u>Siswa olimpiade (O)</u></b>! Kita gambar lingkaran kecil <b>O</b> di dalam lingkaran besar <b>Latihan (T)</b>. Lalu P2 bilang sebagian anggota Robotika (R) adalah O, berarti lingkaran <b>R</b> memotong lingkaran <b>O</b>&mdash;kita beri tanda silang merah (<b class="red">\u00d7</b>) di irisannya.<br>
      Langkah ketiga, <b>VERIFY</b>: lihat tanda <b class="red">\u00d7</b> itu! Karena berada di dalam O, otomatis dia berada di dalam T! Tapi apakah seluruh lingkaran R masuk ke T? Tidak, hanya sebagian! Maka kesimpulan yang valid adalah: <b>\u2234 Sebagian anggota robotika ikut latihan pekanan (\u2713 VALID)</b>.<br>
      Kalau ada opsi <i>&lsquo;Semua anggota robotika ikut latihan&rsquo;</i>, kita coret merah karena mengubah Sebagian menjadi Semua!&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((7, "Contoh Soal 1 (Papan 2/3)", "Pembahasan Papan & Script: Contoh Soal 1 (Universal + Partikular)", "Menit 12:00 \u2013 15:00", s7_body))

    # ----------------------------------------------------------------- SLIDE 8: CONTOH SOAL 2 DI PAPAN 2/3
    s8_body = '''<div class="cols-q">
  <div class="panel board-bg">
    <div class="ptitle"><span>Tulisan Papan: CONTOH SOAL 2</span><span class="chip blue">Papan 2/3 &middot; Bawah (15:00\u201316:30)</span></div>
    <div class="hand" style="margin-bottom:2mm">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[3] CONTOH SOAL 2 (NEGATIF UNIVERSAL + PARTIKULAR)</div>
      <div><b class="blue"><u>CONTOH SOAL 2</u></b> <b class="red">(Negatif Universal + Partikular)</b></div>
      <div><b class="blue">P1:</b> <u style="text-decoration-color:#d71920">Tidak ada</u> <u style="text-decoration-color:#1c5fd0">peserta ujian daring (P)</u> yg boleh buka buku (B).</div>
      <div><b class="blue">P2:</b> <u style="text-decoration-color:#d71920">Sebagian</u> pelajar kelas XII (X) adalah <u style="text-decoration-color:#1c5fd0">peserta ujian daring (P)</u>.</div>
      <hr style="border:none;border-top:1px dashed #b8c2cc;margin:1.5mm 0">
      <div><b class="blue">1. IDENTIFY:</b> Kata kunci <b class="red">Tidak ada (E) + Sebagian (I)</b></div>
      <div><b class="blue">2. CONNECT :</b> Term tengah = <b class="blue">peserta ujian daring (P)</b></div>
      <div class="small" style="font-family:'Segoe UI',Arial;color:var(--navy);margin:.5mm 0 1mm">
        <i>[Gambar di kanan kotak: Lingkaran <b class="blue">P</b> dan lingkaran <b>B</b> terpisah total; lingkaran <b class="red">X</b> memotong <b class="blue">P</b> dengan tanda silang merah <b class="red">\u00d7</b> di irisan X dan P]</i>
      </div>
      <div><b class="red">3. VERIFY  :</b> Anggota X pada tanda <b class="red">\u00d7</b> berada di dalam P \u2192 pasti di luar B!</div>
      <div style="margin-top:1mm"><b>\u2234 Sebagian pelajar kelas XII tidak boleh buka buku.</b> <b class="red">\u2713 VALID</b></div>
      <div><b class="red">Jebakan a:</b> <s style="text-decoration-color:#d71920">Semua pelajar XII tak boleh buka buku.</s> <span class="red">(Sebagian \u2260 Semua \u2717)</span></div>
      <div><b class="red">Jebakan b:</b> <s style="text-decoration-color:#d71920">Sebagian pelajar XII boleh buka buku.</s> <span class="red">(Asumsi luar \u2717)</span></div>
    </div>
    <div class="script-box gold-b" style="margin-bottom:0">
      <div class="st"><span>Poin Penting yang Ditekankan di Papan</span><span>Aturan Negatif + Partikular</span></div>
      <div class="small">Jika satu premis negatif (<b>Tidak ada</b>) dan satu premis partikular (<b>Sebagian</b>), maka kesimpulan yang sahih pasti berbentuk <b>Partikular Negatif (O): &ldquo;Sebagian ... tidak/bukan ...&rdquo;</b>.</div>
    </div>
  </div>

  <div class="panel blue">
    <div class="ptitle"><span>Script Verbal Guru: Contoh Soal 2</span><span class="chip blue">Menit 15:00\u201316:30</span></div>
    <div class="script-box">
      <div class="st"><span>Langkah 1 &amp; 2: IDENTIFY &amp; CONNECT</span><span>15:00 \u2013 15:45</span></div>
      <q>&ldquo;Sekarang kita lanjut ke <b>Contoh Soal 2</b> di kotak bawah: bagaimana kalau salah satu premisnya <b>negatif</b>?<br>
      <i>P1: Tidak ada peserta ujian daring (P) yang boleh buka buku (B).</i><br>
      <i>P2: Sebagian pelajar kelas XII (X) adalah peserta ujian daring (P).</i><br><br>
      Siapa yang mau bantu Kakak langkah pertama, <b>IDENTIFY</b>&mdash;apa kata kuncinya?&rdquo;</q><br>
      <span class="small mut">[Respons Siswa: &ldquo;Tidak ada dan Sebagian, Kak!&rdquo;]</span><br>
      <q>&ldquo;Tepat! <i>(Kakak tulis nama kamu di kolom Siswa 2 \u2605 ya!)</i> Kata kuncinya <b class="red"><u>Tidak ada</u></b> (artinya terpisah total) dan <b class="red"><u>Sebagian</u></b>.<br>
      Langkah kedua, <b>CONNECT</b>: apa term tengahnya? <b class="blue"><u>Peserta ujian daring (P)</u></b>! Kita gambar lingkaran <b>P</b> terpisah jauh dari lingkaran <b>Buka Buku (B)</b>. Lalu lingkaran <b>Pelajar XII (X)</b> memotong lingkaran <b>P</b>, dan kita beri tanda silang merah (<b class="red">\u00d7</b>) di irisannya.&rdquo;</q>
    </div>
    <div class="script-box red-b" style="margin-bottom:0">
      <div class="st"><span>Langkah 3: VERIFY &amp; Membongkar Jebakan Asumsi</span><span>15:45 \u2013 16:30</span></div>
      <q>&ldquo;Langkah ketiga, <b>VERIFY</b>: lihat tanda <b class="red">\u00d7</b>! Pelajar kelas XII di tanda <b class="red">\u00d7</b> itu berada di dalam lingkaran P. Padahal seluruh P terpisah dari B (tidak boleh buka buku). Maka kesimpulan yang 100% sahih adalah:<br>
      <b>&lsquo;\u2234 Sebagian pelajar kelas XII tidak boleh buka buku (\u2713 VALID)&rsquo;</b>!<br>
      Hati-hati dengan <b>Jebakan b</b>: bolehkah kita menyimpulkan <i>&lsquo;Sebagian pelajar kelas XII boleh buka buku&rsquo;</i>? <b>TIDAK BOLEH!</b> <i>(Coret merah!)</i> Premis hanya memberi tahu pelajar XII yang ikut ujian daring; pelajar XII lainnya sama sekali tidak dibahas di premis!&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((8, "Contoh Soal 2 (Papan 2/3)", "Pembahasan Papan & Script: Contoh Soal 2 (Negatif + Partikular)", "Menit 15:00 \u2013 16:30", s8_body))

    # ----------------------------------------------------------------- SLIDE 9: VISUAL PAPAN 3/3
    s9_body = f'''<div class="cols-board">
  <div>{b_fit(b3_svg, "135mm")}</div>
  <div class="panel red" style="height:100%">
    <div class="ptitle"><span>Blueprint Visual: PAPAN 3 / 3</span><span class="chip red">16:30 \u2013 20:00</span></div>
    <p class="small" style="margin:0 0 2mm">Kondisi akhir papan tulis pada menit ke-20 (saat sesi microteaching selesai):</p>
    <ol class="small" style="padding-left:4.5mm">
      <li><b>Aksi Penghapusan Kedua (16:30):</b> Guru <u>mempertahankan</u> 3 kotak <b>1. IDENTIFY \u2192 2. CONNECT \u2192 3. VERIFY</b> di atas Kolom Tengah, dan hanya menghapus kotak Contoh Soal 1 &amp; 2.</li>
      <li><b>Kotak Utama (Contoh Soal 3 \u2013 Level Challenge UTBK):</b> Soal rantai <b>3 premis</b> (L, D, J, K) lengkap dengan diagram 3 lingkaran bersarang yang dipotong lingkaran K, serta coretan merah pada opsi pengecoh a, b, d dan centang valid pada opsi c.</li>
      <li><b>Kotak Bawah (Jawaban Pertanyaan Pembuka \u2013 Kasus Rani):</b> Pembuktian visual mengapa Rani <b>belum tentu dokter (\u2717)</b>.</li>
      <li><b>Kolom Kanan Bawah &amp; Kolom Kiri:</b> Kotak merah <b class="red">INTI MATERI</b> tertulis rapi di kanan bawah; seluruh 3 Agenda Belajar tercentang (<b class="red">\u2713</b>); 3 kolom Nama Siswa terisi bintang (<b class="red">\u2605</b>).</li>
    </ol>
    <div class="script-box gold-b" style="margin-top:auto;margin-bottom:0">
      <div class="st"><span>Kondisi Akhir Papan (After Class)</span><span>Jangan Dihapus!</span></div>
      <div class="small">Biarkan Papan 3/3 tetap utuh di akhir sesi agar siswa atau penguji microteaching dapat melihat rangkuman visual yang bersih dan terstruktur.</div>
    </div>
  </div>
</div>'''
    slides_raw.append((9, "Papan 3/3 (Visual)", "Layout Papan 3/3: Contoh Soal 3 (3 Premis), Kasus Rani & Penutup", "Menit 16:30 \u2013 20:00", s9_body))

    # ----------------------------------------------------------------- SLIDE 10: CONTOH SOAL 3 DI PAPAN 3/3
    s10_body = '''<div class="cols-q">
  <div class="panel board-bg">
    <div class="ptitle"><span>Tulisan Papan: CONTOH SOAL 3 (3 Premis)</span><span class="chip red">Papan 3/3 &middot; Atas (16:30\u201318:30)</span></div>
    <div class="hand" style="margin-bottom:0">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--red);font-weight:700">[1] CONTOH SOAL 3 \u2014 CHALLENGE (RANTAI 3 PREMIS GAYA UTBK)</div>
      <div><b class="red"><u>CONTOH SOAL 3 \u2014 CHALLENGE</u></b> <b class="blue">(Rantai 3 Premis)</b></div>
      <div><b class="blue">P1:</b> <u style="text-decoration-color:#d71920">Semua</u> <u style="text-decoration-color:#1c5fd0">lulusan try out (L)</u> adalah siswa <u style="text-decoration-color:#1c5fd0">disiplin belajar (D)</u>.</div>
      <div><b class="blue">P2:</b> <u style="text-decoration-color:#d71920">Semua</u> siswa <u style="text-decoration-color:#1c5fd0">disiplin belajar (D)</u> mengatur jadwal harian (J).</div>
      <div><b class="blue">P3:</b> <u style="text-decoration-color:#d71920">Sebagian</u> anggota klp. belajar (K) adalah <u style="text-decoration-color:#1c5fd0">lulusan try out (L)</u>.</div>
      <hr style="border:none;border-top:1px dashed #b8c2cc;margin:1.3mm 0">
      <div><b class="blue">1. IDENTIFY:</b> L, D, J, K | Kata kunci: <b class="red">Semua (2x) + Sebagian</b></div>
      <div><b class="blue">2. CONNECT :</b> P1+P2 (lewat term tengah <b class="blue">D</b>): <b class="red">L \u2282 D \u2282 J \u2192 L \u2282 J</b></div>
      <div>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;+ P3 (lewat term tengah <b class="blue">L</b>): <b>Sebagian K masuk L &amp; J!</b></div>
      <div class="small" style="font-family:'Segoe UI',Arial;color:var(--navy);margin:.4mm 0 .8mm">
        <i>[Gambar 3 lingkaran bersarang <b>J \u2283 D \u2283 L</b>, lalu lingkaran <b class="red">K</b> memotong lingkaran terdalam <b class="blue">L</b> di tanda <b class="red">\u00d7</b>]</i>
      </div>
      <div><b class="red">3. VERIFY  :</b> Uji 4 opsi terhadap rantai L \u2282 D \u2282 J:</div>
      <div>&nbsp;&nbsp;<s style="text-decoration-color:#d71920">a) Semua anggota K disiplin belajar.</s> <b class="red">\u2717 (Sebagian \u2260 Semua)</b></div>
      <div>&nbsp;&nbsp;<s style="text-decoration-color:#d71920">b) Semua pengatur jadwal lulus try out.</s> <b class="red">\u2717 (Membalik J \u2282 L)</b></div>
      <div>&nbsp;&nbsp;<b class="blue">c) Sebagian anggota K mengatur jadwal harian.</b> <b class="red">\u2713 VALID!</b></div>
      <div>&nbsp;&nbsp;<s style="text-decoration-color:#d71920">d) Sebagian anggota K TIDAK mengatur jadwal.</s> <b class="red">\u2717 (Asumsi luar!)</b></div>
      <div style="margin-top:.8mm"><b>\u2234 Jawaban C: Sebagian anggota K mengatur jadwal harian.</b></div>
    </div>
  </div>

  <div class="panel red">
    <div class="ptitle"><span>Script Verbal Guru: Contoh Soal 3 (Challenge)</span><span class="chip red">Menit 16:30\u201318:30</span></div>
    <div class="script-box">
      <div class="st"><span>Langkah 1 &amp; 2: Menyambung 3 Premis Secara Bertahap</span><span>16:30 \u2013 17:30</span></div>
      <q>&ldquo;Sekarang tantangan puncak kita di <b>Papan 3</b>: bagaimana kalau di UTBK muncul <b>3 premis sekaligus</b>? Jangan panik! Tiga kotak strategi di atas tetap kunci utamanya.<br>
      <b>1. IDENTIFY</b>: ada 4 kategori (<b>L, D, J, K</b>) dengan kata kunci <b class="red"><u>Semua</u></b>, <b class="red"><u>Semua</u></b>, dan <b class="red"><u>Sebagian</u></b>.<br>
      <b>2. CONNECT</b>: kalau ada 3 premis, sambungkan dua premis pertama lebih dulu! Antara P1 dan P2, apa term tengahnya? <b class="blue"><u>Disiplin belajar (D)</u></b>! Karena semua L adalah D dan semua D mengatur jadwal (J), terbentuk rantai bersarang: <b>L \u2282 D \u2282 J</b>. Artinya seluruh L berada di dalam J!<br>
      Sekarang sambungkan dengan P3 lewat term tengah kedua yaitu <b class="blue"><u>lulusan try out (L)</u></b>: sebagian kelompok belajar (K) masuk ke lingkaran terdalam L (tanda <b class="red">\u00d7</b>). Karena L ada di dalam J, otomatis tanda <b class="red">\u00d7</b> itu juga berada di dalam J!&rdquo;</q>
    </div>
    <div class="script-box red-b" style="margin-bottom:0">
      <div class="st"><span>Langkah 3: Mengeliminasi Opsi Pengecoh Bersama Siswa</span><span>17:30 \u2013 18:30</span></div>
      <q>&ldquo;<b>3. VERIFY</b>: ayo kita uji opsi a sampai d di papan! Siapa yang tahu mana yang harus kita coret?&rdquo;</q><br>
      <span class="small mut">[Respons Siswa: &ldquo;Coret a, b, d Kak! Jawabannya c!&rdquo;]</span><br>
      <q>&ldquo;Tajam sekali! <i>(Tulis Siswa 3 \u2605 di Kolom Kiri!)</i><br>
      &bull; Opsi (a) kita coret merah karena mengubah <i>Sebagian</i> menjadi <i>Semua</i>.<br>
      &bull; Opsi (b) kita coret merah karena membalik arah rantai dari J ke L.<br>
      &bull; Opsi (d) kita coret merah karena menebak anggota K di luar L.<br>
      Maka satu-satunya yang 100% terkunci oleh ketiga premis adalah <b>(c) Sebagian anggota kelompok belajar mengatur jadwal harian (\u2713 VALID)</b>!&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((10, "Contoh Soal 3 (Papan 3/3)", "Pembahasan Papan & Script: Contoh Soal 3 (Rantai 3 Premis UTBK)", "Menit 16:30 \u2013 18:30", s10_body))

    # ----------------------------------------------------------------- SLIDE 11: JAWABAN KASUS RANI & PENUTUP
    s11_body = '''<div class="cols-q">
  <div class="panel board-bg">
    <div class="ptitle"><span>Tulisan Papan: Jawaban Kasus Rani &amp; Inti Materi</span><span class="chip">Papan 3/3 &middot; Penutup (18:30\u201320:00)</span></div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[2] KOTAK BAWAH KOLOM TENGAH: JAWABAN KASUS RANI</div>
      <div><b class="blue"><u>JAWABAN PERTANYAAN PEMBUKA (KASUS RANI):</u></b></div>
      <div>P1: Semua dokter (D) lulusan kedokteran (L) \u2192 <b class="blue">D \u2282 L</b></div>
      <div>P2: Rani lulusan kedokteran (L) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\u2192 <b class="blue">Rani \u2208 L</b></div>
      <div><b class="red">CONNECT:</b> L di predikat 2x \u2192 Rani bisa di luar lingkaran D!</div>
      <div><b>\u2234 &ldquo;Rani pasti dokter&rdquo; = <span class="red">INVALID \u2717 (Belum tentu!)</span></b></div>
      <div class="small" style="font-family:'Segoe UI',Arial;color:var(--navy)">
        <i>[Gambar lingkaran besar <b>Lulusan (L)</b> memuat lingkaran kecil <b class="blue">Dokter (D)</b> dan titik <b class="red">Rani?</b> di luar D]</i>
      </div>
    </div>
    <div class="hand">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--mut);font-weight:700">[3] TAMBAHAN DI KOLOM KIRI (PERTANYAAN PEMBUKA &amp; AGENDA)</div>
      <div>Di bawah Pertanyaan Pembuka ditulis: <b class="red">\u2717 Belum tentu! (D \u2282 L)</b></div>
      <div>Centang agenda terakhir: <b class="blue">3.</b> Menentukan kesimpulan yang valid <b class="red">\u2713</b></div>
    </div>
    <div class="hand" style="margin-bottom:0;border:2px solid var(--red);background:#fbf4e4">
      <div style="font-size:8.2pt;font-family:'Segoe UI',Arial;color:var(--red);font-weight:700">[4] KOTAK KANAN BAWAH: INTI MATERI (KEY TAKEAWAY)</div>
      <div><b class="red">INTI MATERI</b></div>
      <div><b class="blue">Kesimpulan logis HARUS mengikuti <u style="text-decoration-color:#d71920">PREMIS</u>, bukan asumsi atau pengetahuan pribadi.</b></div>
    </div>
  </div>

  <div class="panel navy">
    <div class="ptitle"><span>Script Verbal Guru: Review &amp; Closing</span><span class="chip">Menit 18:30\u201320:00</span></div>
    <div class="script-box">
      <div class="st"><span>Menuntaskan Pertanyaan Pembuka (Kasus Rani)</span><span>18:30 \u2013 19:15</span></div>
      <q>&ldquo;Sebelum kita tutup sesi 20 menit ini, saatnya kita lunasi teka-teki <b>Rani</b> di Kolom Kiri tadi!<br>
      Lihat kotak biru di bawah Kolom Tengah: <i>Semua dokter adalah lulusan kedokteran</i> artinya lingkaran kecil <b>Dokter (D)</b> berada di dalam lingkaran besar <b>Lulusan Kedokteran (L)</b>. Lalu <i>Rani adalah lulusan kedokteran</i> artinya titik Rani berada di dalam lingkaran besar <b>L</b>.<br>
      Perhatikan: kata <i>lulusan kedokteran (L)</i> berada di posisi predikat dua kali! Apakah titik Rani wajib masuk ke lingkaran kecil Dokter? <b>TIDAK!</b> Rani bisa saja lulusan kedokteran yang menjadi peneliti atau dosen. Jadi menyimpulkan <i>&lsquo;Rani pasti dokter&rsquo;</i> adalah <b>INVALID (\u2717) &mdash; Belum tentu dokter!</b>&rdquo;</q>
    </div>
    <div class="script-box gold-b" style="margin-bottom:0">
      <div class="st"><span>Menulis Kotak INTI MATERI &amp; Penutupan Kelas</span><span>19:15 \u2013 20:00</span></div>
      <q>&ldquo;Sebagai penutup, Kakak tulis kotak <b>INTI MATERI</b> di pojok kanan bawah papan:<br>
      <b>&lsquo;Kesimpulan yang logis HARUS mengikuti informasi dalam PREMIS, bukan sekadar berdasarkan asumsi atau pengetahuan pribadi.&rsquo;</b><br>
      Lihat ke Kolom Kiri: Agenda 1 memahami silogisme (<b class="red">\u2713</b>), Agenda 2 mengenali pola logis (<b class="red">\u2713</b>), dan Agenda 3 menentukan kesimpulan yang valid (<b class="red">\u2713</b>) sudah kita tuntaskan semuanya!<br>
      Terima kasih atas semangat dan partisipasi luar biasa kalian hari ini. Tetap percaya diri menaklukkan Penalaran Umum UTBK-SNBT, dan sampai jumpa di sesi Brain Academy berikutnya!&rdquo;</q>
    </div>
  </div>
</div>'''
    slides_raw.append((11, "Penutup & Kasus Rani", "Pembahasan Papan & Script: Jawaban Kasus Rani & Penutup", "Menit 18:30 \u2013 20:00", s11_body))

    # ----------------------------------------------------------------- SLIDE 12: CHEAT SHEET PODIUM GURU
    s12_body = '''<div class="panel navy" style="height:100%">
  <div class="ptitle"><span>Cheat Sheet Meja/Podium Guru: Ringkasan 20 Menit, 3 Papan &amp; 3 Contoh Soal</span><span class="chip gold">1-Slide Quick Guide</span></div>
  <table class="stbl" style="margin-bottom:2.5mm;font-size:8.4pt">
    <tr>
      <th style="width:22mm">Waktu</th>
      <th style="width:22mm">Siklus Papan</th>
      <th style="width:45mm">Aksi Utama di Papan Tulis</th>
      <th style="width:68mm">Teks Kunci / Soal yang Ditulis</th>
      <th>Pertanyaan Interaktif ke Siswa</th>
    </tr>
    <tr>
      <td><b>Sebelum Kelas</b></td>
      <td><span class="chip">Persiapan</span></td>
      <td>Garis 3 kolom &amp; header, Kolom Kiri, Kosakata Kanan</td>
      <td>Tanggal, Identitas, Agenda 1\u20133, \u2605 Nama Siswa, 7 Kosakata (Hitam : <span class="red">Merah</span>)</td>
      <td><i>(Pastikan spidol Hitam, Biru, Merah siap)</i></td>
    </tr>
    <tr>
      <td><b>00:00\u201302:00</b></td>
      <td><span class="chip">PAPAN 1/3</span></td>
      <td>Tulis judul <b class="blue">SILOGISME</b> &amp; Pertanyaan Pembuka (Kiri)</td>
      <td>Semua dokter lulusan kedokteran. Rani lulusan kedokteran. Pasti dokter?</td>
      <td>&ldquo;Angkat tangan kiri = pasti dokter, tangan kanan = belum tentu!&rdquo;</td>
    </tr>
    <tr>
      <td><b>02:00\u201308:00</b></td>
      <td><span class="chip">PAPAN 1/3</span></td>
      <td>Tulis 4 Konsep, Rumus, Pola A\u2013E\u2013I\u2013O, Premis Contoh 1</td>
      <td><b>P1 + P2 \u2192 Konklusi</b> | A, E, I, O (<span class="red">Sebagian = min. 1</span>) | Kucing \u2282 Mamalia \u2282 Hewan</td>
      <td>&ldquo;Kalau 1 dari 40 siswa adalah atlet, apakah &lsquo;Sebagian siswa atlet&rsquo; benar?&rdquo;</td>
    </tr>
    <tr>
      <td><b>08:00\u201312:00</b></td>
      <td><span class="chip">PAPAN 1/3</span></td>
      <td>Tulis Konklusi Contoh 1 (\u2713), Contoh 2 (\u2717) &amp; 3 Jebakan</td>
      <td>Contoh 1: <b>\u2234 Semua kucing hewan (\u2713)</b> | Contoh 2: <s>Semua kucing anjing</s> (<span class="red">\u2717</span>)</td>
      <td>&ldquo;Kenapa Contoh 2 tidak valid padahal sama-sama mamalia?&rdquo;</td>
    </tr>
    <tr>
      <td><b>12:00\u201315:00</b></td>
      <td><span class="chip blue">PAPAN 2/3</span></td>
      <td><i>[Hapus Tengah]</i> Tulis 3 Kotak Strategi + <b>Contoh Soal 1</b></td>
      <td><b>IDENTIFY \u2192 CONNECT \u2192 VERIFY</b><br><b>Soal 1:</b> Semua O ikut T + Sebagian R adalah O \u2192 <b>\u2234 Sebagian R ikut T (\u2713)</b></td>
      <td>&ldquo;Apa term tengahnya? Boleh tidak kita simpulkan SEMUA anggota robotika?&rdquo;</td>
    </tr>
    <tr>
      <td><b>15:00\u201316:30</b></td>
      <td><span class="chip blue">PAPAN 2/3</span></td>
      <td>Tulis &amp; bahas <b>Contoh Soal 2</b> di bawah Soal 1</td>
      <td><b>Soal 2:</b> Tidak ada P boleh B + Sebagian X adalah P \u2192 <b>\u2234 Sebagian X tak boleh B (\u2713)</b></td>
      <td>&ldquo;Bolehkah menyimpulkan &lsquo;Sebagian pelajar XII boleh buka buku&rsquo;?&rdquo;</td>
    </tr>
    <tr>
      <td><b>16:30\u201318:30</b></td>
      <td><span class="chip red">PAPAN 3/3</span></td>
      <td><i>[Hapus Soal 1&amp;2]</i> Tulis &amp; bahas <b>Contoh Soal 3 (3 Premis)</b></td>
      <td><b>Soal 3:</b> L \u2282 D + D \u2282 J + Sebagian K adalah L \u2192 <b>\u2234 Sebagian K mengatur jadwal (\u2713)</b></td>
      <td>&ldquo;Dari opsi a, b, c, d di papan, mana tiga opsi yang harus kita coret merah?&rdquo;</td>
    </tr>
    <tr>
      <td><b>18:30\u201320:00</b></td>
      <td><span class="chip red">PAPAN 3/3</span></td>
      <td>Tulis <b>Jawaban Rani</b> + Kotak <b class="red">INTI MATERI</b> (Kanan)</td>
      <td><b>Kasus Rani:</b> D \u2282 L, Rani \u2208 L \u2192 <b class="red">Belum tentu dokter (\u2717)</b> | Centang Agenda 3 (\u2713)</td>
      <td>&ldquo;Jadi apa syarat nomor satu agar kesimpulan disebut logis?&rdquo;</td>
    </tr>
  </table>
  <div class="cols3" style="margin-top:auto">
    <div class="script-box" style="margin:0;padding:1.8mm 2.5mm"><b class="navy">Checkpoint 1 (Menit 08:00):</b><br><span class="small">Contoh 1 sudah tertulis di Papan 1/3.</span></div>
    <div class="script-box" style="margin:0;padding:1.8mm 2.5mm"><b class="blue">Checkpoint 2 (Menit 12:00):</b><br><span class="small">Hapus Kolom Tengah \u2192 masuk Papan 2/3.</span></div>
    <div class="script-box red-b" style="margin:0;padding:1.8mm 2.5mm"><b class="red">Checkpoint 3 (Menit 16:30):</b><br><span class="small">Hapus Soal 1 &amp; 2 \u2192 masuk Papan 3/3.</span></div>
  </div>
</div>'''
    slides_raw.append((12, "Cheat Sheet Guru", "Ringkasan 1 Slide: Linimasa, 3 Siklus Papan & 3 Contoh Soal", "Pegangan Cepat di Meja Guru", s12_body))

    total = len(slides_raw)
    final_slides = [slides_raw[0]]
    for num, badge_t, title, meta, body in slides_raw[1:]:
        final_slides.append(_slide(num, total, badge_t, title, meta, body))

    html = (
        '<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">'
        '<title>Slides_Whiteboard_and_Script_PU_Silogisme_Brain_Academy</title>'
        f'<style>{SLIDE_CSS}</style></head><body>'
        + "".join(final_slides)
        + '</body></html>'
    )
    return html, total


def build_pptx_from_pdf(pdf_path, pptx_path):
    """Membuat file PowerPoint (.pptx) widescreen 16:9 dari setiap slide agar siap dipresentasikan."""
    from pptx import Presentation
    from pptx.util import Inches

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    doc = pymupdf.open(pdf_path)
    tmp_dir = ROOT / "output" / "_slide_imgs"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for i, pg in enumerate(doc, 1):
        pix = pg.get_pixmap(dpi=200)
        img_p = tmp_dir / f"slide_{i:02d}.png"
        pix.save(img_p)
        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(str(img_p), 0, 0, width=prs.slide_width, height=prs.slide_height)
    doc.close()
    prs.save(pptx_path)


def main():
    out_dir = ROOT / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    html, total = build_all_slides()
    html_path = out_dir / "_slides_deck.html"
    html_path.write_text(html, encoding="utf-8")

    pdf_name = "Slides_Whiteboard_and_Script_PU_Silogisme_Brain_Academy.pdf"
    pptx_name = "Slides_Whiteboard_and_Script_PU_Silogisme_Brain_Academy.pptx"

    pdf_out = out_dir / pdf_name
    pdf_root = ROOT / pdf_name
    pptx_out = out_dir / pptx_name
    pptx_root = ROOT / pptx_name

    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_out}",
        html_path.resolve().as_uri()
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)

    html_path.unlink(missing_ok=True)
    pdf_root.write_bytes(pdf_out.read_bytes())

    build_pptx_from_pdf(pdf_out, pptx_out)
    pptx_root.write_bytes(pptx_out.read_bytes())

    doc = pymupdf.open(pdf_out)
    print(f"Slides expected: {total} | Actual PDF slides: {len(doc)}")
    doc.close()


if __name__ == "__main__":
    main()
