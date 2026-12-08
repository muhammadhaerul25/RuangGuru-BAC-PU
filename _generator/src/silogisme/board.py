# -*- coding: utf-8 -*-
"""Generator 3 Siklus Papan Tulis Tiga Kolom Gaya Ruangguru (SVG vektor, font tulisan tangan: Kalam):
- Papan 1 (00:00-12:00): Konsep Dasar, Pola A-E-I-O, Contoh Valid vs Invalid & 3 Kesalahan Umum
- Papan 2 (12:00-16:30): Strategi IDENTIFY-CONNECT-VERIFY + Pembahasan Contoh Soal 1 & Contoh Soal 2
- Papan 3 (16:30-20:00): Pembahasan Contoh Soal 3 (3 Premis UTBK) + Jawaban Kasus Rani & Penutup
"""
import math
from html import escape as _esc

BLK, BLU, RED = "#1b1b1f", "#1c5fd0", "#d71920"
DARK = "#0d2240"
FONTSTY = "font-family:Kalam,'Segoe Print',cursive;white-space:pre;"


def _deco(d):
    if not d:
        return ""
    kind, col = d[0], d[1]
    css = {"ul": "underline", "wul": "underline", "st": "line-through"}[kind]
    th = d[2] if len(d) > 2 else ("2.4px" if kind == "st" else "1.6px")
    off = "6px" if kind == "wul" and len(d) > 2 else "4px"
    return f";text-decoration:{css};text-decoration-color:{col};text-decoration-thickness:{th};text-underline-offset:{off};text-decoration-skip-ink:none"


def TS(x, y, segs, size=16, anchor="start", extra=""):
    ts = ""
    for seg in segs:
        text, col, bold = seg[0], seg[1], seg[2]
        deco = seg[3] if len(seg) > 3 else None
        ts += f'<tspan fill="{col}" style="font-weight:{700 if bold else 400}{_deco(deco)}">{_esc(text)}</tspan>'
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{FONTSTY}font-size:{size}px" {extra}>{ts}</text>'


def T(x, y, s, size=16, col=BLK, bold=False, anchor="start", deco=None):
    return TS(x, y, [(s, col, bold, deco)], size, anchor)


