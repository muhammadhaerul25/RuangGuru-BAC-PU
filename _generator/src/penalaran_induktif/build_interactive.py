# -*- coding: utf-8 -*-
"""Generator Presentasi Slide Interaktif HTML Mandiri (Minimalist & Interactive Edition)
Topik: Penalaran Induktif — Pertemuan ke-08 (XII SMA | SNBT | Brain Academy by Ruangguru).

Arsitektur Optimal:
- 12 Slide Statis (Cover, Peta Materi, 7 Slide Materi 100% Interaktif, 2 Transisi, Ringkasan)
- 1 Reusable Quiz Host (#slide-quiz-host) me-render 30 soal (13 Mini Kuis + 17 Bank Soal)
  secara dinamis -> total 42 slide logis yang ringan, bersih, dan minimalis.
- Topbar ringkas (settings popover ⚙), simulator interaktif di setiap slide materi
  (Stepper 6 Langkah, Uji Opsi, Uji Fenomena, Uji Negasi Asumsi, Uji Fakta, Checklist Definisi,
  Uji Analogi, Uji Strategi), serta panel pembahasan bertab yang rapi.
"""
import json
import pathlib
import re
import sys

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from penalaran_induktif.content_materi import DECK_META, SECTIONS, logo_data_uri
from penalaran_induktif.content_soal import BANK_PAKET_A_IDS, BANK_PAKET_B_IDS, QUESTIONS

ROOT = _SRC_DIR.parent.parent


def _minify_css(css: str) -> str:
    """Ringkas whitespace & komentar CSS agar ringan."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{}:;,>~])\s*", r"\1", css)
    return css.replace(";}", "}").strip()


def _build_cover_slide(section_first_idx: dict, bank_start_idx: int, mini_count: int, bank_count: int) -> str:
    topic_chips = "".join(
        f'<button type="button" class="cov-chip" onclick="goToSlide({section_first_idx[s["num"]]})">'
        f'<span>{s["num"]}</span>{s["short_title"]}</button>'
        for s in SECTIONS
    )
    return f'''<section class="slide-panel active cover-panel" id="slide-cover" data-slide-idx="0" data-type="cover">
  <div class="cover-box">
    <div class="cover-brand">
      <img class="cover-logo rg-logo" alt="Ruangguru">
      <span class="cover-sep"></span>
      <span class="cover-tag">{DECK_META["badge"]}</span>
    </div>
    <h1 class="cover-h1">{DECK_META["topic"]}</h1>
    <div class="cover-sub">{DECK_META["title"]}</div>
    <p class="cover-desc">Materi ringkas dengan <b>simulasi interaktif di setiap topik</b>, diselingi <b>{mini_count} Mini Kuis bertimer</b> dan <b>{bank_count} Bank Soal</b> (target <b>&#11088; {DECK_META["total_stars"]}</b>).</p>
    <div class="cov-chips">{topic_chips}</div>
    <div class="cover-actions">
      <button type="button" class="btn-pri lg" id="btn-start-main" onclick="startPresentation()">Mulai Presentasi &rarr;</button>
      <button type="button" class="btn-ghost lg" onclick="goToSlide({bank_start_idx})">Langsung ke Bank Soal</button>
    </div>
    <div class="cover-hint"><b>&larr;/&rarr;</b> pindah slide &middot; <b>A–E</b> pilih opsi &middot; <b>Enter</b> jawab/lanjut &middot; <b>Spasi</b> jeda timer &middot; <b>V</b> pembahasan &middot; <b>?</b> pintasan</div>
  </div>
</section>'''


def _build_objectives_slide(section_first_idx: dict, bank_start_idx: int, bank_count: int) -> str:
    cards = "".join(
        f'<button type="button" class="map-card" onclick="goToSlide({section_first_idx[s["num"]]})">'
        f'<div class="mc-row"><span class="mc-num">0{s["num"]}</span><span class="mc-sub">+{len(s["mini_quiz_ids"])} Mini Kuis</span></div>'
        f'<div class="mc-t">{s["short_title"]}</div><div class="mc-d">{s["summary"]}</div></button>'
        for s in SECTIONS
    )
    sc_pills = "".join(
        f'<span class="sc-pill">{lbl} <b>{cnt}&#11088;</b></span>'
        for lbl, _, cnt in DECK_META["kuis_breakdown"]
    )
    return f'''<section class="slide-panel obj-panel" id="slide-objectives" data-slide-idx="1" data-type="objectives">
  <div class="s-head">
    <div>
      <div class="s-kicker">PETA BELAJAR HARI INI</div>
      <h2 class="s-h2">Tujuan Pembelajaran &amp; 6 Topik Inti</h2>
    </div>
    <div class="prereq-tag"><span>Prasyarat:</span> {DECK_META["prereq"]}</div>
  </div>

  <div class="obj-summary">
    <p class="obj-goal">{DECK_META["learning_objective"]}</p>
    <div class="sc-strip">
      <span class="sc-label">&#11088; Target {DECK_META["total_stars"]} StarChamp:</span>
      {sc_pills}
    </div>
  </div>

  <div class="map-grid">
    {cards}
    <button type="button" class="map-card is-bank" onclick="goToSlide({bank_start_idx})">
      <div class="mc-row"><span class="mc-num bank">07</span><span class="mc-sub bank">{bank_count} Soal Sisa</span></div>
      <div class="mc-t">Bank Soal Interaktif (Paket A &amp; B)</div>
      <div class="mc-d">Latihan terpadu sisa Kuis 1–5 bertimer dengan bedah langkah &amp; analisis semua opsi.</div>
    </button>
  </div>

  <div class="action-bar">
    <div class="bar-hint">Klik kartu mana saja untuk melompat langsung, atau mulai berurutan dari Bagian 1.</div>
    <div class="bar-btns">
      <button type="button" class="btn-ghost" onclick="prevSlide()">&larr; Cover</button>
      <button type="button" class="btn-pri" onclick="nextSlide()">Mulai Bagian 1 &rarr;</button>
    </div>
  </div>
</section>'''


def _build_material_slide(sec: dict, slide_obj: dict, slide_idx: int, sub_idx: int, total_sub: int, next_lbl: str, section_first_idx: dict) -> str:
    sec_num = sec["num"]
    n_sec = len(SECTIONS)
    dots = "".join(
        f'<button type="button" class="sec-dot {"active" if s["num"] == sec_num else ("done" if s["num"] < sec_num else "")}" '
        f'title="Bagian {s["num"]}: {s["short_title"]}" aria-label="Ke Bagian {s["num"]}: {s["short_title"]}" '
        f'onclick="goToSlide({section_first_idx[s["num"]]})"></button>'
        for s in SECTIONS
    )
    return f'''<section class="slide-panel mat-panel" id="slide-mat-{sec_num}-{sub_idx+1}" data-slide-idx="{slide_idx}" data-type="material" data-sec="{sec_num}">
  <div class="s-top">
    <span class="pill-teal">{slide_obj["sub_badge"]}</span>
    <div class="sec-dots" role="navigation" aria-label="Navigasi {n_sec} Bagian">{dots}</div>
  </div>
  <div class="mat-hero">
    <h2 class="s-h2">{slide_obj["title"]}</h2>
    <p class="s-lead">{slide_obj["lead"]}</p>
  </div>
  <div class="mat-body">{slide_obj["body_html"]}</div>
  <div class="action-bar">
    <div class="bar-hint">Bagian <b>{sec_num} / {n_sec}</b> &middot; Klik titik progres kanan atas untuk lompat antar bagian.</div>
    <div class="bar-btns">
      <button type="button" class="btn-ghost" onclick="prevSlide()">&larr; Sebelumnya</button>
      <button type="button" class="btn-pri" onclick="nextSlide()">{next_lbl}</button>
    </div>
  </div>
</section>'''


def _build_transition_slide(
    slide_idx: int, slide_id: str, badge: str, title: str, sub: str,
    chips: list[str], accent: str, prev_lbl: str, next_lbl: str,
    mini_count: int = 0, show_mini_stats: bool = False,
) -> str:
    chips_html = "".join(f'<span class="tr-chip">{c}</span>' for c in chips)
    live_html = (
        f'<div class="tr-live">Mini Kuis: <b id="mini-done-stat">0 / {mini_count}</b> &middot; Bintang: <b id="mini-star-stat">0 &#11088;</b></div>'
        if show_mini_stats else ""
    )
    return f'''<section class="slide-panel trans-panel" id="{slide_id}" data-slide-idx="{slide_idx}" data-type="transition">
  <div class="trans-box acc-{accent}">
    <span class="pill-{accent}">{badge}</span>
    <h2 class="tr-h1">{title}</h2>
    <p class="tr-sub">{sub}</p>
    {live_html}
    <div class="tr-chips">{chips_html}</div>
    <div class="cover-actions">
      <button type="button" class="btn-ghost lg" onclick="prevSlide()">{prev_lbl}</button>
      <button type="button" class="btn-pri lg" onclick="nextSlide()">{next_lbl}</button>
    </div>
  </div>
</section>'''


def _build_summary_slide(slide_idx: int) -> str:
    return f'''<section class="slide-panel" id="slide-summary" data-slide-idx="{slide_idx}" data-type="summary">
  <div class="sum-wrap">
    <div class="sum-head">
      <div>
        <div class="s-kicker">EVALUASI &amp; STARCHAMP</div>
        <h2 class="s-h2">Ringkasan Belajar Penalaran Induktif</h2>
      </div>
      <div class="sum-actions">
        <button type="button" class="btn-ghost" onclick="goToSlide(0)">&larr; Cover</button>
        <button type="button" class="btn-ghost" onclick="copyResults()">Salin Rekap</button>
        <button type="button" class="btn-danger" id="btn-reset-all" onclick="confirmResetAll()">Reset</button>
      </div>
    </div>
    <div class="sum-stats">
      <div class="st-box star"><b id="sum-stars">0 / {DECK_META["total_stars"]} &#11088;</b><span>StarChamp</span></div>
      <div class="st-box ok"><b id="sum-correct">0</b><span>Benar</span></div>
      <div class="st-box no"><b id="sum-wrong">0</b><span>Kurang Tepat</span></div>
      <div class="st-box"><b id="sum-unanswered">{DECK_META["total_questions"]}</b><span>Belum Dijawab</span></div>
      <div class="st-box teal"><b id="sum-score">0%</b><span>Akurasi (<span id="sum-time">00:00</span>)</span></div>
    </div>
    <div class="m-kicker">PENGUASAAN PER 6 TOPIK (KLIK UNTUK ULANG MATERI)</div>
    <div class="tb-grid" id="topic-breakdown"></div>
    <div class="m-kicker" style="margin-top:4px">PETA 30 SOAL (KLIK UNTUK MENINJAU)</div>
    <div class="sum-grid" id="summary-grid"></div>
  </div>
</section>'''


def build_interactive_html() -> str:
    logo_uri = logo_data_uri()

    mat_count = sum(len(s["slides"]) for s in SECTIONS)
    mini_count = sum(len(s["mini_quiz_ids"]) for s in SECTIONS)
    bank_a_count = len(BANK_PAKET_A_IDS)
    bank_b_count = len(BANK_PAKET_B_IDS)
    total_bank = bank_a_count + bank_b_count

    section_first_idx = {}
    cur = 2
    for sec in SECTIONS:
        section_first_idx[sec["num"]] = cur
        cur += len(sec["slides"]) + len(sec["mini_quiz_ids"])
    bank_trans1_idx = cur
    bank_a_start = bank_trans1_idx + 1
    bank_trans2_idx = bank_a_start + bank_a_count
    bank_b_start = bank_trans2_idx + 1
    summary_idx = bank_b_start + bank_b_count
    total_slides = summary_idx + 1

    static_slides = []
    nav_items = []
    quiz_data = []

    static_slides.append(_build_cover_slide(section_first_idx, bank_trans1_idx, mini_count, total_bank))
    nav_items.append({"idx": 0, "group": "Pembuka", "kind": "info", "title": "Cover Presentasi", "sub": "Penalaran Induktif · P08"})

    static_slides.append(_build_objectives_slide(section_first_idx, bank_trans1_idx, total_bank))
    nav_items.append({"idx": 1, "group": "Pembuka", "kind": "info", "title": "Tujuan & Peta Materi", "sub": "6 Topik Inti · 30 ⭐"})

    idx = 2
    for s_pos, sec in enumerate(SECTIONS):
        s_num = sec["num"]
        grp = f"Bagian {s_num} · {sec['short_title']}"
        n_mat = len(sec["slides"])
        for m_i, sl in enumerate(sec["slides"]):
            next_lbl = "Lanjut Poin Berikutnya &rarr;" if m_i < n_mat - 1 else f"Mini Kuis {s_num}.1 &rarr;"
            static_slides.append(_build_material_slide(sec, sl, idx, m_i, n_mat, next_lbl, section_first_idx))
            nav_items.append({"idx": idx, "group": grp, "kind": "materi", "title": sl["title"], "sub": sl["sub_badge"]})
            idx += 1

        n_mq = len(sec["mini_quiz_ids"])
        for q_i, qid in enumerate(sec["mini_quiz_ids"]):
            q = QUESTIONS[qid]
            prev_lbl = "← Materi" if q_i == 0 else f"← Mini Kuis {s_num}.{q_i}"
            if q_i < n_mq - 1:
                next_lbl = f"Mini Kuis {s_num}.{q_i+2} →"
            elif s_pos < len(SECTIONS) - 1:
                nxt = SECTIONS[s_pos + 1]
                next_lbl = f"Bagian {nxt['num']}: {nxt['short_title']} →"
            else:
                next_lbl = "Masuk Bank Soal →"

            badge_text = f"MINI KUIS {s_num}.{q_i+1}"
            sub_badge = f"{q['source_quiz']} #{q['source_num']}"
            nav_items.append({"idx": idx, "group": grp, "kind": "mini", "qid": qid, "title": f"{badge_text} ({sub_badge})", "sub": q["category"]})
            quiz_data.append({
                "qid": qid, "slideIdx": idx, "mode": "mini", "label": f"MK {s_num}.{q_i+1}",
                "badge": badge_text, "source": sub_badge, "section": q["section"], "stars": q["stars"],
                "difficulty": q["difficulty"], "duration": q["duration_sec"], "category": q["category"],
                "stem": q["stem"], "prompt": q.get("prompt", ""), "options": q["options"], "answer": q["answer"],
                "key_concept": q["key_concept"], "steps": q["steps"], "option_analysis": q["option_analysis"],
                "prevLbl": prev_lbl, "nextLbl": next_lbl,
            })
            idx += 1

    assert idx == bank_trans1_idx
    static_slides.append(_build_transition_slide(
        idx, "slide-trans-bank1", "CHECKPOINT · 6 TOPIK TUNTAS",
        "Masuk Sesi Bank Soal Interaktif",
        "Semua konsep fondasi Penalaran Induktif sudah selesai. Sekarang tuntaskan 17 soal sisa (Kuis 1–5) menggunakan alur 6 langkah.",
        [f"<b>{bank_a_count}</b> Soal Paket A (Kuis 1–2)", f"<b>{bank_b_count}</b> Soal Paket B (Kuis 3–5)", "<b>1 &#11088;</b> per soal benar"],
        "teal", "&larr; Mini Kuis 6.2", "Mulai Paket A &rarr;",
        mini_count=mini_count, show_mini_stats=True,
    ))
    nav_items.append({"idx": idx, "group": "Bank Soal · Paket A (Kuis 1–2)", "kind": "trans", "title": "Pembuka Bank Soal", "sub": f"{total_bank} Soal Sisa"})
    idx += 1

    for b_i, qid in enumerate(BANK_PAKET_A_IDS):
        q = QUESTIONS[qid]
        badge_text = f"BANK {b_i+1:02d} / {total_bank}"
        sub_badge = f"{q['source_quiz']} #{q['source_num']}"
        prev_lbl = "← Checkpoint" if b_i == 0 else f"← Bank {b_i:02d}"
        next_lbl = "Masuk Paket B →" if b_i == bank_a_count - 1 else f"Bank {b_i+2:02d} →"
        nav_items.append({"idx": idx, "group": "Bank Soal · Paket A (Kuis 1–2)", "kind": "bank", "qid": qid, "title": f"Bank {b_i+1:02d} · {sub_badge}", "sub": q["category"]})
        quiz_data.append({
            "qid": qid, "slideIdx": idx, "mode": "bank1", "label": q["id"].replace("-", " #"),
            "badge": badge_text, "source": sub_badge, "section": q["section"], "stars": q["stars"],
            "difficulty": q["difficulty"], "duration": q["duration_sec"], "category": q["category"],
            "stem": q["stem"], "prompt": q.get("prompt", ""), "options": q["options"], "answer": q["answer"],
            "key_concept": q["key_concept"], "steps": q["steps"], "option_analysis": q["option_analysis"],
            "prevLbl": prev_lbl, "nextLbl": next_lbl,
        })
        idx += 1

    assert idx == bank_trans2_idx
    static_slides.append(_build_transition_slide(
        idx, "slide-trans-bank2", "PAKET B · KUIS 3–5",
        "Zona Argumen, Fakta, Konsep & Strategi",
        "9 soal terakhir menguji penguat pembanding, penyebab alternatif, evaluasi fakta, definisi/analogi, dan strategi paling efektif.",
        ["<b>3</b> Soal Kuis 3", "<b>3</b> Soal Kuis 4", "<b>3</b> Soal Kuis 5"],
        "amber", f"&larr; Bank {bank_a_count:02d}", "Mulai Paket B &rarr;",
    ))
    nav_items.append({"idx": idx, "group": "Bank Soal · Paket B (Kuis 3–5)", "kind": "trans", "title": "Masuk Paket B (Kuis 3–5)", "sub": f"{bank_b_count} Soal Terpadu"})
    idx += 1

    for b_i, qid in enumerate(BANK_PAKET_B_IDS):
        q = QUESTIONS[qid]
        global_b = bank_a_count + b_i + 1
        badge_text = f"BANK {global_b:02d} / {total_bank}"
        sub_badge = f"{q['source_quiz']} #{q['source_num']}"
        prev_lbl = "← Paket B" if b_i == 0 else f"← Bank {global_b-1:02d}"
        next_lbl = "Lihat Ringkasan ⭐ →" if b_i == bank_b_count - 1 else f"Bank {global_b+1:02d} →"
        nav_items.append({"idx": idx, "group": "Bank Soal · Paket B (Kuis 3–5)", "kind": "bank", "qid": qid, "title": f"Bank {global_b:02d} · {sub_badge}", "sub": q["category"]})
        quiz_data.append({
            "qid": qid, "slideIdx": idx, "mode": "bank2", "label": q["id"].replace("-", " #"),
            "badge": badge_text, "source": sub_badge, "section": q["section"], "stars": q["stars"],
            "difficulty": q["difficulty"], "duration": q["duration_sec"], "category": q["category"],
            "stem": q["stem"], "prompt": q.get("prompt", ""), "options": q["options"], "answer": q["answer"],
            "key_concept": q["key_concept"], "steps": q["steps"], "option_analysis": q["option_analysis"],
            "prevLbl": prev_lbl, "nextLbl": next_lbl,
        })
        idx += 1

    assert idx == summary_idx
    static_slides.append(_build_summary_slide(summary_idx))
    nav_items.append({"idx": summary_idx, "group": "Penutup", "kind": "info", "title": "Ringkasan & Skor", "sub": "StarChamp & 6 Topik"})

    sections_meta_json = json.dumps(
        [{"num": s["num"], "title": s["short_title"], "slideIdx": section_first_idx[s["num"]]} for s in SECTIONS],
        ensure_ascii=False, separators=(",", ":"),
    )
    quiz_data_json = json.dumps(quiz_data, ensure_ascii=False, separators=(",", ":"))
    nav_items_json = json.dumps(nav_items, ensure_ascii=False, separators=(",", ":"))

    raw_css = """
