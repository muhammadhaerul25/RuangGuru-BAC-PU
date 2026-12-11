# -*- coding: utf-8 -*-
"""Generator Portal Beranda Materi (index.html) — Clean, Minimalist & Modern Edition.
Menyajikan seluruh bahan ajar Penalaran Umum dalam tata letak modern yang ringkas,
tanpa clutter teknis, muat 4 kartu di satu layar, dan bekerja 100% offline maupun di GitHub Pages.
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
        "eyebrow": "Pertemuan 07 · XII SMA",
        "kind": "interaktif",
        "format": "Slide Interaktif",
        "dot": "teal",
        "title": "Penalaran Deduktif",
        "desc": "Konsep logika deduktif, simulator tabel kebenaran, Mini Kuis bertimer, dan Bank Soal lengkap dengan pembahasan.",
        "meta": ["7 materi", "53 slide", "35 soal", "45 ⭐"],
        "primary": ("Buka Slide", "Materi/01 - Penalaran Deduktif (Pertemuan 07)/Slide Interaktif - Penalaran Deduktif (P07).html"),
        "extras": [],
    },
    {
        "num": "02",
        "eyebrow": "Pertemuan 08 · XII SMA",
        "kind": "interaktif",
        "format": "Slide Interaktif",
        "dot": "teal",
        "title": "Penalaran Induktif",
        "desc": "Perbedaan deduktif vs induktif, alur 6 langkah, bedah contoh visual per topik, serta 30 soal Mini Kuis & Bank Soal bertimer.",
        "meta": ["6 materi", "43 slide", "30 soal", "30 ⭐"],
        "primary": ("Buka Slide", "Materi/02 - Penalaran Induktif (Pertemuan 08)/Slide Interaktif - Penalaran Induktif (P08).html"),
        "extras": [],
    },
    {
        "num": "03",
        "eyebrow": "Pertemuan 09 · XII SMA",
        "kind": "interaktif",
        "format": "Slide Interaktif",
        "dot": "teal",
        "title": "Penalaran Kuantitatif",
        "desc": "Alur 6 langkah kuantitatif, KaBaTaKu & konversi pecahan, rasio & diskon bertingkat, pemodelan cerita, data tabel, dan pola bilangan.",
        "meta": ["5 pilar", "41 slide", "30 soal", "30 ⭐"],
        "primary": ("Buka Slide", "Materi/03 - Penalaran Kuantitatif (Pertemuan 09)/Slide Interaktif - Penalaran Kuantitatif (P09).html"),
        "extras": [],
    },
    {
        "num": "04",
        "eyebrow": "UTBK / SNBT Reg 3 · 2026/2027",
        "kind": "bank",
        "format": "HTML · PDF · PPTX",
        "dot": "amber",
        "title": "Bank Soal UTBK/SNBT",
        "desc": "29 soal Penalaran Umum terurut Easy → Medium → Hard dengan timer adaptif, reveal bertahap, serta versi PDF & PPTX.",
        "meta": ["29 soal A–E", "Easy · Medium · Hard", "90 panel"],
        "primary": ("Buka Slide", "Materi/04 - Bank Soal UTBK SNBT (29 Soal)/Slide Interaktif - Bank Soal UTBK SNBT.html"),
        "extras": [
            ("PDF", "Materi/04 - Bank Soal UTBK SNBT (29 Soal)/Presentasi - Bank Soal UTBK SNBT.pdf"),
            ("PPTX", "Materi/04 - Bank Soal UTBK SNBT (29 Soal)/Presentasi - Bank Soal UTBK SNBT.pptx"),
            ("Soal Asli", "Materi/04 - Bank Soal UTBK SNBT (29 Soal)/Bahan Referensi/Soal Asli Bank Soal (PDF).pdf"),
        ],
    },
    {
        "num": "05",
        "eyebrow": "Microteaching · 20 Menit",
        "kind": "microteaching",
        "format": "Modul & Papan Tulis",
        "dot": "green",
        "title": "Microteaching Silogisme",
        "desc": "Modul ajar akademis & RPP, 12 slide naskah mengajar word-for-word, serta cetak biru 3 siklus papan tulis tiga kolom.",
        "meta": ["Modul PDF", "12 slide naskah", "3 siklus papan"],
        "primary": ("Buka Modul PDF", "Materi/05 - Microteaching Silogisme/Modul Ajar - Silogisme.pdf"),
        "extras": [
            ("Slide PDF", "Materi/05 - Microteaching Silogisme/Slide & Naskah Papan Tulis - Silogisme.pdf"),
            ("PPTX", "Materi/05 - Microteaching Silogisme/Slide & Naskah Papan Tulis - Silogisme.pptx"),
        ],
    },
]


def build_portal_html() -> str:
    logo_uri = _logo_uri()
    cards_html = []
    for item in CATALOG:
        p_lbl, p_path = item["primary"]
        p_url = _href(p_path)
        meta_html = ' <span class="sep">&middot;</span> '.join(f"<span>{m}</span>" for m in item["meta"])
        extras_html = "".join(
            f'<a class="btn-sec" href="{_href(ep)}" target="_blank" rel="noopener">{el}</a>'
            for el, ep in item["extras"]
        )
        search_blob = f'{item["num"]} {item["eyebrow"]} {item["title"]} {item["desc"]} {" ".join(item["meta"])} {item["format"]}'.lower()
        cards_html.append(
            f'''<article class="mat-card" data-kind="{item["kind"]}" data-search="{search_blob}">
  <div class="mc-top">
    <span class="mc-eyebrow"><b>{item["num"]}</b> &middot; {item["eyebrow"]}</span>
    <span class="mc-fmt"><i class="dot {item["dot"]}"></i>{item["format"]}</span>
  </div>
  <h2 class="mc-title">{item["title"]}</h2>
  <p class="mc-desc">{item["desc"]}</p>
  <div class="mc-meta">{meta_html}</div>
  <div class="mc-actions">
    <a class="btn-pri" href="{p_url}">{p_lbl} <span class="arr">&rarr;</span></a>
    <div class="mc-extras">{extras_html}</div>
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
  <title>Beranda Materi &middot; Penalaran Umum</title>
  <style>
:root{{
  --bg:#FAFAFB;--card:#FFFFFF;--ink:#0F172A;--ink2:#475569;--mut:#94A3B8;
  --line:#EAECEF;--line-h:#CBD5E1;
  --teal:#00A8B5;--teal-d:#0E7490;--teal-s:#F0FDFA;
  --amber:#D97706;--green:#059669;
}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0;min-height:100vh;background:var(--bg);color:var(--ink);font-family:"Inter","Segoe UI",system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased}}
a:focus-visible,button:focus-visible,input:focus-visible{{outline:2px solid var(--teal);outline-offset:2px}}

/* Minimal Sticky Nav */
.nav{{position:sticky;top:0;z-index:20;height:60px;background:rgba(255,255,255,.88);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}}
.nav-in{{max-width:1040px;height:100%;margin:0 auto;padding:0 24px;display:flex;align-items:center;justify-content:space-between;gap:16px}}
.brand{{display:flex;align-items:center;gap:12px;min-width:0}}
.brand-logo{{height:26px;width:auto;display:block}}
.brand-sep{{width:1px;height:18px;background:var(--line)}}
.brand-txt{{font-size:13px;font-weight:700;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.nav-right{{display:flex;align-items:center;gap:12px}}
.nav-stat{{font-size:12px;font-weight:600;color:var(--mut);white-space:nowrap}}
.nav-stat b{{color:var(--ink2)}}
.search-wrap{{position:relative;display:flex;align-items:center}}
.search-in{{width:230px;height:34px;padding:0 30px 0 12px;border:1px solid var(--line);border-radius:9px;font-size:12.5px;font-family:inherit;background:var(--bg);color:var(--ink);transition:all .15s}}
.search-in::placeholder{{color:var(--mut)}}
.search-in:focus{{background:#FFFFFF;border-color:var(--teal);width:260px}}
.search-kbd{{position:absolute;right:8px;font-size:10.5px;font-weight:700;color:var(--mut);background:#FFFFFF;border:1px solid var(--line);border-radius:5px;padding:1px 5px;pointer-events:none;font-family:monospace}}

/* Main Container */
.wrap{{max-width:1040px;margin:0 auto;padding:30px 24px 44px}}
.page-head{{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-bottom:22px}}
.page-head h1{{margin:0 0 4px;font-size:clamp(24px,2.6vw,30px);font-weight:800;letter-spacing:-.025em;line-height:1.15}}
.page-head p{{margin:0;font-size:14px;color:var(--ink2)}}

/* Segmented Filter */
.seg{{display:inline-flex;background:#F1F5F9;border-radius:10px;padding:3px;gap:2px}}
.fbtn{{border:none;background:transparent;border-radius:8px;padding:6px 12px;font-size:12px;font-weight:600;color:var(--ink2);cursor:pointer;font-family:inherit;transition:all .15s}}
.fbtn:hover{{color:var(--ink)}}
.fbtn.active{{background:#FFFFFF;color:var(--ink);font-weight:700;box-shadow:0 1px 3px rgba(15,23,42,.08)}}

/* Clean 2x2 Grid */
.grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}}
.mat-card{{
  background:var(--card);border:1px solid var(--line);border-radius:16px;
  padding:22px 24px;display:flex;flex-direction:column;gap:10px;
  transition:transform .16s ease,border-color .16s ease,box-shadow .16s ease;
}}
.mat-card:hover{{transform:translateY(-2px);border-color:#99F6E4;box-shadow:0 12px 28px rgba(15,23,42,.05)}}
.mc-top{{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}}
.mc-eyebrow{{font-size:11.5px;font-weight:600;color:var(--mut);letter-spacing:.02em}}
.mc-eyebrow b{{color:var(--teal-d);font-weight:800}}
.mc-fmt{{display:inline-flex;align-items:center;gap:6px;font-size:11.5px;font-weight:600;color:var(--ink2)}}
.dot{{width:7px;height:7px;border-radius:50%;display:inline-block}}
.dot.teal{{background:var(--teal)}}
.dot.amber{{background:var(--amber)}}
.dot.green{{background:var(--green)}}
.mc-title{{margin:2px 0 0;font-size:20px;font-weight:800;letter-spacing:-.015em;color:var(--ink);line-height:1.22}}
.mc-desc{{margin:0;font-size:13.8px;line-height:1.54;color:var(--ink2)}}
.mc-meta{{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:12px;font-weight:600;color:var(--mut);margin-top:2px}}
.mc-meta span:not(.sep){{color:var(--ink2)}}
.mc-actions{{margin-top:auto;padding-top:12px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}}
.btn-pri{{
  text-decoration:none;background:var(--ink);color:#FFFFFF;border-radius:9px;
  padding:9px 15px;font-size:13px;font-weight:600;display:inline-flex;align-items:center;gap:6px;
  transition:background .15s ease;
}}
.btn-pri:hover{{background:var(--teal-d)}}
.btn-pri .arr{{transition:transform .15s ease}}
.btn-pri:hover .arr{{transform:translateX(3px)}}
.mc-extras{{display:flex;align-items:center;gap:6px;flex-wrap:wrap}}
.btn-sec{{
  text-decoration:none;background:transparent;color:var(--ink2);border:1px solid var(--line);
  border-radius:8px;padding:7px 10px;font-size:12px;font-weight:600;transition:all .15s;
}}
.btn-sec:hover{{border-color:var(--teal);color:var(--teal-d);background:var(--teal-s)}}

.empty-msg{{display:none;text-align:center;padding:44px 20px;background:var(--card);border:1px dashed var(--line);border-radius:16px;color:var(--ink2);font-size:14px}}
.footer{{margin-top:30px;padding-top:18px;border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;font-size:12px;color:var(--mut)}}

@media(max-width:820px){{
  .grid{{grid-template-columns:1fr}}
  .nav-stat,.search-kbd{{display:none}}
  .search-in,.search-in:focus{{width:180px}}
}}
@media(max-width:520px){{
  .brand-txt,.brand-sep{{display:none}}
  .wrap{{padding:22px 16px 36px}}
}}
  </style>
</head>
<body>
  <header class="nav">
    <div class="nav-in">
      <div class="brand">
        <img class="brand-logo" src="{logo_uri}" alt="Ruangguru">
        <span class="brand-sep"></span>
        <span class="brand-txt">Brain Academy &middot; Penalaran Umum</span>
      </div>
      <div class="nav-right">
        <span class="nav-stat"><b>5</b> Paket &middot; <b>124</b> Soal</span>
        <div class="search-wrap">
          <input type="search" class="search-in" id="search-in" placeholder="Cari materi..." oninput="applyFilter()" aria-label="Cari materi">
          <span class="search-kbd">/</span>
        </div>
      </div>
    </div>
  </header>

  <div class="wrap">
    <div class="page-head">
      <div>
        <h1>Beranda Materi</h1>
        <p>Pilih materi untuk langsung membuka slide interaktif, bank soal, atau modul ajar.</p>
      </div>
      <div class="seg" role="tablist" aria-label="Filter kategori">
        <button type="button" class="fbtn active" data-filter="all" onclick="setFilter('all')">Semua</button>
        <button type="button" class="fbtn" data-filter="interaktif" onclick="setFilter('interaktif')">Pertemuan</button>
        <button type="button" class="fbtn" data-filter="bank" onclick="setFilter('bank')">Bank Soal</button>
        <button type="button" class="fbtn" data-filter="microteaching" onclick="setFilter('microteaching')">Microteaching</button>
      </div>
    </div>

    <main class="grid" id="mat-grid">
      {"".join(cards_html)}
    </main>
    <div class="empty-msg" id="empty-msg">Tidak ada materi yang cocok dengan pencarian tersebut.</div>

    <footer class="footer">
      <span>Brain Academy by Ruangguru &middot; Penalaran Umum (SNBT)</span>
      <span>Tekan <b>/</b> untuk mencari materi dengan cepat</span>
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
document.addEventListener("keydown", e => {{
  const inp = document.getElementById("search-in");
  if (e.key === "/" && document.activeElement !== inp) {{ e.preventDefault(); inp.focus(); }}
  else if (e.key === "Escape" && document.activeElement === inp) {{ inp.value = ""; inp.blur(); applyFilter(); }}
}});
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
