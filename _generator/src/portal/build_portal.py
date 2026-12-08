# -*- coding: utf-8 -*-
"""Generator Portal Beranda Materi (index.html) — Brain Academy by Ruangguru.
Menyajikan seluruh bahan ajar Penalaran Umum dalam tampilan katalog 1-klik yang bersih,
ramah non-teknis, bisa dibuka offline (file://) maupun lewat GitHub Pages.
"""
import base64
import pathlib
import urllib.parse

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
ROOT = GEN_DIR.parent
LOGO_PATH = GEN_DIR / "assets" / "ruangguru_logo.png"


def _logo_uri() -> str:
    b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def _href(rel_path: str) -> str:
    """Validasi file benar-benar ada di disk lalu encode URL secara aman."""
    target = ROOT / rel_path
    if not target.exists():
        raise FileNotFoundError(f"Portal target tidak ditemukan: {target}")
    return urllib.parse.quote(rel_path.replace("\\", "/"), safe="/")


CATALOG = [
    {
        "num": "01",
        "tag": "PERTEMUAN 07 · XII SMA",
        "kind": "interaktif",
        "kind_label": "Slide Interaktif",
        "accent": "teal",
        "title": "Penalaran Deduktif",
        "subtitle": "Latihan Soal Dasar Penalaran Deduktif",
        "desc": "Materi konsep demi konsep (pernyataan, negasi, konjungsi, disjungsi, implikasi, De Morgan, 3 argumen valid, kuantor, & fallacy) dengan simulator tabel kebenaran, Mini Kuis bertimer, dan Bank Soal.",
        "folder": "Materi/01 - Penalaran Deduktif (Pertemuan 07)",
        "chips": ["7 Bagian Materi", "53 Slide", "35 Soal Interaktif", "45 ⭐ StarChamp"],
        "primary": ("Buka Slide Interaktif", "Materi/01 - Penalaran Deduktif (Pertemuan 07)/Slide Interaktif - Penalaran Deduktif (P07).html"),
        "extras": [],
    },
    {
        "num": "02",
        "tag": "PERTEMUAN 08 · XII SMA",
        "kind": "interaktif",
        "kind_label": "Slide Interaktif",
        "accent": "blue",
        "title": "Penalaran Induktif",
        "subtitle": "Latihan Soal Dasar Penalaran Induktif",
        "desc": "Alur 6 langkah berpikir induktif (simpulan didukung teks, menjelaskan fenomena, struktur argumen & asumsi, penguat/pelemah, evaluasi fakta, definisi & analogi, hingga strategi paling efektif).",
        "folder": "Materi/02 - Penalaran Induktif (Pertemuan 08)",
        "chips": ["6 Bagian Materi", "42 Slide", "30 Soal Interaktif", "30 ⭐ StarChamp"],
        "primary": ("Buka Slide Interaktif", "Materi/02 - Penalaran Induktif (Pertemuan 08)/Slide Interaktif - Penalaran Induktif (P08).html"),
        "extras": [],
    },
    {
        "num": "03",
        "tag": "UTBK / SNBT REG 3 · 2026/2027",
        "kind": "bank",
        "kind_label": "Bank Soal & Presentasi",
        "accent": "amber",
        "title": "Bank Soal UTBK/SNBT (29 Soal)",
        "subtitle": "Pembahasan Lengkap Easy → Medium → Hard",
        "desc": "Paket latihan 29 soal pilihan ganda Penalaran Umum terurut dari Easy (10), Medium (12), hingga Hard (7) dengan timer adaptif, reveal bertahap untuk kelas/TV, plus versi PDF & PowerPoint.",
        "folder": "Materi/03 - Bank Soal UTBK SNBT (29 Soal)",
        "chips": ["29 Soal A–E", "Easy · Medium · Hard", "HTML · PDF · PPTX"],
        "primary": ("Buka Slide Interaktif", "Materi/03 - Bank Soal UTBK SNBT (29 Soal)/Slide Interaktif - Bank Soal UTBK SNBT.html"),
        "extras": [
            ("Slide PDF", "Materi/03 - Bank Soal UTBK SNBT (29 Soal)/Presentasi - Bank Soal UTBK SNBT.pdf"),
            ("Slide PPTX", "Materi/03 - Bank Soal UTBK SNBT (29 Soal)/Presentasi - Bank Soal UTBK SNBT.pptx"),
            ("Soal Asli PDF", "Materi/03 - Bank Soal UTBK SNBT (29 Soal)/Bahan Referensi/Soal Asli Bank Soal (PDF).pdf"),
        ],
    },
    {
        "num": "04",
        "tag": "MICROTEACHING · 20 MENIT",
        "kind": "microteaching",
        "kind_label": "Modul Ajar & Papan Tulis",
        "accent": "emerald",
        "title": "Microteaching Silogisme",
        "subtitle": "Strategi Menarik Kesimpulan Logis & Sistematis",
        "desc": "Paket lengkap mengajar 20 menit: modul ajar akademis & RPP, slide naskah mengajar kata demi kata (word-for-word), serta cetak biru 3 siklus papan tulis tiga kolom gaya Ruangguru.",
        "folder": "Materi/04 - Microteaching Silogisme",
        "chips": ["Modul Ajar PDF", "12 Slide Naskah", "3 Siklus Papan Tulis"],
        "primary": ("Buka Modul Ajar (PDF)", "Materi/04 - Microteaching Silogisme/Modul Ajar - Silogisme.pdf"),
        "extras": [
            ("Slide & Naskah (PDF)", "Materi/04 - Microteaching Silogisme/Slide & Naskah Papan Tulis - Silogisme.pdf"),
            ("Slide PPTX", "Materi/04 - Microteaching Silogisme/Slide & Naskah Papan Tulis - Silogisme.pptx"),
        ],
    },
]