:root {
  --bg: #FFFFFF; --soft: #F8FAFC; --soft-2: #F1F5F9;
  --ink: #0F172A; --ink-2: #334155; --mut: #64748B; --line: #E2E8F0; --line-s: #F1F5F9;
  --teal: #00A8B5; --teal-d: #0E7490; --teal-s: #F0FDFA; --teal-b: #99F6E4;
  --ok: #059669; --ok-s: #ECFDF5; --ok-b: #A7F3D0;
  --no: #DC2626; --no-s: #FEF2F2; --no-b: #FECACA;
  --warn: #D97706; --warn-s: #FFFBEB; --warn-b: #FDE68A; --warn-i: #92400E;
  --info: #0284C7; --info-s: #F0F9FF; --info-b: #BAE6FD;
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; min-height: 100vh; background: var(--bg); color: var(--ink);
  font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}
code {
  font-family: "Consolas", "Cascadia Mono", ui-monospace, monospace;
  background: var(--soft-2); color: var(--teal-d);
  padding: 1px 6px; border-radius: 5px; font-size: 0.9em; font-weight: 700; white-space: nowrap;
}
button:focus-visible, a:focus-visible, select:focus-visible, input:focus-visible { outline: 2px solid var(--teal); outline-offset: 2px; }
.app-shell { min-height: 100vh; display: flex; flex-direction: column; }