def arrow(x1, y1, x2, y2, col=RED, sw=2.4, bend=0):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + bend
    a = math.atan2(y2 - my, x2 - mx)
    L = 8
    p1 = (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5))
    p2 = (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))
    return (
        f'<path d="M{x1:.1f} {y1:.1f} Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
        f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2:.1f} {y2:.1f} L{p2[0]:.1f} {p2[1]:.1f}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def ell(cx, cy, rx, ry, col, fill_op=0.0, sw=2.0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity="{fill_op}" stroke="{col}" stroke-width="{sw}"{d}/>'


def badge(x, y, label, kind="live"):
    fill = {"before": "#123B5D", "live": "#D9A441", "after": "#D71920"}[kind]
    tc = "#ffffff" if kind != "live" else "#123B5D"
    r = 12.5 if len(label) <= 2 else 14
    return (
        f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="2"/>'
        f'<text x="{x}" y="{y+4.2}" text-anchor="middle" fill="{tc}" style="font-family:\'Segoe UI\',Arial;font-size:12px;font-weight:800">{label}</text></g>'
    )


def ul(col=RED):
    return ("ul", col)


def wul(col=RED, th=None):
    return ("wul", col, th) if th else ("wul", col)


def _base_frame(o, W=1000, H=672, X1=262, X2=716, HY=118, state_tag="", checked_agenda=0, stars=0, rani_solved=False, show_takeaway=True):
    o.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    o.append(f'<rect width="{W}" height="300" fill="#3dbcc4"/>')
    o.append(f'<rect y="300" width="{W}" height="6" fill="#2aa3ab"/>')
    o.append(
        '<defs><linearGradient id="fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6e9ec"/><stop offset=".5" stop-color="#a9b0b7"/><stop offset="1" stop-color="#d4d8dc"/></linearGradient>'
        '<linearGradient id="tray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9ced3"/><stop offset="1" stop-color="#8b939b"/></linearGradient>'
        '<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#f1f4f6"/></linearGradient></defs>'
    )
    o.append('<rect x="22" y="22" width="956" height="612" rx="9" fill="url(#fr)" stroke="#7d858c" stroke-width="1.5"/>')
    o.append('<rect x="36" y="36" width="928" height="584" fill="url(#bd)" stroke="#8a929a" stroke-width="1.5"/>')
    o.append('<rect x="22" y="620" width="956" height="26" rx="4" fill="url(#tray)" stroke="#6f777e" stroke-width="1"/>')
    o.append('<g><rect x="880" y="626" width="74" height="22" rx="4" fill="#1f7a34"/><rect x="880" y="626" width="74" height="13" rx="4" fill="#2fa44a"/><rect x="882" y="642" width="70" height="6" rx="2" fill="#3a3f45"/></g>')

    o.append(f'<line x1="{X1}" y1="36" x2="{X1}" y2="620" stroke="{DARK}" stroke-width="6"/>')
    o.append(f'<line x1="{X2}" y1="36" x2="{X2}" y2="620" stroke="{DARK}" stroke-width="6"/>')
    o.append(f'<line x1="36" y1="{HY}" x2="964" y2="{HY}" stroke="{DARK}" stroke-width="6"/>')

    # KOLOM KIRI
    o.append(T(52, 88, "Tanggal: ..../..../20..", 19, BLU, True))
    o.append(T(52, 146, "Hari, Tgl : ..................", 15))
    o.append(T(52, 170, "Guru      : Kak ...............", 15))
    o.append(f'<line x1="48" y1="184" x2="246" y2="184" stroke="{BLK}" stroke-width="1.4"/>')
    o.append(T(52, 210, "Pertanyaan Pembuka", 16, RED, True, deco=wul(RED)))
    for i, s in enumerate(["Semua dokter adalah", "lulusan kedokteran.", "Rani adalah lulusan",
                           "kedokteran. Apakah pasti", "Rani seorang dokter?"]):
        o.append(T(52, 236 + i * 21, s, 15))
    if rani_solved:
        o.append(T(52, 348, "\u2717 Belum tentu! (D \u2282 L)", 14, RED, True))
    else:
        o.append(T(52, 350, "Pasti? \u2192 cek premisnya!", 14, RED))

    o.append(T(52, 384, "Agenda Belajar", 18, BLU, True, deco=wul(BLU)))
    ag_items = [
        ("1.", "Memahami silogisme", 1),
        ("2.", "Mengenali pola logis", 2),
        ("3.", "Menentukan kesimpulan", 3),
        ("", "yang valid", 3),
    ]
    for (n, s, idx_ag), y in zip(ag_items, [412, 436, 460, 480]):
        if n:
            o.append(T(52, y, n, 14, BLU, True))
        chk = " \u2713" if (idx_ag <= checked_agenda and idx_ag in (1, 2) or (idx_ag == 3 and not n and checked_agenda >= 3)) else ""
        if chk:
            o.append(TS(72, y, [(s, BLK, False), (chk, RED, True)], 14))
        else:
            o.append(T(72, y, s, 14))

    o.append(T(52, 518, "\u2605", 26, RED, True))
    o.append(T(86, 518, "Nama Siswa", 16, BLK, True))
    o.append(f'<rect x="46" y="530" width="200" height="84" fill="none" stroke="{BLK}" stroke-width="1.6"/>')
    o.append(f'<line x1="112" y1="530" x2="112" y2="614" stroke="{BLK}" stroke-width="1.3"/><line x1="179" y1="530" x2="179" y2="614" stroke="{BLK}" stroke-width="1.3"/>')
    centers = (79, 145.5, 212.5)
    for col_idx, xs in enumerate((46, 112, 179)):
        for yy in (558, 584):
            o.append(f'<line x1="{xs+8}" y1="{yy}" x2="{xs+58}" y2="{yy}" stroke="#9aa3ab" stroke-width="1" stroke-dasharray="3 3"/>')
        if col_idx < stars:
            o.append(T(centers[col_idx], 552, f"Siswa {col_idx+1} \u2605", 10.5, RED, True, "middle"))

    # HEADER KOLOM TENGAH
    if state_tag:
        o.append(T(512, 94, "SILOGISME", 54, BLU, True, "middle", deco=wul(RED, "3.2px")))
        o.append(
            f'<rect x="272" y="46" width="88" height="22" rx="5" fill="#123B5D"/>'
            f'<text x="316" y="61" text-anchor="middle" fill="#D9A441" style="font-family:\'Segoe UI\',Arial;font-size:10.5px;font-weight:800">{_esc(state_tag)}</text>'
        )
    else:
        o.append(T(489, 94, "SILOGISME", 60, BLU, True, "middle", deco=wul(RED, "3.5px")))

    # KOLOM KANAN
    o.append(T(840, 80, "KOSAKATA", 30, BLU, True, "middle", deco=wul(RED, "2.5px")))
    o.append(T(840, 108, "(Vocabulary)", 12, RED, False, "middle"))
    vocab = [("Silogisme", "Penalaran deduktif"), ("Premis", "Pernyataan dasar"), ("Mayor", "Premis utama"),
             ("Minor", "Premis kedua"), ("Konklusi", "Kesimpulan"), ("Valid", "Sahih"), ("Deduktif", "Umum ke khusus")]
    for i, (t, m) in enumerate(vocab):
        y = 152 + i * 44
        o.append(T(730, y, t, 16, BLK, True))
        o.append(T(808, y, ":", 16, BLK, True))
        o.append(T(820, y, m, 13, RED))
        o.append(f'<line x1="730" y1="{y+14}" x2="950" y2="{y+14}" stroke="#b8c1c9" stroke-width="1" stroke-dasharray="2 4"/>')
    o.append(T(730, 478, "\u2234  = maka / jadi", 13, RED, True))

    if show_takeaway:
        o.append(f'<rect x="728" y="492" width="226" height="118" rx="8" fill="#D9A441" fill-opacity=".14" stroke="{RED}" stroke-width="2.4"/>')
        o.append(T(741, 514, "INTI MATERI", 15, RED, True))
        o.append(T(741, 538, "Kesimpulan logis HARUS", 15, BLU, True))
        o.append(TS(741, 560, [("mengikuti ", BLU, True), ("PREMIS,", BLU, True, wul(RED))], 15))
        o.append(T(741, 582, "bukan asumsi atau", 15, BLU, True))
        o.append(T(741, 604, "pengetahuan pribadi.", 15, BLU, True))
    else:
        o.append(f'<rect x="728" y="492" width="226" height="118" rx="8" fill="none" stroke="#b8c1c9" stroke-width="1.4" stroke-dasharray="5 4"/>')
        o.append(T(841, 546, "(Ruang Kotak INTI MATERI", 12.5, "#7a8691", False, "middle"))
        o.append(T(841, 566, "ditulis saat Penutup 18:00)", 12, "#7a8691", False, "middle"))


def build_board(badges=True, state_tag=""):
    """Mockup Cetak Biru Lengkap."""
    W, H = 1000, 672
    o = []
    _base_frame(o, W, H, state_tag=state_tag, checked_agenda=0, stars=0, rani_solved=False, show_takeaway=True)
    cx0 = 276
    for x, y, n, s in [(cx0, 148, "1.", "Pengertian Silogisme"), (484, 148, "2.", "Premis & Kesimpulan"),
                       (cx0, 174, "3.", "Pola Penalaran"), (484, 174, "4.", "Strategi Penyelesaian")]:
        o.append(TS(x, y, [(n + " ", BLU, True), (s, BLK, False)], 15))
    o.append(TS(cx0, 204, [("Premis 1 + Premis 2 ", BLK, True, wul(BLU)), ("\u2192", RED, True), (" Konklusi", BLU, True, None)], 15))
    o.append(T(542, 204, "(deduktif: umum \u2192 khusus)", 11.5, RED))
    o.append(T(cx0, 230, "A: Semua S adalah P", 13) + T(444, 230, "E: Tidak ada S yang P", 13))
    o.append(T(cx0, 247, "I: Sebagian S adalah P", 13) + T(444, 247, "O: Sebagian S bukan P", 13))

    lab_x = 510

    def example(y_title, title, mark, lines, labels):
        res = TS(cx0, y_title, [(title, BLU, True, wul(BLU)), ("  " + mark, RED, True)], 15)
        ys = [y_title + 22, y_title + 43, y_title + 64]
        for i, (segs, y) in enumerate(zip(lines, ys)):
            res += TS(cx0, y, segs, 14)
            res += arrow(lab_x - 8, y - 5, lab_x + 8, y - 5, RED, 2, 0)
            res += T(lab_x + 12, y, labels[i], 13, RED, True)
        return res

    kc = [("Semua", BLK, False, wul(RED)), (" kucing adalah ", BLK, False), ("mamalia", BLK, False, wul(BLU)), (".", BLK, False)]
    mh = [("Semua", BLK, False, wul(RED)), (" ", BLK, False), ("mamalia", BLK, False, wul(BLU)), (" adalah hewan.", BLK, False)]
    k1 = [("\u2234 ", RED, True), ("Semua kucing adalah hewan.", BLK, True)]
    o.append(example(268, "CONTOH 1: VALID", "\u2713", [kc, mh, k1], ["Premis Mayor", "Premis Minor", "Konklusi \u2713"]))
    aj = [("Semua", BLK, False, wul(RED)), (" anjing adalah ", BLK, False), ("mamalia", BLK, False, wul(BLU)), (".", BLK, False)]
    k2 = [("\u2234 ", RED, True), ("Semua kucing adalah anjing.", BLK, True, ("st", RED))]
    o.append(example(360, "CONTOH 2: INVALID", "\u2717", [kc, aj, k2], ["Premis Mayor", "Premis Minor", "Konklusi \u2717"]))
    o.append(T(cx0, 444, "Term tengah sama \u2260 kelompok sama!", 13, RED, True))
    ccx, ccy = 666, 306
    o.append(ell(ccx, ccy, 46, 35, BLU, .05, 2))
    o.append(ell(ccx, ccy + 7, 33, 25, BLK, .05, 1.8))
    o.append(ell(ccx, ccy + 14, 19, 13, RED, .12, 2))
    o.append(T(ccx, ccy - 20, "Hewan", 11, BLU, True, "middle"))
    o.append(T(ccx, ccy - 1, "Mamalia", 11, BLK, True, "middle"))
    o.append(T(ccx, ccy + 19, "Kucing", 10, RED, True, "middle"))
    dx, dy = 666, 400
    o.append(ell(dx, dy, 46, 35, BLK, .04, 2))
    o.append(T(dx, dy - 22, "Mamalia", 11, BLK, True, "middle"))
    o.append(ell(dx - 20, dy + 8, 16, 15, BLU, .12, 2))
    o.append(ell(dx + 20, dy + 8, 16, 15, RED, .12, 2))
    o.append(T(dx - 20, dy + 11, "kucing", 8.5, BLU, True, "middle"))
    o.append(T(dx + 20, dy + 11, "anjing", 8.5, RED, True, "middle"))
    o.append(T(dx, dy + 12, "?", 14, RED, True, "middle"))
    for x, (n, s) in zip([276, 424, 572], [("IDENTIFY", "subjek & kata kunci"), ("CONNECT", "cari term tengah"), ("VERIFY", "uji kesimpulan")]):
        o.append(f'<rect x="{x}" y="456" width="136" height="42" rx="7" fill="none" stroke="{DARK}" stroke-width="2.2"/>')
        o.append(T(x + 68, 475, n, 16, BLU, True, "middle"))
        o.append(T(x + 68, 491, s, 11, BLK, False, "middle"))
    o.append(arrow(414, 477, 424, 477, RED, 2.4))
    o.append(arrow(562, 477, 572, 477, RED, 2.4))
    o.append(f'<rect x="270" y="508" width="438" height="108" rx="6" fill="none" stroke="{DARK}" stroke-width="1.8" stroke-dasharray="7 5"/>')
    o.append(T(282, 528, "LATIHAN", 15, RED, True, deco=wul(RED)))
    o.append(T(560, 528, "Mana yang valid?", 14, RED, True))
    o.append(T(282, 551, "P1: Semua barista adalah pekerja kafe.", 14))
    o.append(T(282, 570, "P2: Semua pekerja kafe dapat membuat kopi.", 14))
    o.append(T(282, 590, "a) Semua barista dapat membuat kopi.", 14, BLU))
    o.append(T(282, 609, "b) Semua yang dapat membuat kopi adalah barista.", 14, BLU))

    if badges:
        for args in [(262, 118, "B1", "before"), (222, 150, "B2", "before"), (950, 104, "B3", "before"),
                     (224, 384, "B4", "before"), (232, 516, "B5", "before"), (306, 66, "1a", "live"),
                     (244, 198, "1b", "live"), (700, 142, "2", "live"), (640, 226, "3", "live"),
                     (470, 262, "4", "live"), (600, 340, "5", "live"), (470, 354, "6", "live"),
                     (694, 450, "7", "live"), (694, 522, "8", "live"), (942, 494, "A", "after")]:
            o.append(badge(*args))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" class="board">' + "".join(o) + "</svg>"


def build_board_state1():
    """PAPAN 1 (Menit 00:00-12:00): Fokus Konsep, A-E-I-O, Contoh 1 (Valid) vs Contoh 2 (Invalid) & 3 Jebakan."""
    W, H = 1000, 672
    o = []
    _base_frame(o, W, H, state_tag="PAPAN 1 / 3", checked_agenda=2, stars=1, rani_solved=False, show_takeaway=False)
    cx0 = 276
    for x, y, n, s in [(cx0, 148, "1.", "Pengertian Silogisme"), (484, 148, "2.", "Premis & Kesimpulan"),
                       (cx0, 174, "3.", "Pola Penalaran"), (484, 174, "4.", "Strategi Penyelesaian")]:
        o.append(TS(x, y, [(n + " ", BLU, True), (s, BLK, False)], 15))
    o.append(TS(cx0, 204, [("Premis 1 + Premis 2 ", BLK, True, wul(BLU)), ("\u2192", RED, True), (" Konklusi", BLU, True, None)], 15))
    o.append(T(542, 204, "(deduktif: umum \u2192 khusus)", 11.5, RED))
    o.append(T(cx0, 232, "A: Semua S adalah P", 13.5) + T(452, 232, "E: Tidak ada S yang P", 13.5))
    o.append(T(cx0, 251, "I: Sebagian S adalah P", 13.5) + T(452, 251, "O: Sebagian S bukan P", 13.5))
    o.append(T(cx0, 269, "*Catatan: \"Sebagian\" = minimal 1 anggota (bukan harus setengah!)", 12, RED, True))

    lab_x = 510

    def example(y_title, title, mark, lines, labels):
        res = TS(cx0, y_title, [(title, BLU, True, wul(BLU)), ("  " + mark, RED, True)], 15)
        ys = [y_title + 23, y_title + 45, y_title + 67]
        for i, (segs, y) in enumerate(zip(lines, ys)):
            res += TS(cx0, y, segs, 14)
            res += arrow(lab_x - 8, y - 5, lab_x + 8, y - 5, RED, 2, 0)
            res += T(lab_x + 12, y, labels[i], 13, RED, True)
        return res

    kc = [("Semua", BLK, False, wul(RED)), (" kucing adalah ", BLK, False), ("mamalia", BLK, False, wul(BLU)), (".", BLK, False)]
    mh = [("Semua", BLK, False, wul(RED)), (" ", BLK, False), ("mamalia", BLK, False, wul(BLU)), (" adalah hewan.", BLK, False)]
    k1 = [("\u2234 ", RED, True), ("Semua kucing adalah hewan.", BLK, True)]
    o.append(example(296, "CONTOH 1: VALID", "\u2713", [kc, mh, k1], ["Premis Mayor", "Premis Minor", "Konklusi \u2713"]))

    aj = [("Semua", BLK, False, wul(RED)), (" anjing adalah ", BLK, False), ("mamalia", BLK, False, wul(BLU)), (".", BLK, False)]
    k2 = [("\u2234 ", RED, True), ("Semua kucing adalah anjing.", BLK, True, ("st", RED))]
    o.append(example(398, "CONTOH 2: INVALID", "\u2717", [kc, aj, k2], ["Premis Mayor", "Premis Minor", "Konklusi \u2717"]))
    o.append(T(cx0, 488, "Term tengah di predikat dua kali \u2192 hubungan TERBUKA!", 13, RED, True))

    ccx, ccy = 666, 335
    o.append(ell(ccx, ccy, 46, 35, BLU, .05, 2))
    o.append(ell(ccx, ccy + 7, 33, 25, BLK, .05, 1.8))
    o.append(ell(ccx, ccy + 14, 19, 13, RED, .12, 2))
    o.append(T(ccx, ccy - 20, "Hewan", 11, BLU, True, "middle"))
    o.append(T(ccx, ccy - 1, "Mamalia", 11, BLK, True, "middle"))
    o.append(T(ccx, ccy + 19, "Kucing", 10, RED, True, "middle"))

    dx, dy = 666, 436
    o.append(ell(dx, dy, 46, 35, BLK, .04, 2))
    o.append(T(dx, dy - 22, "Mamalia", 11, BLK, True, "middle"))
    o.append(ell(dx - 20, dy + 8, 16, 15, BLU, .12, 2))
    o.append(ell(dx + 20, dy + 8, 16, 15, RED, .12, 2))
    o.append(T(dx - 20, dy + 11, "kucing", 8.5, BLU, True, "middle"))
    o.append(T(dx + 20, dy + 11, "anjing", 8.5, RED, True, "middle"))
    o.append(T(dx, dy + 12, "?", 14, RED, True, "middle"))

    # Kotak 3 Kesalahan Umum di bawah
    o.append(f'<rect x="270" y="506" width="438" height="108" rx="6" fill="#fdf0f0" fill-opacity=".6" stroke="{RED}" stroke-width="1.8"/>')
    o.append(T(282, 526, "3 KESALAHAN UMUM (WAJIB HINDARI!):", 14, RED, True, deco=wul(RED)))
    o.append(TS(282, 549, [("1. Membalik \"Semua\": ", BLU, True), ("Semua A adalah B ", BLK, False), ("\u2260", RED, True), (" Semua B adalah A", BLK, False)], 12.8))
    o.append(TS(282, 572, [("2. Berbagi kategori: ", BLU, True), ("A \u2282 C dan B \u2282 C ", BLK, False), ("\u2260", RED, True), (" A adalah B", BLK, False)], 12.8))
    o.append(TS(282, 595, [("3. Asumsi luar: ", BLU, True), ("Fakta nyata tapi tak ada di premis = ", BLK, False), ("INVALID \u2717", RED, True)], 12.8))

    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" class="board">' + "".join(o) + "</svg>"


def build_board_state2():
    """PAPAN 2 (Menit 12:00-16:30): Strategi IDENTIFY-CONNECT-VERIFY + Contoh Soal 1 & Contoh Soal 2."""
    W, H = 1000, 672
    o = []
    _base_frame(o, W, H, state_tag="PAPAN 2 / 3", checked_agenda=2, stars=2, rani_solved=False, show_takeaway=False)

    # Strategi di atas kolom tengah
    for x, (n, s) in zip([276, 424, 572], [("1. IDENTIFY", "subjek & kata kunci"), ("2. CONNECT", "cari term tengah"), ("3. VERIFY", "uji kesimpulan")]):
        o.append(f'<rect x="{x}" y="132" width="136" height="42" rx="7" fill="#f3f7fb" stroke="{DARK}" stroke-width="2.2"/>')
        o.append(T(x + 68, 151, n, 15, BLU, True, "middle"))
        o.append(T(x + 68, 167, s, 11, BLK, False, "middle"))
    o.append(arrow(414, 153, 424, 153, RED, 2.4))
    o.append(arrow(562, 153, 572, 153, RED, 2.4))

    # CONTOH SOAL 1
    o.append(f'<rect x="270" y="184" width="438" height="206" rx="6" fill="none" stroke="{BLU}" stroke-width="1.8"/>')
    o.append(TS(280, 204, [("CONTOH SOAL 1 ", BLU, True, wul(BLU)), ("(Universal + Partikular)", RED, True)], 14))
    o.append(TS(280, 225, [("P1: ", BLU, True), ("Semua", BLK, False, wul(RED)), (" ", BLK, False), ("siswa olimpiade (O)", BLK, False, wul(BLU)), (" ikut latihan pekanan (T).", BLK, False)], 12.6))
    o.append(TS(280, 245, [("P2: ", BLU, True), ("Sebagian", BLK, False, wul(RED)), (" anggota robotika (R) adalah ", BLK, False), ("siswa olimpiade (O)", BLK, False, wul(BLU)), (".", BLK, False)], 12.6))
    # Left-side analysis (x=280..595) while diagram sits at x=608..702
    o.append(TS(280, 268, [("1. IDENTIFY: ", BLU, True), ("Kata kunci ", BLK, False), ("Semua + Sebagian", RED, True)], 12.2))
    o.append(TS(280, 287, [("2. CONNECT : ", BLU, True), ("Term tengah = ", BLK, False), ("O", BLU, True), (" (O \u2282 T, R iris O)", BLK, False)], 12.2))
    o.append(TS(280, 306, [("3. VERIFY  : ", RED, True), ("Hanya ", BLK, False), ("sebagian R", RED, True), (" masuk T!", BLK, False)], 12.2))
    o.append(TS(280, 329, [("\u2234 Sebagian anggota R ikut latihan (T). ", BLK, True), ("\u2713 VALID", RED, True)], 12.8))
    o.append(TS(280, 353, [("Jebakan a: ", RED, True), ("Semua anggota R ikut latihan.", BLK, False, ("st", RED)), (" (Sebagian \u2260 Semua \u2717)", RED, False)], 12.0))
    o.append(TS(280, 373, [("Jebakan b: ", RED, True), ("Semua peserta latihan adalah R.", BLK, False, ("st", RED)), (" (Membalik P1 \u2717)", RED, False)], 12.0))

    # Diagram Soal 1 (placed cleanly at x=654, y=296)
    d1x, d1y = 654, 294
    o.append(ell(d1x, d1y, 44, 32, BLK, .04, 1.8))
    o.append(T(d1x, d1y - 19, "Latihan (T)", 9, BLK, True, "middle"))
    o.append(ell(d1x - 8, d1y + 5, 21, 16, BLU, .12, 1.8))
    o.append(T(d1x - 13, d1y + 8, "O", 9.5, BLU, True, "middle"))
    o.append(ell(d1x + 18, d1y + 9, 20, 15, RED, .12, 1.8))
    o.append(T(d1x + 26, d1y + 13, "R", 9.5, RED, True, "middle"))
    o.append(T(d1x + 5, d1y + 12, "\u00d7", 12, RED, True, "middle"))

    # CONTOH SOAL 2
    o.append(f'<rect x="270" y="400" width="438" height="214" rx="6" fill="none" stroke="{DARK}" stroke-width="1.8" stroke-dasharray="7 4"/>')
    o.append(TS(280, 420, [("CONTOH SOAL 2 ", BLU, True, wul(BLU)), ("(Negatif Universal + Partikular)", RED, True)], 14))
    o.append(TS(280, 441, [("P1: ", BLU, True), ("Tidak ada", BLK, False, wul(RED)), (" ", BLK, False), ("peserta ujian daring (P)", BLK, False, wul(BLU)), (" yg boleh buka buku (B).", BLK, False)], 12.5))
    o.append(TS(280, 461, [("P2: ", BLU, True), ("Sebagian", BLK, False, wul(RED)), (" pelajar kelas XII (X) adalah ", BLK, False), ("peserta ujian daring (P)", BLK, False, wul(BLU)), (".", BLK, False)], 12.5))
    o.append(TS(280, 484, [("1. IDENTIFY: ", BLU, True), ("Kata kunci ", BLK, False), ("Tidak ada (E) + Sebagian (I)", RED, True)], 12.2))
    o.append(TS(280, 503, [("2. CONNECT : ", BLU, True), ("Term tengah = ", BLK, False), ("P", BLU, True), (" (P pisah dari B)", BLK, False)], 12.2))
    o.append(TS(280, 522, [("3. VERIFY  : ", RED, True), ("X yang di P pasti di luar B!", BLK, False)], 12.2))
    o.append(TS(280, 545, [("\u2234 Sebagian pelajar XII tidak boleh buka buku. ", BLK, True), ("\u2713", RED, True)], 12.8))
    o.append(TS(280, 569, [("Jebakan a: ", RED, True), ("Semua pelajar XII tak boleh buka buku.", BLK, False, ("st", RED)), (" (\u2717)", RED, True)], 12.0))
    o.append(TS(280, 589, [("Jebakan b: ", RED, True), ("Sebagian pelajar XII boleh buka buku.", BLK, False, ("st", RED)), (" (Asumsi \u2717)", RED, False)], 12.0))

    # Diagram Soal 2 (placed cleanly at x=610..698, y=508)
    o.append(ell(642, 504, 19, 16, BLU, .12, 1.8))
    o.append(T(642, 500, "P", 9.5, BLU, True, "middle"))
    o.append(ell(684, 504, 17, 16, BLK, .06, 1.8))
    o.append(T(684, 508, "B", 9.5, BLK, True, "middle"))
    o.append(ell(620, 518, 20, 14, RED, .12, 1.8))
    o.append(T(610, 522, "X", 9.5, RED, True, "middle"))
    o.append(T(631, 513, "\u00d7", 12, RED, True, "middle"))

    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" class="board">' + "".join(o) + "</svg>"


def build_board_state3():
    """PAPAN 3 (Menit 16:30-20:00): Contoh Soal 3 (Tantangan 3 Premis) + Jawaban Kasus Rani + Kotak Inti Materi."""
    W, H = 1000, 672
    o = []
    _base_frame(o, W, H, state_tag="PAPAN 3 / 3", checked_agenda=3, stars=3, rani_solved=True, show_takeaway=True)

    # Strategi tetap di atas kolom tengah
    for x, (n, s) in zip([276, 424, 572], [("1. IDENTIFY", "subjek & kata kunci"), ("2. CONNECT", "cari term tengah"), ("3. VERIFY", "uji kesimpulan")]):
        o.append(f'<rect x="{x}" y="132" width="136" height="42" rx="7" fill="#f3f7fb" stroke="{DARK}" stroke-width="2.2"/>')
        o.append(T(x + 68, 151, n, 15, BLU, True, "middle"))
        o.append(T(x + 68, 167, s, 11, BLK, False, "middle"))
    o.append(arrow(414, 153, 424, 153, RED, 2.4))
    o.append(arrow(562, 153, 572, 153, RED, 2.4))

    # CONTOH SOAL 3 (3 Premis Berantai)
    o.append(f'<rect x="270" y="184" width="438" height="292" rx="6" fill="none" stroke="{RED}" stroke-width="2"/>')
    o.append(TS(280, 205, [("CONTOH SOAL 3 \u2014 CHALLENGE ", RED, True, wul(RED)), ("(Rantai 3 Premis)", BLU, True)], 14))
    o.append(TS(280, 227, [("P1: ", BLU, True), ("Semua", BLK, False, wul(RED)), (" ", BLK, False), ("lulusan try out (L)", BLK, False, wul(BLU)), (" adalah siswa ", BLK, False), ("disiplin belajar (D)", BLK, False, wul(BLU)), (".", BLK, False)], 12.5))
    o.append(TS(280, 247, [("P2: ", BLU, True), ("Semua", BLK, False, wul(RED)), (" siswa ", BLK, False), ("disiplin belajar (D)", BLK, False, wul(BLU)), (" mengatur ", BLK, False), ("jadwal harian (J)", BLK, False), (".", BLK, False)], 12.5))
    o.append(TS(280, 267, [("P3: ", BLU, True), ("Sebagian", BLK, False, wul(RED)), (" anggota klp. belajar (K) adalah ", BLK, False), ("lulusan try out (L)", BLK, False, wul(BLU)), (".", BLK, False)], 12.5))

    # Left of diagram (x=280..595) while diagram sits at x=654, y=324
    o.append(TS(280, 292, [("1. IDENTIFY: ", BLU, True), ("L, D, J, K | ", BLK, False), ("Semua (2x) + Sebagian", RED, True)], 12.0))
    o.append(TS(280, 312, [("2. CONNECT : ", BLU, True), ("P1+P2 (lewat D): ", BLK, False), ("L \u2282 D \u2282 J \u2192 L \u2282 J", RED, True)], 12.0))
    o.append(TS(280, 332, [("             ", BLU, True), ("+ P3 (lewat L): ", BLK, False), ("Sebagian K masuk L & J!", BLK, True)], 12.0))
    o.append(TS(280, 353, [("3. VERIFY  : ", RED, True), ("Uji opsi terhadap rantai L \u2282 D \u2282 J:", BLK, False)], 12.0))

    o.append(TS(284, 378, [("a) Semua anggota K disiplin belajar.", BLK, False, ("st", RED)), ("  \u2717 (Sebagian \u2260 Semua)", RED, True)], 12.2))
    o.append(TS(284, 399, [("b) Semua pengatur jadwal lulus try out.", BLK, False, ("st", RED)), ("  \u2717 (Membalik J \u2282 L)", RED, True)], 12.2))
    o.append(TS(284, 420, [("c) Sebagian anggota K mengatur jadwal harian.", BLU, True), ("  \u2713 VALID!", RED, True)], 12.8))
    o.append(TS(284, 441, [("d) Sebagian anggota K TIDAK mengatur jadwal.", BLK, False, ("st", RED)), ("  \u2717 (Asumsi luar!)", RED, True)], 12.2))
    o.append(T(284, 464, "\u2234 Jawaban C: Sebagian anggota K mengatur jadwal harian.", 12.6, BLK, True))

    # Diagram Soal 3 (at x=654, y=322, well above the options list!)
    cx3, cy3 = 656, 322
    o.append(ell(cx3, cy3, 42, 31, BLK, .04, 1.8))
    o.append(T(cx3, cy3 - 19, "Jadwal (J)", 8.5, BLK, True, "middle"))
    o.append(ell(cx3, cy3 + 5, 29, 21, BLU, .08, 1.6))
    o.append(T(cx3, cy3 - 6, "Disiplin (D)", 8, BLU, True, "middle"))
    o.append(ell(cx3 - 5, cy3 + 11, 15, 11, BLU, .16, 1.6))
    o.append(T(cx3 - 7, cy3 + 14, "L", 9, BLU, True, "middle"))
    o.append(ell(cx3 + 20, cy3 + 13, 19, 13, RED, .14, 1.8))
    o.append(T(cx3 + 29, cy3 + 17, "K", 9, RED, True, "middle"))
    o.append(T(cx3 + 5, cy3 + 14, "\u00d7", 11, RED, True, "middle"))

    # Kotak Pembahasan Tuntas Pertanyaan Pembuka (Kasus Rani) & Review
    o.append(f'<rect x="270" y="486" width="438" height="128" rx="6" fill="#eef5fc" stroke="{DARK}" stroke-width="1.8"/>')
    o.append(TS(280, 506, [("JAWABAN PERTANYAAN PEMBUKA (KASUS RANI):", BLU, True, wul(BLU))], 13.5))
    o.append(TS(280, 528, [("P1: Semua dokter (D) lulusan kedokteran (L) \u2192 ", BLK, False), ("D \u2282 L", BLU, True)], 12.2))
    o.append(TS(280, 548, [("P2: Rani lulusan kedokteran (L)             \u2192 ", BLK, False), ("Rani \u2208 L", BLU, True)], 12.2))
    o.append(TS(280, 570, [("CONNECT: ", RED, True), ("L di predikat 2x \u2192 Rani bisa di luar D!", BLK, False)], 12.2))
    o.append(TS(280, 596, [("\u2234 \"Rani pasti dokter\" = ", BLK, True), ("INVALID \u2717 (Belum tentu!)", RED, True)], 13.2))

    # Diagram kecil Rani di kanan bawah kolom tengah (x=656, y=540)
    rx, ry = 656, 538
    o.append(ell(rx, ry, 42, 28, BLK, .05, 1.8))
    o.append(T(rx, ry - 16, "Lulusan (L)", 8.5, BLK, True, "middle"))
    o.append(ell(rx - 15, ry + 6, 16, 13, BLU, .15, 1.6))
    o.append(T(rx - 15, ry + 10, "Dokter", 8, BLU, True, "middle"))
    o.append(T(rx + 16, ry + 10, "Rani?", 9.5, RED, True, "middle"))

    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" class="board">' + "".join(o) + "</svg>"


if __name__ == "__main__":
    import pathlib
    out_dir = pathlib.Path(__file__).resolve().parent.parent.parent.parent / "Materi" / "04 - Microteaching Silogisme" / "Gambar Papan Tulis"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "Papan 1 - Konsep & Validitas.svg").write_text(build_board_state1(), encoding="utf-8")
    (out_dir / "Papan 2 - Strategi & Contoh 1-2.svg").write_text(build_board_state2(), encoding="utf-8")
    (out_dir / "Papan 3 - Contoh 3 & Penutup.svg").write_text(build_board_state3(), encoding="utf-8")