def build_portal_html() -> str:
    logo_uri = _logo_uri()
    cards_html = []
    for item in CATALOG:
        p_lbl, p_path = item["primary"]
        p_url = _href(p_path)
        chips_html = "".join(f'<span class="chip">{c}</span>' for c in item["chips"])
        extras_html = "".join(
            f'<a class="btn-sec" href="{_href(ep)}" target="_blank" rel="noopener">{el}</a>'
            for el, ep in item["extras"]
        )
        search_blob = f'{item["num"]} {item["tag"]} {item["title"]} {item["subtitle"]} {item["desc"]} {" ".join(item["chips"])}'.lower()
        cards_html.append(
            f'''<article class="mat-card acc-{item["accent"]}" data-kind="{item["kind"]}" data-search="{search_blob}">
  <div class="mc-top">
    <span class="mc-num">{item["num"]}</span>
    <span class="mc-tag">{item["tag"]}</span>
    <span class="mc-kind">{item["kind_label"]}</span>
  </div>
  <h2 class="mc-title">{item["title"]}</h2>
  <div class="mc-sub">{item["subtitle"]}</div>
  <p class="mc-desc">{item["desc"]}</p>
  <div class="mc-chips">{chips_html}</div>
  <div class="mc-folder">Folder: <code>{item["folder"]}</code></div>
  <div class="mc-actions">
    <a class="btn-pri" href="{p_url}">{p_lbl} &rarr;</a>
    {extras_html}
  </div>
</article>'''
        )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Beranda Materi & Slide Interaktif Penalaran Umum — Brain Academy by Ruangguru">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%2300A8B5'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Segoe UI,Arial,sans-serif' font-size='28' font-weight='800' fill='%23ffffff'%3ERG%3C/text%3E%3C/svg%3E">
  <title>Beranda Materi Penalaran Umum &middot; Brain Academy by Ruangguru</title>
  <style>