/* Minimalist Topbar */
.topbar {
  position: sticky; top: 0; z-index: 30; height: 52px;
  background: rgba(255,255,255,0.92); backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line-s);
  display: flex; align-items: center; justify-content: space-between; padding: 0 20px; gap: 12px;
}
.progress-track { position: sticky; top: 52px; z-index: 29; height: 2.5px; background: var(--line-s); }
.progress-fill { height: 100%; width: 0%; background: var(--teal); transition: width .22s ease; }
.tb-left, .tb-right { display: flex; align-items: center; gap: 8px; }
.tb-left { min-width: 0; }
.tb-logo { height: 22px; width: auto; cursor: pointer; }
.tb-title { font-size: 13px; font-weight: 700; color: var(--ink-2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.icon-btn {
  height: 32px; padding: 0 10px; border-radius: 8px; border: 1px solid var(--line);
  background: #FFFFFF; color: var(--ink-2); font-size: 12px; font-weight: 600; font-family: inherit;
  cursor: pointer; text-decoration: none; display: inline-flex; align-items: center; gap: 5px; transition: all .15s;
}
.icon-btn:hover { border-color: var(--teal); color: var(--teal-d); background: var(--teal-s); }
.icon-btn.sq { width: 32px; padding: 0; justify-content: center; font-size: 14px; }
.star-pill {
  height: 32px; padding: 0 11px; border-radius: 999px; border: 1px solid var(--warn-b);
  background: var(--warn-s); color: var(--warn-i); font-size: 12px; font-weight: 800;
  font-variant-numeric: tabular-nums; cursor: pointer; display: inline-flex; align-items: center; gap: 4px;
}
.count-btn {
  height: 32px; padding: 0 11px; border-radius: 8px; border: 1px solid var(--line);
  background: var(--soft); color: var(--ink-2); font-size: 12px; font-weight: 700;
  font-variant-numeric: tabular-nums; cursor: pointer;
}
.count-btn:hover { border-color: var(--teal); color: var(--teal-d); background: var(--teal-s); }

/* Settings Popover */
.set-wrap { position: relative; }
.set-pop {
  display: none; position: absolute; right: 0; top: 40px; width: 230px; z-index: 45;
  background: #FFFFFF; border: 1px solid var(--line); border-radius: 12px; padding: 8px;
  box-shadow: 0 14px 32px rgba(15, 23, 42, 0.12); flex-direction: column; gap: 3px;
}
.set-pop.open { display: flex; }
.set-row {
  width: 100%; background: transparent; border: none; border-radius: 8px; padding: 8px 10px;
  font-size: 12.5px; font-weight: 600; color: var(--ink-2); cursor: pointer; font-family: inherit;
  display: flex; align-items: center; justify-content: space-between; text-align: left;
}
.set-row:hover { background: var(--soft); color: var(--ink); }
.set-state { font-size: 11px; font-weight: 800; padding: 2px 7px; border-radius: 999px; background: var(--soft-2); color: var(--mut); }
.set-state.on { background: var(--teal-s); color: var(--teal-d); }
.set-sep { height: 1px; background: var(--line-s); margin: 4px 2px; }

/* Stage */
.stage { flex: 1; display: flex; justify-content: center; padding: 20px 24px 24px; }
.slide-panel { display: none; width: 100%; max-width: 1080px; flex-direction: column; gap: 16px; animation: fadeIn .16s ease; }
.slide-panel.active { display: flex; }
@keyframes fadeIn { from { opacity: 0.4; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }

/* Buttons */
.btn-pri {
  background: var(--teal); color: #FFFFFF; border: none; border-radius: 10px;
  padding: 9px 18px; font-size: 13.5px; font-weight: 700; cursor: pointer; font-family: inherit; transition: all .15s;
}
.btn-pri:hover:not(:disabled) { background: var(--teal-d); }
.btn-pri:disabled { background: #CBD5E1; cursor: not-allowed; }
.btn-pri.lg { padding: 12px 24px; font-size: 14.5px; }
.btn-ok {
  background: var(--ok); color: #FFFFFF; border: none; border-radius: 10px;
  padding: 9px 18px; font-size: 13.5px; font-weight: 700; cursor: pointer; font-family: inherit;
}
.btn-ok:hover { background: #047857; }
.btn-ghost {
  background: #FFFFFF; color: var(--ink-2); border: 1px solid var(--line); border-radius: 10px;
  padding: 9px 15px; font-size: 13px; font-weight: 600; cursor: pointer; font-family: inherit; transition: all .15s;
}
.btn-ghost:hover { border-color: var(--teal); color: var(--teal-d); background: var(--teal-s); }
.btn-ghost.lg { padding: 12px 20px; font-size: 14px; }
.btn-danger {
  background: #FFFFFF; color: var(--no); border: 1px solid var(--no-b); border-radius: 10px;
  padding: 8px 14px; font-size: 12.5px; font-weight: 700; cursor: pointer; font-family: inherit;
}
.btn-danger:hover, .btn-danger.armed { background: var(--no); color: #FFFFFF; border-color: var(--no); }

/* Cover */
.cover-panel { justify-content: center; align-items: center; min-height: calc(100vh - 104px); }
.cover-box { width: 100%; max-width: 760px; text-align: center; padding: 28px 16px; }
.cover-brand { display: inline-flex; align-items: center; gap: 12px; margin-bottom: 18px; }
.cover-logo { height: 42px; width: auto; }
.cover-sep { width: 1px; height: 24px; background: var(--line); }
.cover-tag { font-size: 11px; font-weight: 800; letter-spacing: 0.1em; color: var(--teal-d); }
.cover-h1 { margin: 0 0 6px; font-size: clamp(32px, 4vw, 46px); font-weight: 800; letter-spacing: -0.03em; line-height: 1.1; }
.cover-sub { font-size: clamp(16px, 1.8vw, 20px); font-weight: 600; color: var(--teal); margin-bottom: 14px; }
.cover-desc { margin: 0 auto 24px; max-width: 580px; font-size: 15px; color: var(--ink-2); line-height: 1.58; }
.cov-chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-bottom: 28px; }
.cov-chip {
  display: inline-flex; align-items: center; gap: 7px; background: var(--soft); border: 1px solid var(--line);
  border-radius: 999px; padding: 6px 14px 6px 7px; font-size: 12.5px; font-weight: 600; color: var(--ink-2);
  cursor: pointer; font-family: inherit; transition: all .15s;
}
.cov-chip:hover { border-color: var(--teal); color: var(--teal-d); background: var(--teal-s); transform: translateY(-1px); }
.cov-chip span {
  width: 21px; height: 21px; border-radius: 50%; background: var(--teal); color: #FFFFFF;
  font-size: 11px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center;
}
.cover-actions { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }
.cover-hint { margin-top: 24px; font-size: 12px; color: var(--mut); }

/* Shared Slide Headers & Action Bar */
.s-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.s-head { display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.s-kicker, .m-kicker { font-size: 11px; font-weight: 800; letter-spacing: 0.09em; color: var(--mut); text-transform: uppercase; }
.s-h2 { margin: 4px 0 0; font-size: clamp(22px, 2.4vw, 28px); font-weight: 800; letter-spacing: -0.02em; line-height: 1.18; }
.s-lead { margin: 6px 0 0; font-size: 15px; color: var(--ink-2); line-height: 1.5; max-width: 820px; }
.pill-teal, .pill-amber, .pill-mini, .pill-soft {
  display: inline-flex; align-items: center; padding: 4px 11px; border-radius: 999px;
  font-size: 11px; font-weight: 800; letter-spacing: 0.05em;
}
.pill-teal { background: var(--teal-s); color: var(--teal-d); border: 1px solid var(--teal-b); }
.pill-amber { background: var(--warn-s); color: var(--warn-i); border: 1px solid var(--warn-b); }
.pill-mini { background: #F5F3FF; color: #6D28D9; border: 1px solid #DDD6FE; }
.pill-soft { background: var(--soft); color: var(--ink-2); border: 1px solid var(--line); font-weight: 700; }
.sec-dots { display: inline-flex; gap: 6px; align-items: center; }
.sec-dot { width: 9px; height: 9px; padding: 0; border: none; border-radius: 50%; background: var(--line); cursor: pointer; transition: all .2s; }
.sec-dot.done { background: var(--teal-b); }
.sec-dot.active { width: 24px; border-radius: 999px; background: var(--teal); }
.action-bar {
  margin-top: auto; padding-top: 14px; border-top: 1px solid var(--line-s);
  display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
}
.bar-hint { font-size: 12.5px; color: var(--mut); }
.bar-btns { display: flex; gap: 8px; flex-wrap: wrap; }

/* Objectives */
.prereq-tag { font-size: 12px; color: var(--ink-2); background: var(--soft); border: 1px solid var(--line); border-radius: 8px; padding: 6px 12px; }
.prereq-tag span { color: var(--mut); font-weight: 700; }
.obj-summary { background: var(--soft); border: 1px solid var(--line); border-radius: 14px; padding: 14px 18px; display: flex; flex-direction: column; gap: 10px; }
.obj-goal { margin: 0; font-size: 14px; line-height: 1.54; color: var(--ink); }
.sc-strip { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; font-size: 12px; }
.sc-label { font-weight: 800; color: var(--warn-i); margin-right: 4px; }
.sc-pill { background: #FFFFFF; border: 1px solid var(--line); border-radius: 999px; padding: 3px 10px; color: var(--ink-2); font-weight: 600; }
.sc-pill b { color: var(--warn-i); }
.map-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.map-card {
  text-align: left; font-family: inherit; background: #FFFFFF; border: 1px solid var(--line);
  border-radius: 13px; padding: 14px; cursor: pointer; display: flex; flex-direction: column; gap: 6px; transition: all .15s;
}
.map-card:hover { border-color: var(--teal); background: var(--teal-s); transform: translateY(-2px); }
.map-card.is-bank { grid-column: span 2; background: var(--soft); border-style: dashed; }
.mc-row { display: flex; justify-content: space-between; align-items: center; }
.mc-num { font-size: 11px; font-weight: 800; color: var(--teal-d); }
.mc-num.bank { color: var(--ink); }
.mc-sub { font-size: 11px; font-weight: 700; color: var(--mut); }
.mc-sub.bank { color: var(--warn-i); }
.mc-t { font-size: 14.5px; font-weight: 800; color: var(--ink); }
.mc-d { font-size: 12.5px; line-height: 1.44; color: var(--ink-2); }

/* Minimalist Material Layout & Interactive Micro-Labs */
.mat-hero { padding-bottom: 4px; }
.mat-body { margin: auto 0; }
.m-split { display: grid; grid-template-columns: 1fr 1.05fr; gap: 18px; align-items: stretch; }
.m-pane {
  background: #FFFFFF; border: 1px solid var(--line); border-radius: 16px;
  padding: 20px 22px; display: flex; flex-direction: column; gap: 12px;
}
.m-pane.soft { background: var(--soft); }
.m-p { margin: 0; font-size: 14px; line-height: 1.5; color: var(--ink-2); }
.hero-quote {
  margin: 0; padding: 12px 16px; border-left: 3px solid var(--teal); background: var(--teal-s);
  border-radius: 0 10px 10px 0; font-size: 15px; line-height: 1.52; color: var(--ink);
}
.cmp-row { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.cmp-item { background: var(--soft); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; display: flex; flex-direction: column; gap: 2px; }
.cmp-item.hi { background: var(--teal-s); border-color: var(--teal-b); }
.cmp-item span { font-size: 11px; font-weight: 700; color: var(--mut); }
.cmp-item b { font-size: 13px; color: var(--ink); }
.eq-card { background: var(--teal-s); border: 1px solid var(--teal-b); border-radius: 12px; padding: 13px 16px; display: flex; flex-direction: column; gap: 5px; }
.eq-line { font-family: "Consolas", monospace; font-size: 15px; font-weight: 800; color: var(--ink); }
.eq-res { font-size: 13.5px; color: var(--teal-d); font-weight: 600; }
.clean-list { margin: 0; padding-left: 18px; display: flex; flex-direction: column; gap: 9px; font-size: 14px; line-height: 1.5; color: var(--ink-2); }
.clean-list b { color: var(--ink); }
.tip-line { background: var(--warn-s); border: 1px solid var(--warn-b); border-radius: 10px; padding: 10px 13px; font-size: 13px; line-height: 1.45; color: var(--warn-i); }
.min-svg { width: 100%; max-width: 450px; height: auto; display: block; margin: 2px auto; }

/* Direct-View 6 Steps, 4 Traps & Rule Stack */
.trap-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
.trap-card { background: var(--no-s); border: 1px solid var(--no-b); border-radius: 10px; padding: 8px 11px; display: flex; flex-direction: column; gap: 2px; }
.trap-card b { font-size: 12.5px; color: var(--no); }
.trap-card span { font-size: 12px; line-height: 1.38; color: #7F1D1D; }

.flow-list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 7px; }
.flow-list li {
  display: flex; align-items: flex-start; gap: 10px; background: #FFFFFF;
  border: 1px solid var(--line); border-radius: 10px; padding: 9px 12px; font-size: 13px; line-height: 1.42; color: var(--ink-2);
}
.flow-list li b { color: var(--ink); }
.flow-list li.is-final { background: var(--ok-s); border-color: var(--ok-b); }
.fl-n {
  flex: 0 0 23px; height: 23px; border-radius: 50%; background: var(--teal); color: #FFFFFF;
  font-size: 11.5px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center; margin-top: 1px;
}
.flow-list li.is-final .fl-n { background: var(--ok); }

.rule-stack { display: flex; flex-direction: column; gap: 7px; }
.rule-row {
  display: flex; align-items: baseline; gap: 9px; padding: 8px 11px; border-radius: 10px;
  border: 1px solid var(--line); background: var(--soft); font-size: 13px; line-height: 1.42; color: var(--ink-2);
}
.rule-row b { flex: 0 0 92px; font-size: 12px; font-weight: 800; color: var(--ink); }
.rule-row.ok { background: var(--ok-s); border-color: var(--ok-b); }
.rule-row.ok b { color: var(--ok); }
.rule-row.no { background: var(--no-s); border-color: var(--no-b); }
.rule-row.no b { color: var(--no); }
.rule-row.info { background: var(--info-s); border-color: var(--info-b); }
.rule-row.info b { color: var(--info); }

.chk-inline { display: flex; flex-wrap: wrap; gap: 6px; }
.chk-inline .chk-pill { flex: 1; min-width: 118px; padding: 7px 10px; font-size: 12.5px; }

/* Segmented Tabs, Simulators, Bridge & Checklist */
.seg-tabs { display: inline-flex; background: var(--soft-2); border-radius: 10px; padding: 3px; gap: 3px; align-self: flex-start; }
.seg-btn {
  border: none; background: transparent; border-radius: 8px; padding: 6px 12px;
  font-size: 12px; font-weight: 700; color: var(--mut); cursor: pointer; font-family: inherit; transition: all .15s;
}
.seg-btn.is-active { background: #FFFFFF; color: var(--ink); box-shadow: 0 1px 3px rgba(15, 23, 42, 0.08); }
.tab-pane { display: none; flex-direction: column; gap: 10px; }
.tab-pane.is-active { display: flex; }

.mini-stem { font-size: 13.5px; line-height: 1.48; color: var(--ink); background: #FFFFFF; border: 1px solid var(--line); border-radius: 10px; padding: 10px 13px; }
.sim-box { display: flex; flex-direction: column; gap: 9px; }
.sim-btns { display: flex; flex-direction: column; gap: 6px; }
.sim-opt {
  width: 100%; text-align: left; display: flex; align-items: flex-start; gap: 10px;
  background: #FFFFFF; border: 1.5px solid var(--line); border-radius: 10px; padding: 9px 12px;
  font-size: 13px; line-height: 1.4; color: var(--ink); cursor: pointer; font-family: inherit; transition: all .15s;
}
.sim-opt:hover { border-color: var(--teal); }
.sim-opt.is-active[data-verdict="ok"] { border-color: var(--ok); background: var(--ok-s); }
.sim-opt.is-active[data-verdict="no"] { border-color: var(--no); background: var(--no-s); }
.sim-opt.is-active[data-verdict="info"] { border-color: var(--info); background: var(--info-s); }
.sim-key {
  flex: 0 0 22px; height: 22px; border-radius: 50%; background: var(--soft-2); color: var(--ink-2);
  font-size: 11px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center;
}
.sim-opt.is-active[data-verdict="ok"] .sim-key { background: var(--ok); color: #FFFFFF; }
.sim-opt.is-active[data-verdict="no"] .sim-key { background: var(--no); color: #FFFFFF; }
.sim-opt.is-active[data-verdict="info"] .sim-key { background: var(--info); color: #FFFFFF; }
.sim-feedback {
  display: flex; align-items: flex-start; gap: 8px; padding: 10px 12px; border-radius: 10px;
  font-size: 12.5px; line-height: 1.44; border: 1px solid var(--ok-b); background: var(--ok-s); color: var(--ink);
}
.sim-feedback.no { border-color: var(--no-b); background: var(--no-s); }
.sim-feedback.info { border-color: var(--info-b); background: var(--info-s); }
.sim-feedback.idle { border-color: var(--line); background: #FFFFFF; color: var(--mut); border-style: dashed; }
.sim-fb-tag { flex-shrink: 0; font-size: 10.5px; font-weight: 800; padding: 2px 8px; border-radius: 999px; background: var(--ok); color: #FFFFFF; }
.sim-feedback.no .sim-fb-tag { background: var(--no); }
.sim-feedback.info .sim-fb-tag { background: var(--info); }
.sim-feedback.idle .sim-fb-tag { background: var(--soft-2); color: var(--mut); }

/* Bridge Negation Lab */
.bridge-lab { display: flex; flex-direction: column; gap: 10px; }
.br-row { display: grid; grid-template-columns: 1fr auto 1fr; gap: 8px; align-items: center; }
.br-node { background: #FFFFFF; border: 1.5px solid var(--line); border-radius: 12px; padding: 12px; display: flex; flex-direction: column; gap: 4px; }
.br-node span { font-size: 10px; font-weight: 800; letter-spacing: 0.06em; color: var(--mut); }
.br-node b { font-size: 13px; line-height: 1.35; color: var(--ink); }
.br-mid { border-style: dashed; border-color: var(--warn); background: var(--warn-s); }
.br-mid span { color: var(--warn-i); }
.br-mid.negated { border-color: var(--no); background: var(--no-s); }
.br-mid.negated span { color: var(--no); }
.br-arrow, .br-down { text-align: center; font-weight: 800; color: var(--mut); font-size: 16px; }
.br-claim { border-radius: 12px; padding: 12px 14px; display: flex; flex-direction: column; gap: 3px; border: 1.5px solid var(--ok-b); background: var(--ok-s); }
.br-claim span { font-size: 10.5px; font-weight: 800; color: var(--ok); letter-spacing: 0.06em; }
.br-claim b { font-size: 13.5px; color: var(--ink); }
.br-claim.no { border-color: var(--no-b); background: var(--no-s); }
.br-claim.no span { color: var(--no); }
.btn-negate {
  align-self: flex-start; background: var(--ink); color: #FFFFFF; border: none; border-radius: 9px;
  padding: 9px 15px; font-size: 12.5px; font-weight: 700; cursor: pointer; font-family: inherit; transition: all .15s;
}
.btn-negate:hover { background: var(--teal-d); }

/* Definition Checklist Lab */
.chk-lab { display: flex; flex-direction: column; gap: 7px; }
.chk-pill {
  display: flex; align-items: center; gap: 9px; padding: 9px 12px; border-radius: 10px;
  border: 1.5px solid var(--line); background: var(--soft); font-size: 13.5px; font-weight: 600; cursor: pointer;
}
.chk-pill.is-on { border-color: var(--ok-b); background: var(--ok-s); color: #065F46; }
.chk-pill input { accent-color: var(--ok); width: 16px; height: 16px; cursor: pointer; }

/* Transitions */
.trans-panel { justify-content: center; align-items: center; min-height: calc(100vh - 104px); }
.trans-box { width: 100%; max-width: 680px; text-align: center; padding: 36px 28px; border: 1px solid var(--line); border-radius: 20px; background: var(--soft); }
.tr-h1 { margin: 14px 0 8px; font-size: clamp(24px, 2.8vw, 32px); font-weight: 800; letter-spacing: -0.02em; }
.tr-sub { margin: 0 auto 18px; max-width: 540px; font-size: 15px; color: var(--ink-2); line-height: 1.52; }
.tr-live { display: inline-block; background: #FFFFFF; border: 1px solid var(--teal-b); color: var(--teal-d); border-radius: 999px; padding: 6px 15px; font-size: 13px; margin-bottom: 14px; }
.tr-chips { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }
.tr-chip { background: #FFFFFF; border: 1px solid var(--line); border-radius: 9px; padding: 6px 12px; font-size: 12.5px; color: var(--ink-2); }

/* Quiz Host (Clean & Focused) */
.q-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.q-meta { display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
.q-cat { font-size: 12.5px; font-weight: 600; color: var(--mut); }
.timer-row { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }
.timer-pill {
  display: inline-flex; align-items: center; gap: 6px; height: 32px; padding: 0 11px; border-radius: 999px;
  background: var(--soft); border: 1.5px solid var(--line); font-variant-numeric: tabular-nums; font-weight: 800; font-size: 13px;
}
.t-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--teal); }
.timer-pill.warn { background: var(--warn-s); border-color: var(--warn-b); color: var(--warn-i); }
.timer-pill.warn .t-dot { background: var(--warn); }
.timer-pill.danger { background: var(--no-s); border-color: var(--no-b); color: var(--no); }
.timer-pill.danger .t-dot { background: var(--no); }
.timer-pill.paused { opacity: 0.72; }
.timer-pill.paused .t-dot { background: var(--mut); }
.tbtn, .tselect {
  height: 32px; padding: 0 9px; border-radius: 8px; border: 1px solid var(--line);
  background: #FFFFFF; color: var(--ink-2); font-size: 11.5px; font-weight: 600; cursor: pointer; font-family: inherit;
}
.tbtn:hover, .tselect:hover { border-color: var(--teal); color: var(--teal-d); background: var(--teal-s); }
.tbtn.flagged { background: var(--warn-s); border-color: var(--warn-b); color: var(--warn-i); }
.t-bar-track { height: 3px; background: var(--line-s); border-radius: 999px; overflow: hidden; }
.t-bar-fill { height: 100%; background: var(--teal); transition: width .35s linear, background-color .2s; }
.t-bar-fill.warn { background: var(--warn); }
.t-bar-fill.danger { background: var(--no); }

.q-card { background: var(--soft); border: 1px solid var(--line); border-radius: 14px; padding: 18px 22px; }
.q-stem { font-size: clamp(14.5px, 1.25vw, 16.5px); line-height: 1.58; color: var(--ink); }
.quote-stem { margin-top: 10px; padding: 10px 14px; background: #FFFFFF; border: 1px solid var(--line); border-radius: 9px; font-size: 14.5px; font-weight: 600; line-height: 1.48; }
.q-prompt { margin-top: 10px; font-size: clamp(15px, 1.3vw, 16.5px); font-weight: 700; color: var(--ink); }

.opts-list { display: flex; flex-direction: column; gap: 8px; }
.opt-btn {
  width: 100%; text-align: left; display: flex; align-items: center; gap: 13px;
  background: #FFFFFF; border: 1.5px solid var(--line); border-radius: 11px; padding: 11px 15px;
  cursor: pointer; font-family: inherit; transition: all .14s;
}
.opt-btn:hover:not(:disabled) { border-color: var(--teal); background: var(--teal-s); }
.opt-btn.selected { border-color: var(--teal); background: var(--teal-s); }
.opt-btn.is-correct { border-color: var(--ok); background: var(--ok-s); }
.opt-btn.is-wrong { border-color: var(--no); background: var(--no-s); }
.opt-btn:disabled { cursor: default; }
.opt-key {
  flex: 0 0 29px; height: 29px; border-radius: 50%; background: var(--soft); border: 1px solid #CBD5E1;
  color: var(--ink-2); font-weight: 800; font-size: 12.5px; display: flex; align-items: center; justify-content: center;
}
.opt-btn.selected .opt-key { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }
.opt-btn.is-correct .opt-key { background: var(--ok); border-color: var(--ok); color: #FFFFFF; }
.opt-btn.is-wrong .opt-key { background: var(--no); border-color: var(--no); color: #FFFFFF; }
.opt-txt { flex: 1; font-size: clamp(14px, 1.15vw, 15.5px); line-height: 1.42; color: var(--ink); }
.opt-tag { font-size: 11px; font-weight: 700; color: var(--mut); opacity: 0; flex-shrink: 0; }
.opt-btn.selected .opt-tag, .opt-btn.is-correct .opt-tag, .opt-btn.is-wrong .opt-tag { opacity: 1; }
.opt-btn.is-correct .opt-tag { color: var(--ok); }
.opt-btn.is-wrong .opt-tag { color: var(--no); }

/* Clean Segmented Explanation Panel */
.exp-box { border: 1px solid var(--line); border-radius: 14px; padding: 16px 18px; background: #FFFFFF; display: flex; flex-direction: column; gap: 11px; }
.exp-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.exp-head-l { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.verdict { display: inline-flex; align-items: center; padding: 4px 12px; border-radius: 999px; font-size: 12.5px; font-weight: 800; background: var(--teal-s); color: var(--teal-d); }
.verdict.ok { background: var(--ok-s); color: var(--ok); }
.verdict.no { background: var(--no-s); color: var(--no); }
.elap { font-size: 12px; font-weight: 600; color: var(--mut); font-variant-numeric: tabular-nums; }
.concept-line { background: var(--teal-s); border-radius: 9px; padding: 9px 13px; font-size: 13.5px; line-height: 1.46; color: var(--ink); }
.step-list { display: flex; flex-direction: column; gap: 7px; }
.step-item { background: var(--soft); border-radius: 9px; padding: 10px 13px; font-size: 13.5px; line-height: 1.46; color: var(--ink-2); }
.step-item b.sl { display: block; font-size: 12px; color: var(--teal-d); margin-bottom: 2px; }
.eval-list { display: flex; flex-direction: column; gap: 6px; }
.eval-row { display: flex; gap: 10px; padding: 8px 11px; border-radius: 9px; border: 1px solid var(--line-s); background: var(--soft); font-size: 12.5px; line-height: 1.4; }
.eval-row.is-ok { background: var(--ok-s); border-color: var(--ok-b); }
.eval-row.is-uw { background: var(--no-s); border-color: var(--no-b); }
.eval-k { flex: 0 0 22px; height: 22px; border-radius: 50%; background: #FFFFFF; border: 1px solid var(--line); font-weight: 800; font-size: 11px; display: flex; align-items: center; justify-content: center; }
.eval-row.is-ok .eval-k { background: var(--ok); border-color: var(--ok); color: #FFFFFF; }
.eval-row.is-uw .eval-k { background: var(--no); border-color: var(--no); color: #FFFFFF; }
.eval-b { flex: 1; color: var(--ink-2); }
.eval-b b { color: var(--ink); }

/* Summary */
.sum-wrap { display: flex; flex-direction: column; gap: 14px; }
.sum-head { display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.sum-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.sum-stats { display: grid; grid-template-columns: repeat(5, 1fr); gap: 9px; }
.st-box { background: var(--soft); border: 1px solid var(--line); border-radius: 12px; padding: 13px 10px; text-align: center; }
.st-box.star { background: var(--warn-s); border-color: var(--warn-b); color: var(--warn-i); }
.st-box.ok { background: var(--ok-s); border-color: var(--ok-b); }
.st-box.no { background: var(--no-s); border-color: var(--no-b); }
.st-box.teal { background: var(--teal-s); border-color: var(--teal-b); }
.st-box b { display: block; font-size: 20px; font-weight: 800; font-variant-numeric: tabular-nums; }
.st-box span { font-size: 11.5px; font-weight: 600; color: var(--mut); }
.tb-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 9px; }
.tb-card { background: var(--soft); border: 1px solid var(--line); border-radius: 11px; padding: 11px 13px; cursor: pointer; display: flex; flex-direction: column; gap: 7px; }
.tb-card:hover { border-color: var(--teal); background: var(--teal-s); }
.tb-top { display: flex; justify-content: space-between; font-size: 12.5px; font-weight: 700; }
.tb-bar { height: 5px; background: var(--line); border-radius: 999px; overflow: hidden; }
.tb-fill { height: 100%; background: var(--teal); border-radius: 999px; }
.sum-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(126px, 1fr)); gap: 7px; }
.sum-cell {
  border: 1px solid var(--line); border-radius: 9px; padding: 7px 10px; background: #FFFFFF; cursor: pointer;
  font-size: 11.5px; display: flex; justify-content: space-between; align-items: center; font-family: inherit;
}
.sum-cell:hover { border-color: var(--teal); }
.sum-cell.ok { background: var(--ok-s); border-color: var(--ok-b); }
.sum-cell.no { background: var(--no-s); border-color: var(--no-b); }
.sum-cell.flagged { box-shadow: inset 0 0 0 1.5px var(--warn); }

/* Drawer & Modal */
.backdrop { display: none; position: fixed; inset: 0; z-index: 50; background: rgba(15, 23, 42, 0.25); backdrop-filter: blur(2px); }
.backdrop.drawer-bd { justify-content: flex-end; }
.backdrop.modal-bd { justify-content: center; align-items: center; padding: 16px; }
.backdrop.open { display: flex; }
.drawer { width: 390px; max-width: 92vw; height: 100%; background: #FFFFFF; padding: 16px 18px; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; }
.dr-head { display: flex; align-items: center; justify-content: space-between; padding-bottom: 8px; border-bottom: 1px solid var(--line-s); }
.dr-head h3 { margin: 0; font-size: 15px; }
.dr-search { width: 100%; padding: 8px 12px; border: 1px solid var(--line); border-radius: 9px; font-size: 12.5px; font-family: inherit; background: var(--soft); }
.dr-filters { display: flex; gap: 5px; flex-wrap: wrap; }
.fbtn { background: var(--soft); border: 1px solid var(--line); color: var(--ink-2); border-radius: 999px; padding: 4px 10px; font-size: 11px; font-weight: 700; cursor: pointer; font-family: inherit; }
.fbtn.active { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }
.dr-grp { font-size: 10.5px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; color: var(--teal-d); padding: 8px 2px 3px; }
.dr-list { display: flex; flex-direction: column; gap: 5px; }
.dr-item {
  border: 1px solid var(--line); border-radius: 9px; padding: 8px 11px; background: #FFFFFF; cursor: pointer;
  text-align: left; display: flex; justify-content: space-between; align-items: center; gap: 8px; font-family: inherit;
}
.dr-item:hover, .dr-item.cur { border-color: var(--teal); background: var(--teal-s); }
.dr-t { font-size: 12.5px; font-weight: 700; color: var(--ink); }
.dr-s { font-size: 11px; color: var(--mut); }
.dr-b { font-size: 10px; font-weight: 800; padding: 3px 8px; border-radius: 999px; background: var(--soft); color: var(--mut); flex-shrink: 0; }
.dr-b.ok { background: var(--ok-s); color: var(--ok); }
.dr-b.no { background: var(--no-s); color: var(--no); }
.dr-b.mat { background: var(--teal-s); color: var(--teal-d); }

.modal-card { width: 100%; max-width: 440px; background: #FFFFFF; border-radius: 16px; padding: 20px 22px; box-shadow: 0 20px 44px rgba(15, 23, 42, 0.16); }
.kbd-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 12px; }
.kbd-row { display: flex; align-items: center; justify-content: space-between; background: var(--soft); border-radius: 8px; padding: 7px 10px; font-size: 12px; color: var(--ink-2); }
.kbd-k { background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 6px; padding: 2px 7px; font-size: 11px; font-weight: 800; font-family: monospace; color: var(--ink); }

.toast { position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%); background: var(--ink); color: #FFFFFF; padding: 9px 16px; border-radius: 999px; font-size: 12.5px; font-weight: 600; z-index: 60; opacity: 0; pointer-events: none; transition: opacity .2s; }
.toast.show { opacity: 1; }

@media (max-width: 920px) {
  .m-split, .tb-grid { grid-template-columns: 1fr; }
  .map-grid { grid-template-columns: repeat(2, 1fr); }
  .sum-stats { grid-template-columns: repeat(2, 1fr); }
  .tb-title { display: none; }
}
@media (max-width: 580px) {
  .map-grid, .kbd-grid, .cmp-row, .br-row, .trap-grid { grid-template-columns: 1fr; }
  .map-card.is-bank { grid-column: span 1; }
  .stage { padding: 14px; }
}
body.tv-mode .slide-panel { max-width: 1280px; }
body.tv-mode .s-h2 { font-size: 32px; }
body.tv-mode .s-lead, body.tv-mode .clean-list, body.tv-mode .sim-opt, body.tv-mode .flow-list li, body.tv-mode .rule-row { font-size: 16.5px; line-height: 1.54; }
body.tv-mode .q-stem, body.tv-mode .q-prompt { font-size: 20px; line-height: 1.55; }
body.tv-mode .opt-txt { font-size: 18px; }
body.tv-mode .step-item, body.tv-mode .concept-line { font-size: 16px; }
@media print {
  .topbar, .progress-track, .action-bar, .timer-row, .backdrop, .toast { display: none !important; }
  .slide-panel.active { display: flex !important; }
}
"""
    css = _minify_css(raw_css)

    js = f"""
const LOGO_URI = "{logo_uri}";
const QUIZ_DATA = {quiz_data_json};
const NAV_ITEMS = {nav_items_json};
const SECTIONS_META = {sections_meta_json};
const TOTAL_SLIDES = {total_slides};
const MINI_COUNT = {mini_count};
const TOTAL_STARS = {DECK_META["total_stars"]};
const STORAGE_KEY = "PU_P08_penalaran_induktif_v2";

const QUIZ_BY_ID = {{}};
const QUIZ_BY_SLIDE = {{}};
QUIZ_DATA.forEach(q => {{ QUIZ_BY_ID[q.qid] = q; QUIZ_BY_SLIDE[q.slideIdx] = q; }});

let currentIdx = 0, lastVisitedIdx = 0;
let soundEnabled = true, autoTimer = true, tvMode = false;
let drawerFilter = "All", drawerQuery = "";
let activeTimerId = null, activeTimerQid = null, lastTickMs = 0, tickSaveCounter = 0;
let audioCtx = null, resetArmedTimer = null, bridgeNegated = false;

const state = {{}};
function initDefaultState() {{
  QUIZ_DATA.forEach(q => {{
    state[q.qid] = {{
      selected: null, submitted: false, revealed: false, expTab: "steps",
      duration: q.duration, remaining: q.duration, elapsed: 0,
      running: false, timedOut: false, flagged: false
    }};
  }});
}}
initDefaultState();

function fmtDur(s) {{ const m = Math.floor(s/60), r = s%60; return m && r ? m+"m "+String(r).padStart(2,"0")+"d" : (m ? m+"m" : r+"d"); }}
function fmtClock(sec) {{ const s = Math.max(0, Math.floor(sec)); return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0"); }}

function saveState() {{
  try {{
    const p = {{ currentIdx, lastVisitedIdx, soundEnabled, autoTimer, tvMode, q: {{}} }};
    QUIZ_DATA.forEach(m => {{
      const s = state[m.qid];
      p.q[m.qid] = {{ selected: s.selected, submitted: s.submitted, revealed: s.revealed, duration: s.duration, remaining: Math.round(s.remaining), elapsed: Math.round(s.elapsed), timedOut: s.timedOut, flagged: s.flagged }};
    }});
    localStorage.setItem(STORAGE_KEY, JSON.stringify(p));
  }} catch (e) {{}}
}}

function loadState() {{
  try {{
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return;
    const sv = JSON.parse(raw);
    if (typeof sv.soundEnabled === "boolean") soundEnabled = sv.soundEnabled;
    if (typeof sv.autoTimer === "boolean") autoTimer = sv.autoTimer;
    if (typeof sv.tvMode === "boolean") tvMode = sv.tvMode;
    if (typeof sv.lastVisitedIdx === "number" && sv.lastVisitedIdx >= 0 && sv.lastVisitedIdx < TOTAL_SLIDES) lastVisitedIdx = sv.lastVisitedIdx;
    if (sv.q) QUIZ_DATA.forEach(m => {{
      const sq = sv.q[m.qid]; if (!sq) return;
      const st = state[m.qid];
      st.selected = sq.selected || null; st.submitted = Boolean(sq.submitted); st.revealed = Boolean(sq.revealed);
      if (typeof sq.duration === "number" && sq.duration >= 10) st.duration = sq.duration;
      if (typeof sq.remaining === "number") st.remaining = Math.max(0, sq.remaining);
      if (typeof sq.elapsed === "number") st.elapsed = Math.max(0, sq.elapsed);
      st.timedOut = Boolean(sq.timedOut); st.flagged = Boolean(sq.flagged);
    }});
    if (typeof sv.currentIdx === "number" && sv.currentIdx >= 0 && sv.currentIdx < TOTAL_SLIDES) {{
      currentIdx = sv.currentIdx;
      if (currentIdx > 0 && lastVisitedIdx === 0) lastVisitedIdx = currentIdx;
    }}
  }} catch (e) {{}}
}}

function showToast(msg) {{
  const el = document.getElementById("toast"); if (!el) return;
  el.textContent = msg; el.classList.add("show");
  clearTimeout(el._tid); el._tid = setTimeout(() => el.classList.remove("show"), 2000);
}}

function playTone(type) {{
  if (!soundEnabled) return;
  try {{
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    if (!audioCtx) audioCtx = new AC();
    if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {{}});
    const now = audioCtx.currentTime, osc = audioCtx.createOscillator(), g = audioCtx.createGain();
    osc.type = "sine";
    if (type === "ok") {{ osc.frequency.setValueAtTime(523.25, now); osc.frequency.setValueAtTime(659.25, now+0.09); g.gain.setValueAtTime(0.055, now); g.gain.exponentialRampToValueAtTime(0.001, now+0.24); }}
    else if (type === "no") {{ osc.frequency.setValueAtTime(290, now); osc.frequency.setValueAtTime(230, now+0.1); g.gain.setValueAtTime(0.055, now); g.gain.exponentialRampToValueAtTime(0.001, now+0.24); }}
    else {{ osc.frequency.setValueAtTime(660, now); osc.frequency.setValueAtTime(880, now+0.13); g.gain.setValueAtTime(0.065, now); g.gain.exponentialRampToValueAtTime(0.001, now+0.32); }}
    osc.connect(g); g.connect(audioCtx.destination); osc.start(now); osc.stop(now+0.34);
  }} catch (e) {{}}
}}

/* Interactive Material Micro-Labs */
function pickSimOption(btn) {{
  const box = btn.closest(".sim-box"); if (!box) return;
  const wasActive = btn.classList.contains("is-active");
  box.querySelectorAll(".sim-opt").forEach(b => b.classList.remove("is-active"));
  const fb = box.querySelector(".sim-feedback");
  if (wasActive) {{
    if (fb) {{
      fb.className = "sim-feedback idle";
      fb.querySelector(".sim-fb-tag").textContent = "Belum Dicek";
      fb.querySelector(".sim-fb-txt").textContent = "Klik salah satu opsi di atas untuk menguji jawabannya.";
    }}
    return;
  }}
  btn.classList.add("is-active");
  const v = btn.getAttribute("data-verdict") || "ok";
  if (fb) {{
    fb.className = "sim-feedback " + v;
    fb.querySelector(".sim-fb-tag").textContent = btn.getAttribute("data-tag") || "";
    fb.querySelector(".sim-fb-txt").textContent = btn.getAttribute("data-msg") || "";
  }}
}}
function toggleNegateLab() {{
  bridgeNegated = !bridgeNegated;
  const mid = document.getElementById("br-mid"), midTxt = document.getElementById("br-mid-txt");
  const claim = document.getElementById("br-claim"), cTag = document.getElementById("br-claim-tag"), cTxt = document.getElementById("br-claim-txt");
  const btn = document.getElementById("btn-negate");
  if (!mid || !claim) return;
  mid.classList.toggle("negated", bridgeNegated);
  mid.querySelector("span").textContent = bridgeNegated ? "ASUMSI DIINGKARI (NEGASI)" : "ASUMSI (NORMAL)";
  midTxt.textContent = bridgeNegated ? "Botol sendiri hanya sekali pakai lalu dibuang" : "Botol sendiri dipakai berulang kali";
  claim.className = "br-claim " + (bridgeNegated ? "no" : "ok");
  cTag.textContent = bridgeNegated ? "ARGUMEN RUNTUH ✗" : "KLAIM BERDIRI KUAT ✓";
  cTxt.textContent = bridgeNegated ? "Sampah plastik tidak berkurang! Terbukti asumsi ini wajib ada." : "Sampah plastik sekolah berkurang — argumen masuk akal!";
  btn.textContent = bridgeNegated ? "↺ Kembalikan Asumsi Normal" : "⚡ Coba Uji Negasi (Ingkari Asumsi)";
}}
function syncDefLab() {{
  const lab = document.getElementById("chk-lab"), out = document.getElementById("chk-out");
  if (!lab || !out) return;
  let on = 0;
  lab.querySelectorAll(".chk-pill").forEach(p => {{
    const c = p.querySelector("input").checked;
    p.classList.toggle("is-on", c);
    if (c) on += 1;
  }});
  const ok = on === 3;
  out.className = "sim-feedback " + (ok ? "ok" : "no");
  out.querySelector(".sim-fb-tag").textContent = ok ? "Memenuhi Definisi ✓" : ("Kurang " + (3 - on) + " Unsur ✗");
  out.querySelector(".sim-fb-txt").textContent = ok ? "Semua 3 unsur (MW ∧ RB ∧ TJ) terpenuhi utuh!" : "Definisi kedisiplinan belajar belum lengkap — cari opsi yang memenuhi semua unsur!";
}}

/* Settings Popover */
function toggleSettings(force) {{
  const pop = document.getElementById("set-pop"); if (!pop) return;
  const open = typeof force === "boolean" ? force : !pop.classList.contains("open");
  pop.classList.toggle("open", open);
}}
document.addEventListener("click", e => {{
  const w = document.querySelector(".set-wrap");
  if (w && !w.contains(e.target)) toggleSettings(false);
}});

/* Timer Engine */
function stopActiveTimer() {{
  if (activeTimerId !== null) {{ clearInterval(activeTimerId); activeTimerId = null; }}
  if (activeTimerQid && state[activeTimerQid]) state[activeTimerQid].running = false;
  activeTimerQid = null;
}}
function updateLiveStarBadge() {{
  let earned = 0;
  QUIZ_DATA.forEach(q => {{ const st = state[q.qid]; if (st.submitted && st.selected === q.answer) earned += q.stars; }});
  const p = document.getElementById("star-live-pill");
  if (p) p.innerHTML = "&#11088; " + earned + " / " + TOTAL_STARS;
}}
function renderTimerUI(qid) {{
  const st = state[qid];
  if (!st || !QUIZ_BY_SLIDE[currentIdx] || QUIZ_BY_SLIDE[currentIdx].qid !== qid) return;
  const clock = document.getElementById("qh-clock"), pill = document.getElementById("qh-timer-pill");
  const bar = document.getElementById("qh-timer-bar"), tog = document.getElementById("qh-btn-toggle");
  const flag = document.getElementById("qh-btn-flag");
  const rem = Math.ceil(st.remaining);
  if (flag) {{ flag.classList.toggle("flagged", st.flagged); flag.innerHTML = st.flagged ? "&#9873; Ditandai" : "&#9873;"; }}
  if (!clock || !pill || !bar || !tog) return;
  clock.textContent = rem <= 0 ? "00:00" : fmtClock(rem);
  bar.style.width = (st.duration > 0 ? Math.max(0, Math.min(100, (st.remaining/st.duration)*100)) : 0) + "%";
  pill.classList.remove("warn","danger","paused"); bar.classList.remove("warn","danger");
  if (rem <= 10) {{ pill.classList.add("danger"); bar.classList.add("danger"); }}
  else if (rem <= 20) {{ pill.classList.add("warn"); bar.classList.add("warn"); }}
  if (!st.running && rem > 0) pill.classList.add("paused");
  tog.textContent = rem <= 0 ? "Habis" : (st.running ? "Jeda" : "Mulai");
}}
function startTimer(qid) {{
  stopActiveTimer();
  const st = state[qid]; if (!st || st.remaining <= 0 || st.submitted) {{ renderTimerUI(qid); return; }}
  st.running = true; activeTimerQid = qid; lastTickMs = Date.now(); tickSaveCounter = 0;
  renderTimerUI(qid);
  activeTimerId = setInterval(() => {{
    if (!st.running) return;
    const now = Date.now(), dt = Math.min(2, Math.max(0.2, (now - lastTickMs)/1000));
    lastTickMs = now; st.remaining = Math.max(0, st.remaining - dt); st.elapsed += dt; tickSaveCounter += 1;
    if (st.remaining <= 0) {{
      st.remaining = 0; st.running = false; st.timedOut = true;
      stopActiveTimer(); playTone("timeout"); syncQuizHost(qid); saveState();
    }} else {{
      renderTimerUI(qid); if (tickSaveCounter % 5 === 0) saveState();
    }}
  }}, 500);
}}
function toggleTimer(qid) {{
  const st = state[qid]; if (!st || st.remaining <= 0 || st.submitted) return;
  if (st.running) {{ stopActiveTimer(); renderTimerUI(qid); saveState(); }} else startTimer(qid);
}}
function addTime(qid, sec) {{
  const st = state[qid]; if (!st) return;
  st.remaining += sec; if (st.remaining > st.duration) st.duration = Math.ceil(st.remaining);
  st.timedOut = false;
  if (!st.running && !st.submitted && !st.revealed) startTimer(qid); else renderTimerUI(qid);
  saveState();
}}
function setCustomTimer(qid, sec) {{
  const st = state[qid]; if (!st || !sec || sec < 10) return;
  st.duration = sec; st.remaining = sec; st.elapsed = 0; st.timedOut = false;
  if (!st.submitted && !st.revealed) startTimer(qid); else renderTimerUI(qid);
  saveState(); showToast("Timer " + fmtClock(sec));
}}
function resetQuestion(qid) {{
  const m = QUIZ_BY_ID[qid], st = state[qid]; if (!m || !st) return;
  st.duration = m.duration; st.remaining = m.duration; st.elapsed = 0;
  st.timedOut = false; st.submitted = false; st.revealed = false; st.selected = null; st.expTab = "steps";
  renderQuizHost(m); updateLiveStarBadge(); startTimer(qid); saveState();
}}
function toggleFlag(qid) {{
  state[qid].flagged = !state[qid].flagged; renderTimerUI(qid); saveState();
  showToast(state[qid].flagged ? "Ditandai ragu" : "Tanda ragu dihapus");
}}

/* Reusable Quiz Host */
function renderQuizHost(q) {{
  const host = document.getElementById("slide-quiz-host");
  const st = state[q.qid];
  const keys = Object.keys(q.options);
  const isMini = q.mode === "mini";

  host.className = "slide-panel quiz-panel active";
  host.setAttribute("data-slide-idx", String(q.slideIdx));
  host.setAttribute("data-qid", q.qid);

  const presets = Array.from(new Set([q.duration, Math.round(st.duration), 30, 45, 60, 90])).sort((a,b)=>a-b);
  const tOpts = presets.map(s => '<option value="'+s+'"'+(s===Math.round(st.duration)?' selected':'')+'>'+fmtDur(s)+'</option>').join("");

  const optsHtml = keys.map(k =>
    '<button type="button" class="opt-btn" data-opt="'+k+'" onclick="selectOption(\\''+q.qid+'\\',\\''+k+'\\')">'+
    '<span class="opt-key">'+k+'</span><span class="opt-txt">'+q.options[k]+'</span><span class="opt-tag"></span></button>'
  ).join("");

  const stepsHtml = q.steps.map((s,i) =>
    '<div class="step-item"><b class="sl">'+(i+1)+'. '+s[0]+'</b>'+s[1]+'</div>'
  ).join("");

  const evalHtml = keys.map(k => {{
    const oa = q.option_analysis[k], isOk = oa[0] === "benar";
    return '<div class="eval-row '+(isOk?"is-ok":"")+'" id="qh-eval-'+k+'"><span class="eval-k">'+k+'</span><div class="eval-b"><b>'+q.options[k]+'</b> &mdash; '+oa[1]+'</div></div>';
  }}).join("");

  host.innerHTML =
    '<div class="q-head">'+
      '<div class="q-meta">'+
        '<span class="'+(isMini?"pill-mini":"pill-teal")+'">'+q.badge+'</span>'+
        '<span class="pill-soft">'+q.source+' &middot; +'+q.stars+'&#11088;</span>'+
        '<span class="q-cat">'+q.category+'</span>'+
      '</div>'+
      '<div class="timer-row">'+
        '<div class="timer-pill" id="qh-timer-pill"><span class="t-dot"></span><span id="qh-clock">00:00</span></div>'+
        '<button type="button" class="tbtn" id="qh-btn-toggle" onclick="toggleTimer(\\''+q.qid+'\\')" title="Spasi">Jeda</button>'+
        '<button type="button" class="tbtn" onclick="addTime(\\''+q.qid+'\\',15)">+15d</button>'+
        '<select class="tselect" aria-label="Durasi timer" onchange="setCustomTimer(\\''+q.qid+'\\',Number(this.value))">'+tOpts+'</select>'+
        '<button type="button" class="tbtn" id="qh-btn-flag" onclick="toggleFlag(\\''+q.qid+'\\')" title="Tandai ragu (F)">&#9873;</button>'+
        '<button type="button" class="tbtn" onclick="resetQuestion(\\''+q.qid+'\\')" title="Ulang soal (R)">&#8634;</button>'+
      '</div>'+
    '</div>'+
    '<div class="t-bar-track"><div class="t-bar-fill" id="qh-timer-bar" style="width:100%"></div></div>'+
    '<div class="q-card"><div class="q-stem">'+q.stem+'</div>'+(q.prompt?'<div class="q-prompt">'+q.prompt+'</div>':'')+'</div>'+
    '<div class="opts-list">'+optsHtml+'</div>'+
    '<div class="exp-box" id="qh-explain" style="display:none">'+
      '<div class="exp-head">'+
        '<div class="exp-head-l"><span class="verdict" id="qh-verdict"></span><span class="elap" id="qh-elapsed"></span></div>'+
        '<div class="seg-tabs">'+
          '<button type="button" class="seg-btn" id="qh-tab-steps" onclick="setExpTab(\\''+q.qid+'\\',\\'steps\\')">3 Langkah</button>'+
          '<button type="button" class="seg-btn" id="qh-tab-eval" onclick="setExpTab(\\''+q.qid+'\\',\\'eval\\')">Bedah Opsi A–E</button>'+
        '</div>'+
      '</div>'+
      '<div class="concept-line"><b>Inti Konsep:</b> '+q.key_concept+'</div>'+
      '<div class="step-list" id="qh-pane-steps">'+stepsHtml+'</div>'+
      '<div class="eval-list" id="qh-pane-eval" style="display:none">'+evalHtml+'</div>'+
    '</div>'+
    '<div class="action-bar">'+
      '<div class="bar-hint" id="qh-status"></div>'+
      '<div class="bar-btns">'+
        '<button type="button" class="btn-ghost" onclick="prevSlide()">'+q.prevLbl+'</button>'+
        '<button type="button" class="btn-ghost" id="qh-btn-reveal" onclick="revealExplanation(\\''+q.qid+'\\')" title="Pembahasan Mentor (V)">Pembahasan</button>'+
        '<button type="button" class="btn-pri" id="qh-btn-submit" onclick="submitAnswer(\\''+q.qid+'\\')" disabled>Jawab</button>'+
        '<button type="button" class="btn-ok" id="qh-btn-next" style="display:none" onclick="nextSlide()">'+q.nextLbl+'</button>'+
      '</div>'+
    '</div>';

  syncQuizHost(q.qid);
}}

function syncQuizHost(qid) {{
  const st = state[qid], q = QUIZ_BY_ID[qid];
  if (!st || !q || !QUIZ_BY_SLIDE[currentIdx] || QUIZ_BY_SLIDE[currentIdx].qid !== qid) return;
  const host = document.getElementById("slide-quiz-host");
  const showKey = st.submitted || st.revealed;

  host.querySelectorAll(".opt-btn").forEach(btn => {{
    const k = btn.getAttribute("data-opt"), tag = btn.querySelector(".opt-tag");
    btn.classList.remove("selected","is-correct","is-wrong");
    btn.disabled = st.submitted;
    if (showKey) {{
      if (k === q.answer) {{ btn.classList.add("is-correct"); tag.textContent = (k === st.selected) ? "✓ Benar" : "✓ Kunci"; }}
      else if (k === st.selected) {{ btn.classList.add("is-wrong"); tag.textContent = "✗ Pilihanmu"; }}
      else tag.textContent = "";
    }} else {{
      if (k === st.selected) {{ btn.classList.add("selected"); tag.textContent = "Dipilih"; }}
      else tag.textContent = "";
    }}
  }});

  Object.keys(q.options).forEach(k => {{
    const row = document.getElementById("qh-eval-" + k);
    if (row) row.classList.toggle("is-uw", st.selected === k && k !== q.answer);
  }});

  const sub = document.getElementById("qh-btn-submit"), nxt = document.getElementById("qh-btn-next");
  const rev = document.getElementById("qh-btn-reveal"), exp = document.getElementById("qh-explain");
  const ver = document.getElementById("qh-verdict"), elap = document.getElementById("qh-elapsed");
  const stat = document.getElementById("qh-status");

  sub.style.display = st.submitted ? "none" : "inline-block";
  sub.disabled = !st.selected;
  sub.textContent = st.selected ? ("Jawab (" + st.selected + ")") : "Jawab";
  rev.style.display = st.submitted ? "none" : "inline-block";
  rev.textContent = st.revealed ? "Tutup Pembahasan" : "Pembahasan";
  nxt.style.display = showKey ? "inline-block" : "none";
  exp.style.display = showKey ? "flex" : "none";
  elap.textContent = fmtClock(st.elapsed);

  const isEval = st.expTab === "eval";
  document.getElementById("qh-tab-steps").classList.toggle("is-active", !isEval);
  document.getElementById("qh-tab-eval").classList.toggle("is-active", isEval);
  document.getElementById("qh-pane-steps").style.display = isEval ? "none" : "flex";
  document.getElementById("qh-pane-eval").style.display = isEval ? "flex" : "none";

  if (showKey) {{
    ver.classList.remove("ok","no");
    if (st.submitted && st.selected === q.answer) {{ ver.classList.add("ok"); ver.innerHTML = "&#10003; Benar! +" + q.stars + " &#11088; &middot; Kunci " + q.answer; }}
    else if (st.submitted) {{ ver.classList.add("no"); ver.innerHTML = "&#10007; Kurang Tepat &middot; Kunci " + q.answer; }}
    else ver.innerHTML = "Mode Pembahasan &middot; Kunci " + q.answer;
  }}

  if (st.submitted) stat.innerHTML = "Tekan <b>Enter</b> untuk lanjut ke slide berikutnya.";
  else if (st.revealed) stat.innerHTML = "Mode pembahasan terbuka. Tekan <b>Enter</b> untuk lanjut.";
  else if (st.selected) stat.innerHTML = "Opsi <b>" + st.selected + "</b> dipilih — klik <b>Jawab</b> atau tekan <b>Enter</b>.";
  else if (st.timedOut) stat.innerHTML = '<b style="color:#0E7490">Waktu habis!</b> Pilih opsi lalu klik <b>Jawab</b>, atau buka <b>Pembahasan</b>.';
  else stat.innerHTML = "Pilih opsi <b>A–E</b>, lalu klik <b>Jawab</b>.";

  renderTimerUI(qid);
}}

function setExpTab(qid, tab) {{ state[qid].expTab = tab; syncQuizHost(qid); }}
function selectOption(qid, opt) {{ const st = state[qid]; if (!st || st.submitted) return; st.selected = opt; syncQuizHost(qid); saveState(); }}
function submitAnswer(qid) {{
  const st = state[qid], q = QUIZ_BY_ID[qid]; if (!st || !st.selected) return;
  st.submitted = true; st.revealed = true; stopActiveTimer();
  playTone(st.selected === q.answer ? "ok" : "no");
  syncQuizHost(qid); updateLiveStarBadge(); saveState();
  const exp = document.getElementById("qh-explain");
  if (exp) setTimeout(() => exp.scrollIntoView({{ behavior: "smooth", block: "nearest" }}), 40);
}}
function revealExplanation(qid) {{
  const st = state[qid]; if (!st || st.submitted) return;
  st.revealed = !st.revealed;
  if (st.revealed) stopActiveTimer(); else if (autoTimer && st.remaining > 0) startTimer(qid);
  syncQuizHost(qid); saveState();
}}

function updateTransitionMiniStats() {{
  let done = 0, stars = 0;
  QUIZ_DATA.forEach(q => {{ if (q.mode !== "mini") return; const st = state[q.qid]; if (st.submitted) {{ done += 1; if (st.selected === q.answer) stars += q.stars; }} }});
  const d = document.getElementById("mini-done-stat"), s = document.getElementById("mini-star-stat");
  if (d) d.textContent = done + " / " + MINI_COUNT;
  if (s) s.innerHTML = stars + " &#11088;";
}}

function updateSummary() {{
  let ok = 0, no = 0, un = 0, stars = 0, tot = 0;
  const sec = {{}};
  SECTIONS_META.forEach(s => {{ sec[s.num] = {{ ok: 0, tot: 0, title: s.title, slideIdx: s.slideIdx }}; }});
  const grid = document.getElementById("summary-grid"), tb = document.getElementById("topic-breakdown");
  if (!grid || !tb) return;
  grid.innerHTML = "";
  QUIZ_DATA.forEach(q => {{
    const st = state[q.qid]; tot += st.elapsed; sec[q.section].tot += 1;
    let cls = "", lbl = "–";
    if (!st.submitted) un += 1;
    else if (st.selected === q.answer) {{ ok += 1; stars += q.stars; sec[q.section].ok += 1; cls = "ok"; lbl = st.selected + " ✓"; }}
    else {{ no += 1; cls = "no"; lbl = st.selected + "→" + q.answer; }}
    if (st.flagged) cls += " flagged";
    const c = document.createElement("button"); c.type = "button"; c.className = "sum-cell " + cls;
    c.innerHTML = "<b>" + q.label + "</b><span>" + lbl + "</span>";
    c.onclick = () => goToSlide(q.slideIdx); grid.appendChild(c);
  }});
  tb.innerHTML = "";
  SECTIONS_META.forEach(s => {{
    const ts = sec[s.num], pct = ts.tot ? Math.round((ts.ok/ts.tot)*100) : 0;
    const card = document.createElement("div"); card.className = "tb-card"; card.onclick = () => goToSlide(s.slideIdx);
    card.innerHTML = '<div class="tb-top"><span>'+s.num+'. '+s.title+'</span><span>'+ts.ok+'/'+ts.tot+'</span></div><div class="tb-bar"><div class="tb-fill" style="width:'+pct+'%"></div></div>';
    tb.appendChild(card);
  }});
  document.getElementById("sum-stars").innerHTML = stars + " / " + TOTAL_STARS + " &#11088;";
  document.getElementById("sum-correct").textContent = ok;
  document.getElementById("sum-wrong").textContent = no;
  document.getElementById("sum-unanswered").textContent = un;
  document.getElementById("sum-score").textContent = Math.round((ok/QUIZ_DATA.length)*100) + "%";
  document.getElementById("sum-time").textContent = fmtClock(tot);
}}

function copyResults() {{
  let ok = 0, stars = 0, tot = 0;
  const lines = ["Rekap Hasil — Penalaran Induktif (Pertemuan 08 | SNBT)", ""];
  QUIZ_DATA.forEach(q => {{
    const st = state[q.qid]; tot += st.elapsed;
    if (st.submitted && st.selected === q.answer) {{ ok += 1; stars += q.stars; }}
    const status = !st.submitted ? "Kosong" : (st.selected === q.answer ? "Benar ("+st.selected+")" : "Salah ("+st.selected+"->"+q.answer+")");
    lines.push(q.label + " [" + q.source + "]: " + status + " | " + fmtClock(st.elapsed));
  }});
  lines.splice(1, 0, "StarChamp: "+stars+"/"+TOTAL_STARS+" ⭐ | Benar: "+ok+"/"+QUIZ_DATA.length+" ("+Math.round((ok/QUIZ_DATA.length)*100)+"%) | Waktu: "+fmtClock(tot));
  navigator.clipboard.writeText(lines.join("\\n")).then(() => showToast("Rekap disalin")).catch(() => showToast("Gagal menyalin"));
}}

function updateCoverStartBtn() {{
  const btn = document.getElementById("btn-start-main"); if (!btn) return;
  const has = lastVisitedIdx > 1 || QUIZ_DATA.some(m => state[m.qid].submitted || state[m.qid].elapsed > 0);
  btn.innerHTML = (has && lastVisitedIdx > 0 && lastVisitedIdx < TOTAL_SLIDES - 1) ? ("Lanjutkan Slide " + (lastVisitedIdx+1) + " &rarr;") : "Mulai Presentasi &rarr;";
}}

function goToSlide(idx, skipHash) {{
  const target = Math.max(0, Math.min(TOTAL_SLIDES - 1, idx));
  stopActiveTimer(); toggleSettings(false);
  document.querySelectorAll(".slide-panel").forEach(el => el.classList.remove("active"));
  currentIdx = target;
  if (target > 0 && target < TOTAL_SLIDES - 1) lastVisitedIdx = target;

  const qObj = QUIZ_BY_SLIDE[target];
  if (qObj) {{
    renderQuizHost(qObj);
    const st = state[qObj.qid];
    if (autoTimer && !st.submitted && !st.revealed) startTimer(qObj.qid);
  }} else {{
    const panel = document.querySelector('.slide-panel[data-slide-idx="'+target+'"]');
    if (panel) {{
      panel.classList.add("active");
      const t = panel.getAttribute("data-type");
      if (t === "cover") updateCoverStartBtn();
      else if (t === "transition") updateTransitionMiniStats();
      else if (t === "summary") updateSummary();
    }}
  }}
  document.getElementById("slide-counter").textContent = (target + 1) + " / " + TOTAL_SLIDES;
  document.getElementById("deck-progress-fill").style.width = ((target / (TOTAL_SLIDES - 1)) * 100) + "%";
  updateLiveStarBadge();
  if (!skipHash) try {{ history.replaceState(null, "", target === 0 ? "#cover" : "#slide=" + target); }} catch (e) {{}}
  saveState();
  window.scrollTo({{ top: 0, behavior: "smooth" }});
}}
function nextSlide() {{ goToSlide(currentIdx + 1); }}
function prevSlide() {{ goToSlide(currentIdx - 1); }}
function startPresentation() {{ goToSlide((lastVisitedIdx > 0 && lastVisitedIdx < TOTAL_SLIDES - 1) ? lastVisitedIdx : 1); }}

function confirmResetAll() {{
  const btn = document.getElementById("btn-reset-all"); if (!btn) return;
  if (!btn.classList.contains("armed")) {{
    btn.classList.add("armed"); btn.textContent = "Klik Lagi untuk Reset";
    clearTimeout(resetArmedTimer);
    resetArmedTimer = setTimeout(() => {{ btn.classList.remove("armed"); btn.textContent = "Reset"; }}, 3000);
    return;
  }}
  clearTimeout(resetArmedTimer); btn.classList.remove("armed"); btn.textContent = "Reset";
  stopActiveTimer(); initDefaultState(); lastVisitedIdx = 0; updateLiveStarBadge();
  try {{ localStorage.removeItem(STORAGE_KEY); }} catch (e) {{}}
  showToast("Progres direset"); goToSlide(1);
}}

function syncSettingsUI() {{
  const s = document.getElementById("st-sound"), a = document.getElementById("st-auto"), t = document.getElementById("st-tv");
  if (s) {{ s.textContent = soundEnabled ? "ON" : "OFF"; s.classList.toggle("on", soundEnabled); }}
  if (a) {{ a.textContent = autoTimer ? "ON" : "OFF"; a.classList.toggle("on", autoTimer); }}
  if (t) {{ t.textContent = tvMode ? "ON" : "OFF"; t.classList.toggle("on", tvMode); }}
  document.body.classList.toggle("tv-mode", tvMode);
}}
function toggleSound() {{ soundEnabled = !soundEnabled; syncSettingsUI(); saveState(); }}
function toggleAutoTimer() {{
  autoTimer = !autoTimer; syncSettingsUI();
  const qObj = QUIZ_BY_SLIDE[currentIdx];
  if (qObj) {{ const st = state[qObj.qid]; if (autoTimer && !st.submitted && !st.revealed) startTimer(qObj.qid); else {{ stopActiveTimer(); renderTimerUI(qObj.qid); }} }}
  saveState();
}}
function toggleTvMode() {{ tvMode = !tvMode; syncSettingsUI(); saveState(); }}
function toggleFullscreen() {{ toggleSettings(false); if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(()=>{{}}); else document.exitFullscreen().catch(()=>{{}}); }}
function toggleHelpModal(open) {{ toggleSettings(false); document.getElementById("help-backdrop").classList.toggle("open", open); }}

function setDrawerFilter(v) {{ drawerFilter = v; document.querySelectorAll(".fbtn").forEach(b => b.classList.toggle("active", b.getAttribute("data-filter") === v)); renderDrawerList(); }}
function onDrawerSearch(v) {{ drawerQuery = (v || "").trim().toLowerCase(); renderDrawerList(); }}
function toggleDrawer(open) {{
  const bd = document.getElementById("drawer-backdrop");
  if (open) {{ renderDrawerList(); bd.classList.add("open"); const c = bd.querySelector(".dr-item.cur"); if (c) setTimeout(() => c.scrollIntoView({{ block: "center" }}), 30); }}
  else bd.classList.remove("open");
}}
function renderDrawerList() {{
  const box = document.getElementById("drawer-list"); box.innerHTML = "";
  let lastGrp = null;
  NAV_ITEMS.forEach(item => {{
    const st = item.qid ? state[item.qid] : null, m = item.qid ? QUIZ_BY_ID[item.qid] : null;
    if (drawerFilter === "Materi" && item.kind !== "materi") return;
    if (drawerFilter === "Mini" && item.kind !== "mini") return;
    if (drawerFilter === "Bank" && item.kind !== "bank") return;
    if (drawerFilter === "Flagged" && !(st && st.flagged)) return;
    if (drawerQuery && !(item.title + " " + item.sub + " " + item.group + " " + (item.idx+1)).toLowerCase().includes(drawerQuery)) return;
    if (item.group !== lastGrp) {{ lastGrp = item.group; const h = document.createElement("div"); h.className = "dr-grp"; h.textContent = item.group; box.appendChild(h); }}
    let bCls = "mat", bTxt = "#" + (item.idx + 1);
    if (m && st) {{
      bCls = ""; bTxt = fmtClock(st.duration);
      if (st.submitted) {{ bCls = st.selected === m.answer ? "ok" : "no"; bTxt = st.selected === m.answer ? "✓" : (st.selected+"→"+m.answer); }}
      else if (st.selected) bTxt = st.selected;
    }}
    const btn = document.createElement("button"); btn.type = "button";
    btn.className = "dr-item" + (item.idx === currentIdx ? " cur" : "");
    btn.innerHTML = '<div><div class="dr-t">'+item.title+((st&&st.flagged)?" &#9873;":"")+'</div><div class="dr-s">'+item.sub+'</div></div><span class="dr-b '+bCls+'">'+bTxt+'</span>';
    btn.onclick = () => {{ toggleDrawer(false); goToSlide(item.idx); }};
    box.appendChild(btn);
  }});
  if (!box.children.length) box.innerHTML = '<div style="padding:18px;text-align:center;color:#64748B;font-size:13px">Tidak ada slide yang cocok.</div>';
}}

document.addEventListener("keydown", e => {{
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA" || e.target.tagName === "SELECT") return;
  if (e.key === "Escape") {{ toggleDrawer(false); toggleHelpModal(false); toggleSettings(false); return; }}
  if (e.key === "?") {{ e.preventDefault(); toggleHelpModal(!document.getElementById("help-backdrop").classList.contains("open")); return; }}
  if (e.key === "ArrowRight") {{ e.preventDefault(); nextSlide(); return; }}
  if (e.key === "ArrowLeft") {{ e.preventDefault(); prevSlide(); return; }}
  const qObj = QUIZ_BY_SLIDE[currentIdx];
  if (e.key === "Enter") {{
    if (currentIdx === 0) {{ e.preventDefault(); startPresentation(); }}
    else if (qObj) {{
      e.preventDefault(); const st = state[qObj.qid];
      if (!st.submitted && st.selected) submitAnswer(qObj.qid);
      else if (st.submitted || st.revealed) nextSlide();
    }} else if (currentIdx < TOTAL_SLIDES - 1) {{ e.preventDefault(); nextSlide(); }}
    return;
  }}
  if (!qObj) return;
  const k = e.key.toLowerCase();
  if (e.key === " ") {{ e.preventDefault(); toggleTimer(qObj.qid); }}
  else if (k === "r") resetQuestion(qObj.qid);
  else if (k === "f") toggleFlag(qObj.qid);
  else if (k === "v") revealExplanation(qObj.qid);
  else {{
    const map = {{"1":"A","2":"B","3":"C","4":"D","5":"E","a":"A","b":"B","c":"C","d":"D","e":"E"}};
    if (map[k] && qObj.options[map[k]]) selectOption(qObj.qid, map[k]);
  }}
}});

let tX = 0, tY = 0;
document.addEventListener("touchstart", e => {{ if (e.touches.length === 1) {{ tX = e.touches[0].clientX; tY = e.touches[0].clientY; }} }}, {{ passive: true }});
document.addEventListener("touchend", e => {{
  if (e.changedTouches.length !== 1) return;
  const dx = e.changedTouches[0].clientX - tX, dy = e.changedTouches[0].clientY - tY;
  if (Math.abs(dx) > 65 && Math.abs(dx) > Math.abs(dy) * 1.6) {{ if (dx < 0) nextSlide(); else prevSlide(); }}
}}, {{ passive: true }});

document.addEventListener("visibilitychange", () => {{ if (document.hidden && activeTimerQid) {{ stopActiveTimer(); saveState(); }} }});
window.addEventListener("pagehide", saveState);
window.addEventListener("hashchange", () => {{
  const h = location.hash;
  if (h === "#cover") goToSlide(0, true);
  else if (h.startsWith("#slide=")) {{ const n = Number(h.slice(7)); if (!Number.isNaN(n) && n >= 0 && n < TOTAL_SLIDES && n !== currentIdx) goToSlide(n, true); }}
}});

(function boot() {{
  document.querySelectorAll(".rg-logo").forEach(img => {{ img.src = LOGO_URI; }});
  loadState();
  const h = location.hash;
  if (h && h.startsWith("#slide=")) {{ const n = Number(h.slice(7)); if (!Number.isNaN(n) && n >= 0 && n < TOTAL_SLIDES) currentIdx = n; }}
  syncSettingsUI();
  goToSlide(currentIdx, true);
}})();
"""

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Slide Presentasi Interaktif Penalaran Induktif (Pertemuan 08 | XII SMA | SNBT) — Brain Academy by Ruangguru">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%2300A8B5'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Segoe UI,Arial,sans-serif' font-size='28' font-weight='800' fill='%23ffffff'%3ERG%3C/text%3E%3C/svg%3E">
  <title>{DECK_META["topic"]} &middot; {DECK_META["brand"]}</title>
  <style>{css}</style>
</head>
<body>
  <div class="app-shell">
    <header class="topbar">
      <div class="tb-left">
        <a class="icon-btn" href="../../index.html" title="Kembali ke Beranda">&#8962; Beranda</a>
        <img class="tb-logo rg-logo" alt="Ruangguru" onclick="goToSlide(0)" title="Cover">
        <span class="tb-title">{DECK_META["topic"]} &middot; {DECK_META["code"]}</span>
      </div>
      <div class="tb-right">
        <button type="button" class="star-pill" id="star-live-pill" onclick="goToSlide({summary_idx})" title="Ringkasan &amp; Skor">&#11088; 0 / {DECK_META["total_stars"]}</button>
        <button type="button" class="count-btn" id="slide-counter" onclick="toggleDrawer(true)" title="Daftar Slide">1 / {total_slides}</button>
        <button type="button" class="icon-btn sq" aria-label="Sebelumnya" onclick="prevSlide()">&larr;</button>
        <button type="button" class="icon-btn sq" aria-label="Berikutnya" onclick="nextSlide()">&rarr;</button>
        <div class="set-wrap">
          <button type="button" class="icon-btn sq" onclick="toggleSettings()" aria-label="Pengaturan" title="Pengaturan &amp; Pintasan">&#9881;</button>
          <div class="set-pop" id="set-pop">
            <button type="button" class="set-row" onclick="toggleAutoTimer()"><span>Auto-Timer</span><span class="set-state on" id="st-auto">ON</span></button>
            <button type="button" class="set-row" onclick="toggleSound()"><span>Efek Suara</span><span class="set-state on" id="st-sound">ON</span></button>
            <button type="button" class="set-row" onclick="toggleTvMode()"><span>Mode Teks TV Besar</span><span class="set-state" id="st-tv">OFF</span></button>
            <div class="set-sep"></div>
            <button type="button" class="set-row" onclick="goToSlide(1)"><span>Peta 6 Materi</span><span class="set-state">#2</span></button>
            <button type="button" class="set-row" onclick="toggleFullscreen()"><span>Layar Penuh</span><span class="set-state">F11</span></button>
            <button type="button" class="set-row" onclick="toggleHelpModal(true)"><span>Pintasan Keyboard</span><span class="set-state">?</span></button>
          </div>
        </div>
      </div>
    </header>
    <div class="progress-track"><div class="progress-fill" id="deck-progress-fill"></div></div>
    <main class="stage">
      {"".join(static_slides)}
      <section class="slide-panel quiz-panel" id="slide-quiz-host" data-type="quiz"></section>
    </main>
  </div>

  <div class="backdrop drawer-bd" id="drawer-backdrop" onclick="if(event.target===this) toggleDrawer(false)">
    <aside class="drawer" role="dialog" aria-label="Navigasi Slide">
      <div class="dr-head">
        <h3>Navigasi ({total_slides} Slide)</h3>
        <button type="button" class="icon-btn" onclick="toggleDrawer(false)">Tutup</button>
      </div>
      <input type="search" class="dr-search" placeholder="Cari topik atau nomor slide..." oninput="onDrawerSearch(this.value)" aria-label="Cari slide">
      <div class="dr-filters">
        <button type="button" class="fbtn active" data-filter="All" onclick="setDrawerFilter('All')">Semua</button>
        <button type="button" class="fbtn" data-filter="Materi" onclick="setDrawerFilter('Materi')">Materi ({mat_count})</button>
        <button type="button" class="fbtn" data-filter="Mini" onclick="setDrawerFilter('Mini')">Mini Kuis ({mini_count})</button>
        <button type="button" class="fbtn" data-filter="Bank" onclick="setDrawerFilter('Bank')">Bank Soal ({total_bank})</button>
        <button type="button" class="fbtn" data-filter="Flagged" onclick="setDrawerFilter('Flagged')">&#9873; Ragu</button>
      </div>
      <div class="dr-list" id="drawer-list"></div>
    </aside>
  </div>

  <div class="backdrop modal-bd" id="help-backdrop" onclick="if(event.target===this) toggleHelpModal(false)">
    <div class="modal-card" role="dialog" aria-label="Pintasan Keyboard">
      <div class="dr-head">
        <h3>Pintasan Keyboard</h3>
        <button type="button" class="icon-btn" onclick="toggleHelpModal(false)">Tutup</button>
      </div>
      <div class="kbd-grid">
        <div class="kbd-row"><span>Pindah Slide</span><span class="kbd-k">&larr; / &rarr;</span></div>
        <div class="kbd-row"><span>Pilih Opsi</span><span class="kbd-k">A–E</span></div>
        <div class="kbd-row"><span>Jawab / Lanjut</span><span class="kbd-k">Enter</span></div>
        <div class="kbd-row"><span>Jeda Timer</span><span class="kbd-k">Spasi</span></div>
        <div class="kbd-row"><span>Pembahasan</span><span class="kbd-k">V</span></div>
        <div class="kbd-row"><span>Ulang Soal</span><span class="kbd-k">R</span></div>
        <div class="kbd-row"><span>Tandai Ragu</span><span class="kbd-k">F</span></div>
        <div class="kbd-row"><span>Tutup / Bantuan</span><span class="kbd-k">Esc / ?</span></div>
      </div>
    </div>
  </div>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script>{js}</script>
</body>
</html>"""


def main():
    html_str = build_interactive_html()
    out_dir = ROOT / "Materi" / "02 - Penalaran Induktif (Pertemuan 08)"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "Slide Interaktif - Penalaran Induktif (P08).html"
    out_path.write_text(html_str, encoding="utf-8")
    print(f"Generated {out_path.relative_to(ROOT)} ({len(html_str):,} bytes)")


if __name__ == "__main__":
    main()