:root{{
  --bg:#F8FAFC;--card:#FFFFFF;--ink:#0F172A;--ink2:#334155;--mut:#64748B;--line:#E2E8F0;
  --teal:#00A8B5;--teal-d:#0E7490;--teal-s:#F0FDFA;--teal-b:#99F6E4;
  --blue:#0284C7;--amber:#D97706;--amber-s:#FFFBEB;--amber-b:#FDE68A;--amber-i:#92400E;
  --green:#059669;
}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0;min-height:100vh;background:var(--bg);color:var(--ink);font-family:"Segoe UI","Inter",system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased}}
.top-strip{{height:5px;background:linear-gradient(90deg,#00A8B5 0%,#0E7490 55%,#F59E0B 100%)}}
.wrap{{max-width:1100px;margin:0 auto;padding:28px 20px 44px}}
.hero{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px 28px;margin-bottom:20px;box-shadow:0 8px 24px rgba(15,23,42,.04);display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}}
.hero-left{{flex:1;min-width:260px}}
.brand-row{{display:flex;align-items:center;gap:12px;margin-bottom:10px}}
.brand-logo{{height:38px;width:auto;display:block}}
.brand-sep{{width:1.5px;height:24px;background:var(--line)}}
.brand-tag{{font-size:11px;font-weight:800;letter-spacing:.09em;color:var(--teal-d)}}
.hero h1{{margin:0 0 6px;font-size:clamp(24px,3vw,32px);font-weight:800;letter-spacing:-.02em;line-height:1.15}}
.hero p{{margin:0;font-size:14.5px;color:var(--ink2);line-height:1.5;max-width:650px}}
.hero-stats{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;min-width:260px}}
.hstat{{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:11px 13px;text-align:center}}
.hstat b{{display:block;font-size:20px;font-weight:800;color:var(--teal-d)}}
.hstat span{{font-size:11px;font-weight:600;color:var(--mut)}}

.toolbar{{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:16px}}
.filters{{display:flex;gap:6px;flex-wrap:wrap}}
.fbtn{{background:var(--card);border:1px solid var(--line);color:var(--ink2);border-radius:999px;padding:7px 14px;font-size:12.5px;font-weight:700;cursor:pointer;font-family:inherit;transition:all .15s}}
.fbtn:hover{{border-color:var(--teal);color:var(--teal-d);background:var(--teal-s)}}
.fbtn.active{{background:var(--teal);border-color:var(--teal);color:#FFFFFF}}
.search-in{{width:290px;max-width:100%;padding:8px 14px;border:1px solid var(--line);border-radius:999px;font-size:13px;font-family:inherit;background:var(--card);color:var(--ink)}}
.search-in:focus{{outline:2.5px solid var(--teal);outline-offset:1px;border-color:var(--teal)}}

.grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}}
.mat-card{{background:var(--card);border:1px solid var(--line);border-top:4.5px solid var(--teal);border-radius:16px;padding:20px 22px;display:flex;flex-direction:column;gap:9px;box-shadow:0 4px 14px rgba(15,23,42,.03);transition:transform .15s,box-shadow .15s}}
.mat-card:hover{{transform:translateY(-2px);box-shadow:0 10px 24px rgba(15,23,42,.07)}}
.mat-card.acc-blue{{border-top-color:var(--blue)}}
.mat-card.acc-amber{{border-top-color:var(--amber)}}
.mat-card.acc-emerald{{border-top-color:var(--green)}}
.mc-top{{display:flex;align-items:center;gap:7px;flex-wrap:wrap}}
.mc-num{{background:var(--ink);color:#FFFFFF;font-size:11px;font-weight:800;padding:3px 8px;border-radius:7px}}
.mc-tag{{font-size:10.5px;font-weight:800;letter-spacing:.06em;color:var(--teal-d);background:var(--teal-s);border:1px solid var(--teal-b);padding:2.5px 9px;border-radius:999px}}
.mc-kind{{margin-left:auto;font-size:11px;font-weight:700;color:var(--mut)}}
.mc-title{{margin:2px 0 0;font-size:20px;font-weight:800;color:var(--ink);line-height:1.2}}
.mc-sub{{font-size:13.5px;font-weight:700;color:var(--teal-d)}}
.mc-desc{{margin:0;font-size:13.5px;line-height:1.5;color:var(--ink2)}}
.mc-chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:2px}}
.chip{{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:4px 9px;font-size:11.5px;font-weight:700;color:var(--ink2)}}
.mc-folder{{font-size:11.5px;color:var(--mut);margin-top:2px}}
.mc-folder code{{font-family:"Consolas",monospace;font-size:11px;background:var(--bg);border:1px solid var(--line);padding:2px 6px;border-radius:5px;color:var(--ink2)}}
.mc-actions{{margin-top:auto;padding-top:10px;border-top:1px solid #F1F5F9;display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.btn-pri{{text-decoration:none;background:var(--teal);color:#FFFFFF;border-radius:9px;padding:9px 16px;font-size:13px;font-weight:700;display:inline-flex;align-items:center;gap:5px;transition:background .15s}}
.btn-pri:hover{{background:var(--teal-d)}}
.btn-sec{{text-decoration:none;background:var(--card);color:var(--ink2);border:1px solid var(--line);border-radius:9px;padding:8px 12px;font-size:12px;font-weight:600;transition:all .15s}}
.btn-sec:hover{{border-color:var(--teal);color:var(--teal-d);background:var(--teal-s)}}

.empty-msg{{display:none;text-align:center;padding:34px;background:var(--card);border:1px dashed var(--line);border-radius:14px;color:var(--mut);font-size:14px}}
.footer{{margin-top:24px;text-align:center;font-size:12px;color:var(--mut);line-height:1.6}}
@media(max-width:860px){{.grid{{grid-template-columns:1fr}}.hero-stats{{width:100%}}}}
  </style>
</head>
<body>
  <div class="top-strip"></div>
  <div class="wrap">
    <header class="hero">
      <div class="hero-left">
        <div class="brand-row">
          <img class="brand-logo" src="{logo_uri}" alt="Ruangguru">
          <span class="brand-sep"></span>
          <span class="brand-tag">BRAIN ACADEMY &middot; PENALARAN UMUM</span>
        </div>
        <h1>Beranda Materi &amp; Slide Mengajar</h1>
        <p>Pilih materi di bawah ini untuk langsung membuka slide presentasi interaktif, bank soal bertimer, atau modul PDF. Seluruh bahan siap pakai juga tersimpan rapi di folder <b>Materi/</b>.</p>
      </div>
      <div class="hero-stats">
        <div class="hstat"><b>4</b><span>Paket Materi</span></div>
        <div class="hstat"><b>94</b><span>Soal Interaktif</span></div>
        <div class="hstat"><b>3</b><span>Deck HTML</span></div>
      </div>
    </header>

    <div class="toolbar">
      <div class="filters" role="tablist" aria-label="Filter kategori materi">
        <button type="button" class="fbtn active" data-filter="all" onclick="setFilter('all')">Semua (4)</button>
        <button type="button" class="fbtn" data-filter="interaktif" onclick="setFilter('interaktif')">Materi Pertemuan (2)</button>
        <button type="button" class="fbtn" data-filter="bank" onclick="setFilter('bank')">Bank Soal (1)</button>
        <button type="button" class="fbtn" data-filter="microteaching" onclick="setFilter('microteaching')">Microteaching (1)</button>
      </div>
      <input type="search" class="search-in" id="search-in" placeholder="Cari materi, pertemuan, atau topik..." oninput="applyFilter()" aria-label="Cari materi">
    </div>

    <main class="grid" id="mat-grid">
      {"".join(cards_html)}
    </main>
    <div class="empty-msg" id="empty-msg">Tidak ada materi yang cocok dengan pencarian tersebut.</div>

    <footer class="footer">
      <b>Brain Academy by Ruangguru &middot; Penalaran Umum (SNBT)</b><br>
      Tip: Buka langsung <code>index.html</code> ini kapan saja untuk menavigasi semua materi kelas tanpa perlu mencari file satu per satu.
    </footer>
  </div>
  <script>
let curFilter = "all";
function setFilter(val) {{
  curFilter = val;
  document.querySelectorAll(".fbtn").forEach(b => b.classList.toggle("active", b.getAttribute("data-filter") === val));
  applyFilter();
}}
function applyFilter() {{
  const q = (document.getElementById("search-in").value || "").trim().toLowerCase();
  let shown = 0;
  document.querySelectorAll(".mat-card").forEach(card => {{
    const okKind = curFilter === "all" || card.getAttribute("data-kind") === curFilter;
    const okQuery = !q || (card.getAttribute("data-search") || "").includes(q);
    const vis = okKind && okQuery;
    card.style.display = vis ? "flex" : "none";
    if (vis) shown += 1;
  }});
  document.getElementById("empty-msg").style.display = shown ? "none" : "block";
}}
  </script>
</body>
</html>"""


def main():
    html_str = build_portal_html()
    out_path = ROOT / "index.html"
    out_path.write_text(html_str, encoding="utf-8")
    print(f"Generated index.html ({len(html_str):,} bytes | {len(CATALOG)} paket materi terverifikasi)")


if __name__ == "__main__":
    main()
