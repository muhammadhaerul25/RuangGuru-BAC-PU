# -*- coding: utf-8 -*-
"""Generator Presentasi Slide Interaktif HTML Mandiri (Optimized Data-Driven Engine)
Topik: Penalaran Deduktif — Pertemuan ke-07 (XII SMA | SNBT | Brain Academy by Ruangguru).

Arsitektur Optimal:
- 18 Slide Statis (Cover, Tujuan Pembelajaran, 13 Slide Materi, 2 Transisi, Ringkasan)
- 1 Reusable Quiz Host (#slide-quiz-host) yang me-render 35 soal (14 Mini Kuis + 21 Bank Soal)
  secara dinamis dari payload JSON QUIZ_DATA -> memangkas ukuran file ~70% & node DOM ~85%.
- Logo Ruangguru Base64 ditanam 1x (zero duplikasi).
- Timer anti-drift berbasis wall-clock, singleton WebAudio, shortcut aman modifier,
  pencarian drawer, simulator tabel kebenaran interaktif, swipe sentuh, & modal pintasan (?).
"""
import json
import pathlib
import re
import sys

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from penalaran_deduktif.content_materi import DECK_META, SECTIONS, logo_data_uri
from penalaran_deduktif.content_soal import BANK_KUIS1_IDS, BANK_KUIS2_IDS, QUESTIONS

ROOT = _SRC_DIR.parent.parent


def _minify_css(css: str) -> str:
    """Ringkas whitespace & komentar CSS agar ringan tanpa mengubah makna aturan."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{}:;,>~])\s*", r"\1", css)
    return css.replace(";}", "}").strip()


def _build_cover_slide(section_first_idx: dict, bank_start_idx: int) -> str:
    topic_chips = "".join(
        f'<button type="button" class="cover-topic-chip" onclick="goToSlide({section_first_idx[s["num"]]})">'
        f'<span class="ctc-num">{s["num"]}</span><span class="ctc-txt">{s["short_title"]}</span></button>'
        for s in SECTIONS
    )
    return f'''<section class="slide-panel active cover-panel" id="slide-cover" data-slide-idx="0" data-type="cover">
  <div class="cover-card">
    <div class="cover-top-strip"></div>
    <div class="cover-inner">
      <div class="cover-brand-row">
        <img class="cover-logo rg-logo" alt="Ruangguru">
        <span class="cover-brand-sep"></span>
        <span class="cover-brand-tag">BRAIN ACADEMY &middot; PENALARAN UMUM</span>
      </div>
      <div class="cover-pill">{DECK_META["badge"]}</div>
      <h1 class="cover-h1">{DECK_META["topic"]}</h1>
      <div class="cover-sub">{DECK_META["title"]}</div>
      <p class="cover-desc">Presentasi materi konsep demi konsep yang langsung diselingi <b>Mini Kuis bertimer</b>, dilanjutkan <b>Bank Soal Interaktif</b> lengkap dengan pembahasan.</p>
      <div class="cover-topics-wrap">
        <div class="cover-topics-lbl">7 MATERI YANG DIBAHAS HARI INI</div>
        <div class="cover-topics-grid">{topic_chips}</div>
      </div>
      <div class="cover-meta-row">
        <div class="cover-chip"><b>7</b> Bagian Materi</div>
        <div class="cover-chip"><b>14</b> Mini Kuis Konsep</div>
        <div class="cover-chip"><b>21</b> Bank Soal Latihan</div>
        <div class="cover-chip star"><b>&#11088; {DECK_META["total_stars"]}</b> Target StarChamp</div>
      </div>
      <div class="cover-actions">
        <button type="button" class="btn-start" id="btn-start-main" onclick="startPresentation()">Mulai Presentasi &rarr;</button>
        <button type="button" class="btn-outline" onclick="goToSlide({bank_start_idx})">Langsung ke Bank Soal</button>
        <button type="button" class="btn-outline" onclick="toggleDrawer(true)">Daftar Slide</button>
      </div>
      <div class="cover-hint">Pintasan: <b>&larr;/&rarr;</b> pindah slide &middot; <b>A–E</b> pilih opsi &middot; <b>Enter</b> jawab/lanjut &middot; <b>Spasi</b> jeda timer &middot; <b>V</b> pembahasan &middot; <b>?</b> bantuan</div>
    </div>
  </div>
</section>'''


def _build_objectives_slide(section_first_idx: dict, bank_start_idx: int) -> str:
    cards = "".join(
        f'<button type="button" class="obj-topic-card acc-{s["accent"]}" onclick="goToSlide({section_first_idx[s["num"]]})">'
        f'<div class="otc-head"><span class="otc-num">0{s["num"]}</span><span class="otc-mq">+{len(s["mini_quiz_ids"])} Mini Kuis</span></div>'
        f'<div class="otc-title">{s["short_title"]}</div><div class="otc-desc">{s["summary"]}</div></button>'
        for s in SECTIONS
    )
    return f'''<section class="slide-panel obj-panel" id="slide-objectives" data-slide-idx="1" data-type="objectives">
  <div class="obj-head">
    <div>
      <span class="badge badge-teal">APA YANG KITA PELAJARI HARI INI?</span>
      <h2 class="obj-h2">Tujuan Pembelajaran &amp; Peta Materi</h2>
    </div>
    <div class="obj-prereq"><span class="prereq-lbl">Materi Prasyarat</span><b>{DECK_META["prereq"]}</b></div>
  </div>
  <div class="obj-goal-grid">
    <div class="goal-card">
      <div class="goal-kicker">&#127919; TUJUAN PEMBELAJARAN HARI INI</div>
      <p class="goal-text">{DECK_META["learning_objective"]}</p>
    </div>
    <div class="starchamp-card">
      <div class="goal-kicker">&#11088; TARGET STARCHAMP ({DECK_META["total_stars"]} BINTANG)</div>
      <div class="sc-rows">
        <div class="sc-row"><span>Kuis 1 (Soal 1–25)</span><b>25 &#11088;</b> <small>(1 &#11088;/soal)</small></div>
        <div class="sc-row"><span>Kuis 2 (Soal 1–10)</span><b>20 &#11088;</b> <small>(2 &#11088;/soal)</small></div>
      </div>
    </div>
  </div>
  <div class="obj-section-lbl">PETA 7 MATERI INTI <small>(Klik kartu mana saja untuk langsung melompat ke materinya)</small></div>
  <div class="obj-topics-grid">
    {cards}
    <button type="button" class="obj-topic-card acc-bank" onclick="goToSlide({bank_start_idx})">
      <div class="otc-head"><span class="otc-num bank">08</span><span class="otc-mq bank">21 Soal Interaktif</span></div>
      <div class="otc-title">Bank Soal &amp; Pembahasan</div>
      <div class="otc-desc">Latihan terpadu sisa Kuis 1 (14 soal) &amp; Kuis 2 Tantangan SNBT (7 soal) dengan timer adaptif.</div>
    </button>
  </div>
  <div class="obj-flow-strip">
    <div class="ofs-item"><span class="ofs-step">1</span> <b>Pahami Konsep</b> (1–2 slide ringkas + highlight penting)</div>
    <div class="ofs-sep">&rarr;</div>
    <div class="ofs-item"><span class="ofs-step">2</span> <b>Uji Cepat Mini Kuis</b> (2 soal bertimer tiap bagian)</div>
    <div class="ofs-sep">&rarr;</div>
    <div class="ofs-item"><span class="ofs-step">3</span> <b>Tuntaskan Bank Soal</b> (latihan &amp; pembahasan penuh)</div>
  </div>
  <div class="slide-action-bar">
    <div class="sel-status">Siap mulai dari <b>Bagian 1: Fondasi Dasar (Pernyataan &amp; Negasi)</b>?</div>
    <div class="action-btns">
      <button type="button" class="btn-secondary" onclick="prevSlide()">&larr; Cover</button>
      <button type="button" class="btn-primary" onclick="nextSlide()">Mulai Bagian 1 &rarr;</button>
    </div>
  </div>
</section>'''


def _build_material_slide(sec: dict, slide_obj: dict, slide_idx: int, sub_idx: int, total_sub: int, next_lbl: str, section_first_idx: dict) -> str:
    sec_num = sec["num"]
    progress_dots = "".join(
        f'<button type="button" class="sec-dot {"active" if s["num"] == sec_num else ("done" if s["num"] < sec_num else "")}" '
        f'title="Bagian {s["num"]}: {s["short_title"]}" aria-label="Ke Bagian {s["num"]}: {s["short_title"]}" '
        f'onclick="goToSlide({section_first_idx[s["num"]]})"></button>'
        for s in SECTIONS
    )
    sub_tag = f"Slide {sub_idx + 1} dari {total_sub}" if total_sub > 1 else "Ringkasan Konsep"
    return f'''<section class="slide-panel mat-panel" id="slide-mat-{sec_num}-{sub_idx+1}" data-slide-idx="{slide_idx}" data-type="material" data-sec="{sec_num}">
  <div class="mat-top-bar">
    <div class="meta-pills">
      <span class="badge badge-teal">{slide_obj["sub_badge"]}</span>
      <span class="badge badge-soft">{sub_tag}</span>
      <span class="cat-label">{sec["title"]}</span>
    </div>
    <div class="sec-dots" role="navigation" aria-label="Navigasi 7 Bagian Materi">{progress_dots}</div>
  </div>
  <div class="mat-hero">
    <h2 class="mat-h2">{slide_obj["title"]}</h2>
    <p class="mat-lead">{slide_obj["lead"]}</p>
  </div>
  <div class="mat-body">{slide_obj["body_html"]}</div>
  <div class="slide-action-bar">
    <div class="sel-status">Bagian <b>{sec_num} / 7</b> &middot; Klik titik progres kanan atas untuk lompat antar bagian.</div>
    <div class="action-btns">
      <button type="button" class="btn-secondary" onclick="prevSlide()">&larr; Sebelumnya</button>
      <button type="button" class="btn-primary" onclick="nextSlide()">{next_lbl}</button>
    </div>
  </div>
</section>'''


def _build_transition_slide(
    slide_idx: int, slide_id: str, badge: str, title: str, sub: str,
    chips: list[str], accent: str, prev_lbl: str, next_lbl: str, show_mini_stats: bool = False,
) -> str:
    chips_html = "".join(f'<div class="trans-chip">{c}</div>' for c in chips)
    mini_stats_html = (
        '<div class="trans-live-box" id="trans-mini-stats">'
        '<span>Progres Mini Kuis: <b id="mini-done-stat">0 / 14</b> terjawab</span>'
        '<span>&middot;</span><span>Bintang sementara: <b id="mini-star-stat">0 &#11088;</b></span></div>'
        if show_mini_stats else ""
    )
    return f'''<section class="slide-panel trans-panel" id="{slide_id}" data-slide-idx="{slide_idx}" data-type="transition">
  <div class="trans-card acc-{accent}">
    <span class="badge badge-{accent}">{badge}</span>
    <h2 class="trans-h1">{title}</h2>
    <p class="trans-sub">{sub}</p>
    {mini_stats_html}
    <div class="trans-chips">{chips_html}</div>
    <div class="trans-actions">
      <button type="button" class="btn-secondary" onclick="prevSlide()">{prev_lbl}</button>
      <button type="button" class="btn-start" onclick="nextSlide()">{next_lbl}</button>
    </div>
  </div>
</section>'''


def _build_summary_slide(slide_idx: int) -> str:
    return f'''<section class="slide-panel" id="slide-summary" data-slide-idx="{slide_idx}" data-type="summary">
  <div class="summary-card">
    <span class="badge badge-teal" style="margin-bottom:8px">EVALUASI &amp; REKAP STARCHAMP</span>
    <h2 class="summary-title">Ringkasan Belajar Penalaran Deduktif</h2>
    <p class="summary-sub">{DECK_META["badge"]} &middot; {DECK_META["title"]}</p>
    <div class="summary-stats">
      <div class="stat-box star"><div class="stat-num" id="sum-stars">0 / {DECK_META["total_stars"]} &#11088;</div><div class="stat-lbl">Bintang StarChamp</div></div>
      <div class="stat-box ok"><div class="stat-num" id="sum-correct">0</div><div class="stat-lbl">Jawaban Benar</div></div>
      <div class="stat-box no"><div class="stat-num" id="sum-wrong">0</div><div class="stat-lbl">Kurang Tepat</div></div>
      <div class="stat-box mut"><div class="stat-num" id="sum-unanswered">{DECK_META["total_questions"]}</div><div class="stat-lbl">Belum Dijawab</div></div>
      <div class="stat-box teal"><div class="stat-num" id="sum-score">0%</div><div class="stat-lbl">Akurasi (<span id="sum-time">00:00</span>)</div></div>
    </div>
    <div class="sum-section-lbl">PENGUASAAN PER 7 TOPIK MATERI <small>(Klik topik untuk mengulang materinya)</small></div>
    <div class="topic-breakdown" id="topic-breakdown"></div>
    <div class="sum-section-lbl">PETA 35 SOAL INTERAKTIF <small>(Klik untuk meninjau soal &amp; pembahasan)</small></div>
    <div class="summary-grid" id="summary-grid"></div>
    <div class="summary-actions">
      <button type="button" class="btn-secondary" onclick="goToSlide(0)">&larr; Kembali ke Cover</button>
      <button type="button" class="btn-secondary" onclick="copyResults()">Salin Rekap Hasil</button>
      <button type="button" class="btn-danger-outline" id="btn-reset-all" onclick="confirmResetAll()">Ulangi Semua Soal</button>
    </div>
  </div>
</section>'''


def build_interactive_html() -> str:
    logo_uri = logo_data_uri()

    # Hitung indeks slide persis (total 53 slide)
    section_first_idx = {}
    cur = 2
    for sec in SECTIONS:
        section_first_idx[sec["num"]] = cur
        cur += len(sec["slides"]) + len(sec["mini_quiz_ids"])
    bank_trans1_idx = cur
    bank_k1_start = bank_trans1_idx + 1
    bank_trans2_idx = bank_k1_start + len(BANK_KUIS1_IDS)
    bank_k2_start = bank_trans2_idx + 1
    summary_idx = bank_k2_start + len(BANK_KUIS2_IDS)
    total_slides = summary_idx + 1

    static_slides = []
    nav_items = []
    quiz_data = []

    # Slide 0 & 1
    static_slides.append(_build_cover_slide(section_first_idx, bank_trans1_idx))
    nav_items.append({"idx": 0, "group": "Pembuka", "kind": "info", "title": "Cover Presentasi", "sub": "Penalaran Deduktif · P07"})

    static_slides.append(_build_objectives_slide(section_first_idx, bank_trans1_idx))
    nav_items.append({"idx": 1, "group": "Pembuka", "kind": "info", "title": "Tujuan Pembelajaran & Peta Materi", "sub": "Apa yang kita pelajari hari ini"})

    # Slides 2..28: 7 Bagian Materi + 14 Mini Kuis
    idx = 2
    for s_pos, sec in enumerate(SECTIONS):
        s_num = sec["num"]
        grp = f"Bagian {s_num} · {sec['short_title']}"
        n_mat = len(sec["slides"])
        for m_i, sl in enumerate(sec["slides"]):
            next_lbl = "Lanjut Poin Berikutnya &rarr;" if m_i < n_mat - 1 else f"Uji Cepat: Mini Kuis {s_num}.1 &rarr;"
            static_slides.append(_build_material_slide(sec, sl, idx, m_i, n_mat, next_lbl, section_first_idx))
            nav_items.append({"idx": idx, "group": grp, "kind": "materi", "title": sl["title"], "sub": sl["sub_badge"]})
            idx += 1

        n_mq = len(sec["mini_quiz_ids"])
        for q_i, qid in enumerate(sec["mini_quiz_ids"]):
            q = QUESTIONS[qid]
            prev_lbl = "← Kembali ke Materi" if q_i == 0 else f"← Mini Kuis {s_num}.{q_i}"
            if q_i < n_mq - 1:
                next_lbl = f"Mini Kuis {s_num}.{q_i+2} →"
            elif s_pos < len(SECTIONS) - 1:
                nxt = SECTIONS[s_pos + 1]
                next_lbl = f"Lanjut Bagian {nxt['num']}: {nxt['short_title']} →"
            else:
                next_lbl = "Masuk Sesi Bank Soal →"

            badge_text = f"MINI KUIS {s_num}.{q_i+1}"
            sub_badge = f"{q['source_quiz']} No. {q['source_num']}"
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

    # Slide 29: Checkpoint Transisi ke Bank Soal
    assert idx == bank_trans1_idx
    static_slides.append(_build_transition_slide(
        idx, "slide-trans-bank1", "CHECKPOINT · 7 MATERI TUNTAS",
        "Saatnya Uji Kemampuan di Bank Soal Interaktif!",
        "Seluruh 7 konsep dasar Penalaran Deduktif sudah kita bahas. Sekarang kita kerjakan 21 soal sisa dari Bank Aktivitas Siswa (Kuis 1 &amp; Kuis 2) lengkap dengan timer adaptif dan pembahasan.",
        ["<b>14 Soal</b> Bank Kuis 1 (1 &#11088;/soal)", "<b>7 Soal</b> Bank Kuis 2 Tantangan (2 &#11088;/soal)", "<b>Timer Adaptif</b> 30 detik – 1m 30d", "<b>Interaktif</b> Pilih Jawaban &amp; Pembahasan Lengkap"],
        "teal", "&larr; Mini Kuis 7.2", "Mulai Bank Soal Kuis 1 &rarr;", show_mini_stats=True,
    ))
    nav_items.append({"idx": idx, "group": "Bank Soal · Kuis 1", "kind": "trans", "title": "Pembuka Bank Soal Interaktif", "sub": "21 Soal Sisa (Kuis 1 & Kuis 2)"})
    idx += 1

    # Slides 30..43: Bank Soal Kuis 1 (14 Soal)
    total_bank = len(BANK_KUIS1_IDS) + len(BANK_KUIS2_IDS)
    for b_i, qid in enumerate(BANK_KUIS1_IDS):
        q = QUESTIONS[qid]
        badge_text = f"BANK SOAL {b_i+1:02d} / {total_bank}"
        sub_badge = f"{q['source_quiz']} No. {q['source_num']}"
        prev_lbl = "← Checkpoint" if b_i == 0 else f"← Bank Soal {b_i:02d}"
        next_lbl = "Naik Level ke Kuis 2 →" if b_i == len(BANK_KUIS1_IDS) - 1 else f"Bank Soal {b_i+2:02d} →"
        nav_items.append({"idx": idx, "group": "Bank Soal · Kuis 1", "kind": "bank", "qid": qid, "title": f"Bank {b_i+1:02d} · {sub_badge}", "sub": q["category"]})
        quiz_data.append({
            "qid": qid, "slideIdx": idx, "mode": "bank1", "label": f"K1 #{q['source_num']:02d}",
            "badge": badge_text, "source": sub_badge, "section": q["section"], "stars": q["stars"],
            "difficulty": q["difficulty"], "duration": q["duration_sec"], "category": q["category"],
            "stem": q["stem"], "prompt": q.get("prompt", ""), "options": q["options"], "answer": q["answer"],
            "key_concept": q["key_concept"], "steps": q["steps"], "option_analysis": q["option_analysis"],
            "prevLbl": prev_lbl, "nextLbl": next_lbl,
        })
        idx += 1

    # Slide 44: Transisi Kuis 2
    assert idx == bank_trans2_idx
    static_slides.append(_build_transition_slide(
        idx, "slide-trans-bank2", "NAIK LEVEL · TANTANGAN SNBT",
        "Masuk Zona Kuis 2: Penalaran Deduktif Lanjutan!",
        "Setiap soal di Kuis 2 bernilai <b>2 &#11088; StarChamp</b>. Fokus pada rantai silogisme berantai, Modus Tollens, kontrapositif kuantor, dan jebakan korelasi!",
        ["<b>7 Soal</b> Tantangan Kuis 2", "<b>2 &#11088;</b> per soal benar", "<b>Timer</b> 60 detik – 1m 30d"],
        "amber", "&larr; Bank Soal 14", "Mulai Tantangan Kuis 2 &rarr;",
    ))
    nav_items.append({"idx": idx, "group": "Bank Soal · Kuis 2 (2 ⭐)", "kind": "trans", "title": "Naik Level: Tantangan Kuis 2", "sub": "7 Soal Tantangan · 2 ⭐/soal"})
    idx += 1

    # Slides 45..51: Bank Soal Kuis 2 (7 Soal)
    offset = len(BANK_KUIS1_IDS)
    for b_i, qid in enumerate(BANK_KUIS2_IDS):
        q = QUESTIONS[qid]
        global_b = offset + b_i + 1
        badge_text = f"BANK SOAL {global_b:02d} / {total_bank}"
        sub_badge = f"{q['source_quiz']} No. {q['source_num']}"
        prev_lbl = "← Transisi Kuis 2" if b_i == 0 else f"← Bank Soal {global_b-1:02d}"
        next_lbl = "Lihat Ringkasan & Skor ⭐ →" if b_i == len(BANK_KUIS2_IDS) - 1 else f"Bank Soal {global_b+1:02d} →"
        nav_items.append({"idx": idx, "group": "Bank Soal · Kuis 2 (2 ⭐)", "kind": "bank", "qid": qid, "title": f"Bank {global_b:02d} · {sub_badge}", "sub": q["category"]})
        quiz_data.append({
            "qid": qid, "slideIdx": idx, "mode": "bank2", "label": f"K2 #{q['source_num']:02d}",
            "badge": badge_text, "source": sub_badge, "section": q["section"], "stars": q["stars"],
            "difficulty": q["difficulty"], "duration": q["duration_sec"], "category": q["category"],
            "stem": q["stem"], "prompt": q.get("prompt", ""), "options": q["options"], "answer": q["answer"],
            "key_concept": q["key_concept"], "steps": q["steps"], "option_analysis": q["option_analysis"],
            "prevLbl": prev_lbl, "nextLbl": next_lbl,
        })
        idx += 1

    # Slide 52: Summary
    assert idx == summary_idx
    static_slides.append(_build_summary_slide(summary_idx))
    nav_items.append({"idx": summary_idx, "group": "Penutup", "kind": "info", "title": "Ringkasan Skor & Analitik", "sub": "StarChamp & Evaluasi 7 Topik"})

    sections_meta_json = json.dumps(
        [{"num": s["num"], "title": s["short_title"], "slideIdx": section_first_idx[s["num"]]} for s in SECTIONS],
        ensure_ascii=False, separators=(",", ":"),
    )
    quiz_data_json = json.dumps(quiz_data, ensure_ascii=False, separators=(",", ":"))
    nav_items_json = json.dumps(nav_items, ensure_ascii=False, separators=(",", ":"))

    raw_css = """
:root {
  --bg: #FFFFFF; --surface: #F8FAFC; --surface-2: #F1F5F9;
  --ink: #0F172A; --ink-2: #334155; --muted: #64748B;
  --line: #E2E8F0; --line-soft: #F1F5F9;
  --teal: #00A8B5; --teal-dark: #0E7490; --teal-soft: #F0FDFA; --teal-border: #99F6E4;
  --blue: #0284C7; --blue-soft: #F0F9FF; --blue-border: #BAE6FD;
  --green: #059669; --green-soft: #ECFDF5; --green-border: #A7F3D0;
  --red: #DC2626; --red-soft: #FEF2F2; --red-border: #FECACA;
  --amber: #D97706; --amber-soft: #FFFBEB; --amber-border: #FDE68A; --amber-ink: #92400E;
  --purple: #7C3AED; --purple-soft: #F5F3FF; --purple-border: #DDD6FE;
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; min-height: 100vh; background: var(--bg); color: var(--ink);
  font-family: "Segoe UI", "Inter", system-ui, -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}
code {
  font-family: "Consolas", "Cascadia Mono", ui-monospace, monospace;
  background: var(--surface-2); color: var(--teal-dark);
  padding: 1px 6px; border-radius: 5px; font-size: 0.92em; font-weight: 700; white-space: nowrap;
}
button:focus-visible, select:focus-visible, input:focus-visible { outline: 2.5px solid var(--teal); outline-offset: 2px; }
.app-shell { min-height: 100vh; display: flex; flex-direction: column; background: var(--bg); }

/* Topbar & Progress */
.topbar {
  position: sticky; top: 0; z-index: 30; min-height: 54px;
  background: rgba(255,255,255,0.97); backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
  display: flex; align-items: center; justify-content: space-between;
  padding: 6px 18px; gap: 10px; flex-wrap: wrap;
}
.deck-progress-track { position: sticky; top: 54px; z-index: 29; width: 100%; height: 3.5px; background: var(--line-soft); }
.deck-progress-fill { height: 100%; width: 0%; background: linear-gradient(90deg, var(--teal), var(--blue)); transition: width .22s ease; }
.topbar-left { display: flex; align-items: center; gap: 10px; min-width: 0; }
.topbar-logo { height: 24px; width: auto; cursor: pointer; }
.topbar-title { font-size: 13px; font-weight: 700; color: var(--ink-2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.star-live-pill {
  display: inline-flex; align-items: center; gap: 4px; padding: 4px 10px; border-radius: 999px;
  background: var(--amber-soft); border: 1px solid var(--amber-border); color: var(--amber-ink);
  font-size: 12px; font-weight: 800; font-variant-numeric: tabular-nums; cursor: pointer; transition: transform .15s;
}
.star-live-pill:hover { transform: scale(1.04); }
.topbar-right { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.nav-btn {
  background: #FFFFFF; border: 1px solid var(--line); color: var(--ink-2);
  border-radius: 8px; padding: 5px 9px; font-size: 11.5px; font-weight: 600; cursor: pointer; transition: all .15s ease;
  text-decoration: none; display: inline-flex; align-items: center; gap: 4px;
}
.nav-btn:hover { border-color: var(--teal); color: var(--teal-dark); background: var(--teal-soft); }
.nav-btn.is-active { background: var(--teal-soft); border-color: var(--teal); color: var(--teal-dark); }
.slide-counter {
  font-size: 12px; font-weight: 700; color: var(--muted); padding: 4px 7px; border-radius: 7px;
  font-variant-numeric: tabular-nums; border: 1px solid transparent; background: transparent; cursor: pointer;
}
.slide-counter:hover { background: var(--surface); border-color: var(--line); color: var(--teal-dark); }

/* Stage */
.stage { flex: 1; display: flex; justify-content: center; align-items: stretch; padding: 14px 22px 20px; background: var(--bg); }
.slide-panel { display: none; width: 100%; max-width: 1180px; background: var(--bg); flex-direction: column; gap: 11px; animation: fadeSlide .16s ease; }
.slide-panel.active { display: flex; }
@keyframes fadeSlide { from { opacity: 0.45; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }

/* Cover */
.cover-panel { justify-content: center; align-items: center; min-height: calc(100vh - 102px); }
.cover-card {
  width: 100%; max-width: 880px; background: #FFFFFF; border: 1px solid var(--line);
  border-radius: 20px; overflow: hidden; box-shadow: 0 12px 34px rgba(15, 23, 42, 0.05);
}
.cover-top-strip { height: 6px; background: linear-gradient(90deg, #00A8B5 0%, #0E7490 55%, #F59E0B 100%); }
.cover-inner { padding: 30px 36px 28px; text-align: center; }
.cover-brand-row { display: flex; align-items: center; justify-content: center; gap: 12px; margin-bottom: 14px; }
.cover-logo { height: 48px; width: auto; display: block; }
.cover-brand-sep { width: 1.5px; height: 28px; background: var(--line); }
.cover-brand-tag { font-size: 11.5px; font-weight: 800; letter-spacing: 0.09em; color: var(--teal-dark); }
.cover-pill {
  display: inline-block; padding: 4px 14px; border-radius: 999px;
  background: var(--teal-soft); border: 1px solid var(--teal-border);
  color: var(--teal-dark); font-size: 11.5px; font-weight: 800; letter-spacing: 0.08em; margin-bottom: 10px;
}
.cover-h1 { margin: 0 0 6px; font-size: clamp(28px, 3.4vw, 40px); font-weight: 800; color: var(--ink); letter-spacing: -0.025em; line-height: 1.12; }
.cover-sub { font-size: clamp(16px, 1.8vw, 20px); font-weight: 700; color: var(--teal); margin-bottom: 10px; }
.cover-desc { margin: 0 auto 18px; max-width: 650px; font-size: 14px; color: var(--ink-2); line-height: 1.5; }
.cover-topics-wrap { background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 13px 16px; margin-bottom: 16px; }
.cover-topics-lbl { font-size: 10.5px; font-weight: 800; letter-spacing: 0.1em; color: var(--muted); margin-bottom: 9px; text-align: center; }
.cover-topics-grid { display: flex; flex-wrap: wrap; justify-content: center; gap: 7px; }
.cover-topic-chip {
  display: inline-flex; align-items: center; gap: 6px; background: #FFFFFF; border: 1px solid var(--line);
  border-radius: 999px; padding: 5px 12px 5px 6px; font-size: 12px; font-weight: 600; color: var(--ink-2);
  cursor: pointer; transition: all .15s ease; font-family: inherit;
}
.cover-topic-chip:hover { border-color: var(--teal); color: var(--teal-dark); background: var(--teal-soft); transform: translateY(-1px); }
.ctc-num { width: 21px; height: 21px; border-radius: 50%; background: var(--teal); color: #FFFFFF; font-size: 11px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center; }
.cover-meta-row { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; }
.cover-chip { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 7px 13px; font-size: 12.5px; color: var(--ink-2); }
.cover-chip b { color: var(--ink); }
.cover-chip.star { background: var(--amber-soft); border-color: var(--amber-border); color: var(--amber-ink); }
.cover-chip.star b { color: var(--amber-ink); }
.cover-actions { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }
.cover-hint { margin-top: 16px; font-size: 12px; color: var(--muted); }

/* Objectives */
.obj-panel { gap: 12px; }
.obj-head { display: flex; align-items: flex-end; justify-content: space-between; flex-wrap: wrap; gap: 10px; border-bottom: 1px solid var(--line); padding-bottom: 10px; }
.obj-h2 { margin: 6px 0 0; font-size: clamp(22px, 2.4vw, 28px); font-weight: 800; color: var(--ink); line-height: 1.18; }
.obj-prereq { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 7px 13px; font-size: 12.5px; color: var(--ink-2); display: flex; flex-direction: column; }
.prereq-lbl { font-size: 10px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }
.obj-goal-grid { display: grid; grid-template-columns: 1.45fr 0.85fr; gap: 12px; }
.goal-card { background: var(--teal-soft); border: 1px solid var(--teal-border); border-left: 4.5px solid var(--teal); border-radius: 12px; padding: 13px 16px; }
.starchamp-card { background: var(--amber-soft); border: 1px solid var(--amber-border); border-left: 4.5px solid var(--amber); border-radius: 12px; padding: 13px 16px; }
.goal-kicker { font-size: 11px; font-weight: 800; letter-spacing: 0.08em; color: var(--teal-dark); margin-bottom: 5px; }
.starchamp-card .goal-kicker { color: var(--amber-ink); }
.goal-text { margin: 0; font-size: 14px; line-height: 1.5; color: var(--ink); font-weight: 500; }
.sc-rows { display: flex; flex-direction: column; gap: 5px; margin-top: 4px; }
.sc-row { display: flex; align-items: center; gap: 6px; font-size: 13px; color: var(--ink); }
.sc-row b { margin-left: auto; color: var(--amber-ink); }
.sc-row small { color: var(--muted); }
.obj-section-lbl { font-size: 11px; font-weight: 800; letter-spacing: 0.08em; color: var(--muted); }
.obj-section-lbl small { font-weight: 500; text-transform: none; letter-spacing: 0; }
.obj-topics-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.obj-topic-card {
  text-align: left; font-family: inherit; background: #FFFFFF; border: 1px solid var(--line);
  border-top: 3.5px solid var(--teal); border-radius: 12px; padding: 12px 13px;
  cursor: pointer; transition: all .15s ease; display: flex; flex-direction: column; gap: 5px;
}
.obj-topic-card:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(15, 23, 42, 0.06); border-color: var(--teal); }
.obj-topic-card.acc-blue { border-top-color: var(--blue); }
.obj-topic-card.acc-indigo { border-top-color: #4F46E5; }
.obj-topic-card.acc-purple { border-top-color: var(--purple); }
.obj-topic-card.acc-emerald { border-top-color: var(--green); }
.obj-topic-card.acc-amber { border-top-color: var(--amber); }
.obj-topic-card.acc-rose { border-top-color: var(--red); }
.obj-topic-card.acc-bank { border-top-color: var(--ink); background: var(--surface); }
.otc-head { display: flex; justify-content: space-between; align-items: center; }
.otc-num { font-size: 11px; font-weight: 800; padding: 2px 7px; border-radius: 6px; background: var(--surface); border: 1px solid var(--line); color: var(--ink); }
.otc-num.bank { background: var(--ink); color: #FFFFFF; border-color: var(--ink); }
.otc-mq { font-size: 10.5px; font-weight: 700; color: var(--teal-dark); background: var(--teal-soft); padding: 2px 7px; border-radius: 999px; }
.otc-mq.bank { background: var(--amber-soft); color: var(--amber-ink); }
.otc-title { font-size: 13.5px; font-weight: 800; color: var(--ink); line-height: 1.25; }
.otc-desc { font-size: 12px; line-height: 1.4; color: var(--ink-2); }
.obj-flow-strip {
  display: flex; align-items: center; justify-content: center; flex-wrap: wrap; gap: 10px;
  background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 9px 14px; font-size: 12.5px; color: var(--ink-2);
}
.ofs-item { display: inline-flex; align-items: center; gap: 6px; }
.ofs-step { width: 21px; height: 21px; border-radius: 50%; background: var(--teal); color: #FFFFFF; font-size: 11px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center; }
.ofs-sep { color: var(--teal); font-weight: 800; }

/* Badges & Meta */
.mat-top-bar, .q-top-meta { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px; }
.meta-pills { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; }
.badge { display: inline-flex; align-items: center; padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 800; letter-spacing: 0.04em; }
.badge-teal { background: var(--teal-soft); color: var(--teal-dark); border: 1px solid var(--teal-border); }
.badge-amber { background: var(--amber-soft); color: var(--amber-ink); border: 1px solid var(--amber-border); }
.badge-soft { background: var(--surface); color: var(--ink-2); border: 1px solid var(--line); font-weight: 700; }
.badge-mini { background: var(--purple-soft); color: #6D28D9; border: 1px solid var(--purple-border); }
.badge-bank { background: var(--teal); color: #FFFFFF; }
.badge-star { background: var(--amber-soft); color: var(--amber-ink); border: 1px solid var(--amber-border); }
.badge-diff.diff-easy { background: #F0FDF4; color: #15803D; border: 1px solid #BBF7D0; }
.badge-diff.diff-medium { background: #F0F9FF; color: #0369A1; border: 1px solid #BAE6FD; }
.badge-diff.diff-hard { background: #FFFBEB; color: #B45309; border: 1px solid #FDE68A; }
.cat-label { font-size: 12.5px; font-weight: 600; color: var(--muted); }
.sec-dots { display: inline-flex; gap: 6px; align-items: center; }
.sec-dot {
  width: 11px; height: 11px; padding: 0; border: none; border-radius: 50%;
  background: var(--line); cursor: pointer; transition: all .2s;
}
.sec-dot:hover { background: var(--teal-dark); transform: scale(1.18); }
.sec-dot.done { background: var(--teal-border); }
.sec-dot.active { width: 26px; border-radius: 999px; background: var(--teal); }

/* Material Slides */
.mat-hero { border-bottom: 1px solid var(--line-soft); padding-bottom: 8px; }
.mat-h2 { margin: 0 0 4px; font-size: clamp(21px, 2.3vw, 27px); font-weight: 800; color: var(--ink); letter-spacing: -0.015em; }
.mat-lead { margin: 0; font-size: 14.5px; color: var(--ink-2); line-height: 1.48; }
.mat-body { display: flex; flex-direction: column; gap: 12px; margin: auto 0; padding: 6px 0; }
.mat-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; align-items: stretch; }
.mat-card {
  background: #FFFFFF; border: 1px solid var(--line); border-top: 4px solid var(--teal);
  border-radius: 14px; padding: 15px 18px; display: flex; flex-direction: column; gap: 9px;
}
.mat-card.acc-blue { border-top-color: var(--blue); }
.mat-card.acc-amber { border-top-color: var(--amber); }
.mat-card.acc-emerald { border-top-color: var(--green); }
.mat-card.acc-rose { border-top-color: var(--red); }
.mat-card.acc-slate { border-top-color: #64748B; }
.mat-card-head { display: flex; flex-direction: column; gap: 4px; }
.mat-card-head h3 { margin: 0; font-size: 16.5px; font-weight: 800; color: var(--ink); }
.mat-pill { align-self: flex-start; font-size: 10px; font-weight: 800; letter-spacing: 0.08em; padding: 2.5px 8px; border-radius: 999px; background: var(--teal-soft); color: var(--teal-dark); }
.mat-pill.blue { background: var(--blue-soft); color: #0369A1; }
.mat-pill.amber { background: var(--amber-soft); color: var(--amber-ink); }
.mat-pill.emerald { background: var(--green-soft); color: #047857; }
.mat-pill.rose { background: var(--red-soft); color: var(--red); }
.mat-pill.slate { background: var(--surface-2); color: var(--ink-2); }
.sym { color: var(--teal-dark); font-weight: 800; }
.mat-p { margin: 0; font-size: 14px; line-height: 1.52; color: var(--ink-2); }
.quote-line { margin: 0 0 8px; padding: 8px 12px; background: #FFFFFF; border: 1px solid var(--line); border-left: 3px solid var(--teal); border-radius: 8px; font-size: 14px; font-weight: 600; color: var(--ink); }
.ex-list { display: flex; flex-direction: column; gap: 7px; }
.ex-item { display: flex; align-items: flex-start; gap: 9px; padding: 8px 11px; border-radius: 9px; font-size: 13.5px; line-height: 1.44; background: var(--surface); border: 1px solid var(--line); }
.ex-item.ok { background: var(--green-soft); border-color: var(--green-border); }
.ex-item.no { background: var(--red-soft); border-color: var(--red-border); }
.ex-item.info { background: var(--blue-soft); border-color: var(--blue-border); }
.ex-tag { flex-shrink: 0; font-size: 10.5px; font-weight: 800; padding: 2px 8px; border-radius: 999px; margin-top: 1px; color: #FFFFFF; background: var(--ink); }
.ex-tag.ok { background: var(--green); }
.ex-tag.no { background: var(--red); }
.ex-tag.info { background: var(--blue); }
.ex-note { color: var(--muted); font-size: 12.5px; }

.formula-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.f-chip { flex: 1; min-width: 160px; background: var(--surface); border: 1px solid var(--line); border-radius: 9px; padding: 8px 11px; font-size: 13px; color: var(--ink); }
.f-chip.teal { background: var(--teal-soft); border-color: var(--teal-border); }
.f-arrow { font-weight: 800; color: var(--teal); font-size: 18px; }
.formula-block { background: var(--teal-soft); border: 1px solid var(--teal-border); border-radius: 10px; padding: 10px 13px; display: flex; flex-direction: column; gap: 5px; }
.formula-block.blue { background: var(--blue-soft); border-color: var(--blue-border); }
.formula-block.amber { background: var(--amber-soft); border-color: var(--amber-border); }
.formula-block.rose { background: var(--red-soft); border-color: var(--red-border); }
.fb-eq { font-family: "Consolas", "Cascadia Mono", ui-monospace, monospace; font-size: 15.5px; font-weight: 800; color: var(--ink); letter-spacing: 0.02em; }
.fb-desc { font-size: 13px; line-height: 1.46; color: var(--ink-2); }

.hl-box { border-radius: 10px; padding: 10px 13px; border: 1px solid var(--line); border-left: 4px solid var(--teal); background: var(--surface); font-size: 13.5px; line-height: 1.45; }
.hl-box p { margin: 0; color: var(--ink-2); }
.hl-box.teal { background: var(--teal-soft); border-color: var(--teal-border); border-left-color: var(--teal); }
.hl-box.amber { background: var(--amber-soft); border-color: var(--amber-border); border-left-color: var(--amber); }
.hl-box.warn { background: var(--red-soft); border-color: var(--red-border); border-left-color: var(--red); }
.hl-title { font-size: 11px; font-weight: 800; letter-spacing: 0.07em; color: var(--teal-dark); margin-bottom: 4px; }
.hl-box.amber .hl-title { color: var(--amber-ink); }
.hl-box.warn .hl-title { color: var(--red); }
.ex-mini-grid { display: flex; flex-direction: column; gap: 5px; margin-top: 6px; }
.ex-mini { padding: 6px 9px; border-radius: 7px; font-size: 12.5px; background: #FFFFFF; border: 1px solid var(--line); }
.ex-mini.ok { border-color: var(--green-border); color: #065F46; }
.ex-mini.no { border-color: var(--red-border); color: #991B1B; }
.takeaway-strip { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; background: var(--teal-soft); border: 1px solid var(--teal-border); border-radius: 10px; padding: 9px 14px; font-size: 13.5px; color: var(--ink); }
.takeaway-strip.warn { background: var(--amber-soft); border-color: var(--amber-border); }
.tk-badge { background: var(--teal); color: #FFFFFF; font-size: 10.5px; font-weight: 800; letter-spacing: 0.07em; padding: 3px 9px; border-radius: 999px; flex-shrink: 0; }
.tk-badge.warn { background: var(--amber); }

/* Interactive Truth Tables */
.tt-sim { display: flex; flex-direction: column; gap: 8px; }
.tt-sim-bar {
  display: flex; align-items: center; flex-wrap: wrap; gap: 6px;
  background: var(--surface); border: 1px solid var(--line); border-radius: 9px; padding: 6px 10px; font-size: 12px; font-weight: 700; color: var(--muted);
}
.tt-tog {
  border-radius: 999px; padding: 3px 10px; font-size: 11.5px; font-weight: 800; cursor: pointer; font-family: inherit;
  border: 1.5px solid var(--green-border); background: var(--green-soft); color: #047857; transition: all .15s;
}
.tt-tog.is-f { border-color: var(--red-border); background: var(--red-soft); color: var(--red); }
.tt-sim-out { margin-left: auto; font-size: 11.5px; font-weight: 800; padding: 3px 9px; border-radius: 999px; }
.tt-sim-out.ok { background: var(--green); color: #FFFFFF; }
.tt-sim-out.no { background: var(--red); color: #FFFFFF; }
.tt-wrap { border: 1px solid var(--line); border-radius: 10px; overflow: hidden; }
.tt-table { width: 100%; border-collapse: separate; border-spacing: 0; font-size: 13.5px; }
.tt-table th { background: var(--surface-2); color: var(--ink); font-weight: 800; padding: 8px 10px; border-bottom: 1px solid var(--line); border-right: 1px solid var(--line); text-align: center; }
.tt-table th:last-child, .tt-table td:last-child { border-right: none; }
.tt-table td { padding: 7.5px 10px; border-bottom: 1px solid var(--line); border-right: 1px solid var(--line); text-align: center; background: #FFFFFF; color: var(--ink-2); }
.tt-table tr:last-child td { border-bottom: none; }
.tt-sim tbody tr { cursor: pointer; }
.tt-sim tbody tr:hover td { background: var(--teal-soft); }
.tt-table tr.row-hi-ok td { background: var(--green-soft); }
.tt-table tr.row-hi-no td { background: var(--red-soft); }
.tt-table tr.is-sim-active td { box-shadow: inset 0 2px 0 var(--teal), inset 0 -2px 0 var(--teal); font-weight: 700; }
.tt-table tr.is-sim-active td:first-child { box-shadow: inset 4px 0 0 var(--teal), inset 0 2px 0 var(--teal), inset 0 -2px 0 var(--teal); }
.tt-badge { display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 11px; font-weight: 800; }
.tt-badge.ok { background: var(--green); color: #FFFFFF; }
.tt-badge.no { background: var(--red); color: #FFFFFF; }

/* Argument Boxes & Chain */
.arg-box { display: flex; flex-direction: column; gap: 6px; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; }
.arg-box.bad { border-color: var(--red-border); background: #FFFDFD; }
.arg-row { display: flex; align-items: baseline; gap: 10px; font-size: 13.5px; line-height: 1.44; color: var(--ink-2); }
.arg-lbl { flex: 0 0 74px; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; color: var(--teal-dark); }
.arg-row.res { border-top: 1.5px dashed var(--line); padding-top: 7px; margin-top: 2px; color: var(--ink); }
.arg-row.res.ok .arg-lbl { color: var(--green); }
.arg-row.res.bad .arg-lbl { color: var(--red); }
.chain-visual { display: flex; align-items: center; justify-content: center; gap: 8px; padding: 6px 0; flex-wrap: wrap; }
.ch-node { flex: 1; min-width: 105px; text-align: center; padding: 9px 10px; border-radius: 10px; background: var(--teal-soft); border: 1.5px solid var(--teal); display: flex; flex-direction: column; gap: 2px; }
.ch-node.mid { background: var(--blue-soft); border-color: var(--blue); }
.ch-node.end { background: var(--green-soft); border-color: var(--green); }
.ch-node b { font-size: 16px; color: var(--ink); }
.ch-node small { font-size: 11.5px; color: var(--ink-2); font-weight: 600; }
.ch-arr { font-size: 20px; font-weight: 800; color: var(--teal-dark); }
.mat-svg { width: 100%; max-width: 470px; height: auto; display: block; margin: 2px auto; }
.svg-cap { margin: 4px 0 0; font-size: 12.5px; color: var(--ink-2); text-align: center; line-height: 1.42; }

/* Timer */
.timer-controls { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }
.timer-pill { display: inline-flex; align-items: center; gap: 6px; padding: 4px 11px; border-radius: 999px; background: var(--surface); border: 1.5px solid var(--line); font-variant-numeric: tabular-nums; font-weight: 800; font-size: 13.5px; color: var(--ink); }
.timer-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--teal); }
.timer-pill.warn { background: var(--amber-soft); border-color: var(--amber-border); color: var(--amber-ink); }
.timer-pill.warn .timer-dot { background: var(--amber); }
.timer-pill.danger { background: var(--red-soft); border-color: var(--red-border); color: var(--red); animation: pulse 1s infinite; }
.timer-pill.danger .timer-dot { background: var(--red); }
.timer-pill.paused { opacity: 0.78; }
.timer-pill.paused .timer-dot { background: var(--muted); animation: none; }
@keyframes pulse { 0%,100% { transform: scale(1); } 50% { transform: scale(1.04); } }
.tbtn, .tselect { background: #FFFFFF; border: 1px solid var(--line); color: var(--ink-2); border-radius: 8px; padding: 5px 8px; font-size: 11.5px; font-weight: 600; cursor: pointer; font-family: inherit; }
.tbtn:hover, .tselect:hover { border-color: var(--teal); color: var(--teal-dark); background: var(--teal-soft); }
.flag-btn.flagged { background: var(--amber-soft); border-color: var(--amber-border); color: var(--amber-ink); font-weight: 700; }
.timer-bar-track { width: 100%; height: 4px; background: var(--line-soft); border-radius: 999px; overflow: hidden; }
.timer-bar-fill { height: 100%; background: var(--teal); border-radius: 999px; transition: width .35s linear, background-color .25s ease; }
.timer-bar-fill.warn { background: var(--amber); }
.timer-bar-fill.danger { background: var(--red); }

/* Quiz Host */
.q-body-wrap { display: flex; flex-direction: column; gap: 10px; }
.q-stem-card { background: #FFFFFF; border: 1px solid var(--line); border-left: 4.5px solid var(--teal); border-radius: 12px; padding: 15px 19px; }
.quiz-panel.is-mini .q-stem-card { border-left-color: var(--purple); }
.q-stem { font-size: clamp(14px, 1.2vw, 16px); line-height: 1.54; color: var(--ink); }
.quote-stem { margin-top: 8px; padding: 10px 14px; background: var(--surface); border: 1px solid var(--line); border-radius: 9px; font-size: 15.5px; font-weight: 700; color: var(--ink); }
.q-ol { margin: 7px 0 0; padding-left: 22px; }
.q-ol li { margin-bottom: 4px; }
.q-prompt { margin-top: 10px; font-size: clamp(14.5px, 1.25vw, 16px); font-weight: 700; color: var(--ink); line-height: 1.44; }
.opts-list { display: flex; flex-direction: column; gap: 8px; }
.opt-btn { width: 100%; text-align: left; display: flex; align-items: center; gap: 12px; background: #FFFFFF; border: 1.5px solid var(--line); border-radius: 10px; padding: 10px 14px; cursor: pointer; transition: all .15s ease; font-family: inherit; }
.opt-btn:hover:not(:disabled) { border-color: var(--teal); background: var(--teal-soft); }
.opt-btn.selected { border-color: var(--teal); background: var(--teal-soft); box-shadow: 0 0 0 3px rgba(0, 168, 181, 0.12); }
.opt-btn.is-correct { border-color: var(--green); background: var(--green-soft); box-shadow: 0 0 0 3px rgba(5, 150, 105, 0.14); }
.opt-btn.is-wrong { border-color: var(--red); background: var(--red-soft); box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.12); }
.opt-btn:disabled { cursor: default; }
.opt-key { flex: 0 0 30px; height: 30px; border-radius: 50%; background: var(--surface); border: 1px solid #CBD5E1; color: var(--ink-2); font-weight: 800; font-size: 13px; display: flex; align-items: center; justify-content: center; }
.opt-btn.selected .opt-key { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }
.opt-btn.is-correct .opt-key { background: var(--green); border-color: var(--green); color: #FFFFFF; }
.opt-btn.is-wrong .opt-key { background: var(--red); border-color: var(--red); color: #FFFFFF; }
.opt-txt { flex: 1; font-size: clamp(13.5px, 1.15vw, 15px); line-height: 1.42; color: var(--ink); }
.opt-check-hint { font-size: 11px; font-weight: 700; color: var(--muted); opacity: 0; transition: opacity .15s; flex-shrink: 0; }
.opt-btn:hover .opt-check-hint, .opt-btn.selected .opt-check-hint, .opt-btn.is-correct .opt-check-hint, .opt-btn.is-wrong .opt-check-hint { opacity: 1; color: var(--teal-dark); }
.opt-btn.is-correct .opt-check-hint { color: #047857; }
.opt-btn.is-wrong .opt-check-hint { color: var(--red); }

/* Explanation Panel */
.explain-panel { background: #FFFFFF; border: 1px solid var(--line); border-left: 4.5px solid var(--green); border-radius: 12px; padding: 14px 17px; display: flex; flex-direction: column; gap: 10px; }
.explain-head { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px; }
.explain-head-left { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.verdict-pill { display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px; border-radius: 999px; font-size: 12.5px; font-weight: 800; background: var(--teal-soft); color: var(--teal-dark); border: 1px solid var(--teal-border); }
.verdict-pill.ok { background: var(--green-soft); color: #047857; border-color: var(--green-border); }
.verdict-pill.no { background: var(--red-soft); color: var(--red); border-color: var(--red-border); }
.elapsed-pill { padding: 4px 10px; border-radius: 999px; font-size: 11.5px; font-weight: 700; background: var(--surface); color: var(--muted); border: 1px solid var(--line); font-variant-numeric: tabular-nums; }
.concept-box { background: var(--teal-soft); border: 1px solid var(--teal-border); border-radius: 8px; padding: 9px 12px; font-size: 13.5px; line-height: 1.46; color: var(--ink); }
.explain-grid { display: grid; grid-template-columns: 0.95fr 1.05fr; gap: 12px; align-items: start; }
.explain-grid.single-col { grid-template-columns: 1fr; }
.exp-col-title { font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); margin-bottom: 7px; }
.exp-steps-list { display: flex; flex-direction: column; gap: 7px; }
.exp-step { background: var(--surface); border: 1px solid var(--line); border-radius: 8px; padding: 8px 11px; }
.exp-step-lbl { font-size: 12px; font-weight: 800; color: var(--teal-dark); margin-bottom: 2px; }
.exp-step-body { font-size: 13px; line-height: 1.44; color: var(--ink-2); }
.eval-list { display: flex; flex-direction: column; gap: 6px; }
.eval-row { display: flex; align-items: flex-start; gap: 9px; padding: 7px 10px; border-radius: 8px; border: 1px solid var(--line); background: #FFFFFF; }
.eval-row.is-correct { background: var(--green-soft); border-color: var(--green-border); }
.eval-row.is-user-wrong { background: var(--red-soft); border-color: var(--red-border); }
.eval-key { flex: 0 0 23px; height: 23px; border-radius: 50%; background: var(--surface); border: 1px solid #CBD5E1; color: var(--ink-2); font-weight: 800; font-size: 11.5px; display: flex; align-items: center; justify-content: center; margin-top: 2px; }
.eval-row.is-correct .eval-key { background: var(--green); border-color: var(--green); color: #FFFFFF; }
.eval-row.is-user-wrong .eval-key { background: var(--red); border-color: var(--red); color: #FFFFFF; }
.eval-content { flex: 1; min-width: 0; }
.eval-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 6px; margin-bottom: 2px; }
.eval-opt-short { font-size: 12px; font-weight: 700; color: var(--ink); line-height: 1.32; }
.eval-tags { display: flex; align-items: center; gap: 4px; flex-shrink: 0; }
.user-picked-tag { font-size: 9.5px; font-weight: 800; padding: 2px 6px; border-radius: 999px; background: #E0F2FE; color: #0369A1; text-transform: uppercase; }
.eval-tag { font-size: 9.5px; font-weight: 800; padding: 2px 6px; border-radius: 999px; text-transform: uppercase; }
.eval-tag.ok { background: var(--green); color: #FFFFFF; }
.eval-tag.no { background: var(--surface); color: var(--muted); border: 1px solid var(--line); }
.eval-why { font-size: 12px; line-height: 1.38; color: var(--ink-2); }

/* Transitions */
.trans-panel { justify-content: center; align-items: center; min-height: calc(100vh - 102px); }
.trans-card { width: 100%; max-width: 800px; background: #FFFFFF; border: 1px solid var(--line); border-top: 5px solid var(--teal); border-radius: 18px; padding: 38px 36px; text-align: center; box-shadow: 0 10px 28px rgba(15, 23, 42, 0.04); }
.trans-card.acc-amber { border-top-color: var(--amber); }
.trans-h1 { margin: 14px 0 10px; font-size: clamp(24px, 2.7vw, 32px); font-weight: 800; color: var(--ink); line-height: 1.2; }
.trans-sub { margin: 0 auto 18px; max-width: 620px; font-size: 15px; color: var(--ink-2); line-height: 1.52; }
.trans-live-box { display: inline-flex; flex-wrap: wrap; justify-content: center; gap: 10px; background: var(--teal-soft); border: 1px solid var(--teal-border); border-radius: 999px; padding: 7px 16px; font-size: 13px; color: var(--teal-dark); margin-bottom: 16px; }
.trans-chips { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }
.trans-chip { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 7px 13px; font-size: 12.5px; color: var(--ink-2); }
.trans-chip b { color: var(--ink); }
.trans-actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }

/* Action Bar & Buttons */
.slide-action-bar { margin-top: auto; padding-top: 10px; border-top: 1px solid var(--line-soft); display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px; }
.sel-status { font-size: 12.5px; color: var(--muted); }
.action-btns { display: flex; gap: 8px; flex-wrap: wrap; }
.btn-start { background: var(--teal); color: #FFFFFF; border: none; border-radius: 10px; padding: 12px 24px; font-size: 14.5px; font-weight: 700; cursor: pointer; box-shadow: 0 4px 12px rgba(0, 168, 181, 0.22); transition: all .15s ease; }
.btn-start:hover { background: var(--teal-dark); transform: translateY(-1px); }
.btn-outline { background: #FFFFFF; color: var(--ink-2); border: 1px solid var(--line); border-radius: 10px; padding: 12px 18px; font-size: 14px; font-weight: 600; cursor: pointer; }
.btn-outline:hover { border-color: var(--teal); color: var(--teal-dark); background: var(--teal-soft); }
.btn-outline-sm { background: #FFFFFF; color: var(--teal-dark); border: 1px solid var(--teal-border); border-radius: 9px; padding: 9px 13px; font-size: 12.5px; font-weight: 700; cursor: pointer; }
.btn-outline-sm:hover { background: var(--teal-soft); border-color: var(--teal); }
.btn-primary { background: var(--teal); color: #FFFFFF; border: none; border-radius: 9px; padding: 9px 17px; font-size: 13px; font-weight: 700; cursor: pointer; }
.btn-primary:hover:not(:disabled) { background: var(--teal-dark); }
.btn-primary:disabled { background: #CBD5E1; color: #FFFFFF; cursor: not-allowed; }
.btn-next-q { background: var(--green); color: #FFFFFF; border: none; border-radius: 9px; padding: 9px 18px; font-size: 13px; font-weight: 700; cursor: pointer; }
.btn-next-q:hover { background: #047857; }
.btn-secondary { background: #FFFFFF; color: var(--ink-2); border: 1px solid var(--line); border-radius: 9px; padding: 9px 15px; font-size: 13px; font-weight: 600; cursor: pointer; }
.btn-secondary:hover { border-color: var(--teal); color: var(--teal-dark); }
.btn-danger-outline { background: #FFFFFF; color: var(--red); border: 1px solid var(--red-border); border-radius: 9px; padding: 9px 16px; font-size: 13px; font-weight: 700; cursor: pointer; }
.btn-danger-outline:hover, .btn-danger-outline.armed { background: var(--red); color: #FFFFFF; border-color: var(--red); }

/* Summary */
.summary-card { background: #FFFFFF; border: 1px solid var(--line); border-radius: 16px; padding: 22px 24px; text-align: center; }
.summary-title { margin: 0 0 4px; font-size: 22px; font-weight: 800; }
.summary-sub { margin: 0 0 14px; color: var(--muted); font-size: 13.5px; }
.summary-stats { display: grid; grid-template-columns: repeat(5, 1fr); gap: 9px; margin-bottom: 16px; }
.stat-box { background: var(--surface); border: 1px solid var(--line); border-radius: 11px; padding: 11px 8px; }
.stat-box.star { background: var(--amber-soft); border-color: var(--amber-border); color: var(--amber-ink); }
.stat-box.ok { background: var(--green-soft); border-color: var(--green-border); }
.stat-box.no { background: var(--red-soft); border-color: var(--red-border); }
.stat-box.teal { background: var(--teal-soft); border-color: var(--teal-border); }
.stat-num { font-size: 20px; font-weight: 800; font-variant-numeric: tabular-nums; }
.stat-lbl { font-size: 11px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.sum-section-lbl { text-align: left; font-size: 11px; font-weight: 800; letter-spacing: 0.08em; color: var(--muted); margin: 0 0 8px; }
.sum-section-lbl small { font-weight: 500; text-transform: none; }
.topic-breakdown { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 8px; margin-bottom: 16px; text-align: left; }
.tb-card { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 9px 11px; cursor: pointer; display: flex; flex-direction: column; justify-content: space-between; gap: 6px; }
.tb-card:hover { border-color: var(--teal); background: var(--teal-soft); }
.tb-top { display: flex; justify-content: space-between; font-size: 11.5px; font-weight: 700; gap: 4px; }
.tb-bar-bg { height: 6px; background: var(--line); border-radius: 999px; overflow: hidden; }
.tb-bar-fill { height: 100%; border-radius: 999px; background: var(--teal); }
.summary-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(132px, 1fr)); gap: 7px; margin-bottom: 18px; text-align: left; }
.sum-cell { border: 1px solid var(--line); border-radius: 9px; padding: 7px 9px; background: #FFFFFF; cursor: pointer; font-size: 11.5px; display: flex; justify-content: space-between; align-items: center; gap: 4px; font-family: inherit; }
.sum-cell:hover { border-color: var(--teal); }
.sum-cell.ok { background: var(--green-soft); border-color: var(--green-border); }
.sum-cell.no { background: var(--red-soft); border-color: var(--red-border); }
.sum-cell.flagged { box-shadow: inset 0 0 0 1.5px var(--amber); }
.summary-actions { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }

/* Drawer & Shortcut Modal */
.drawer-backdrop, .modal-backdrop { display: none; position: fixed; inset: 0; z-index: 50; background: rgba(15, 23, 42, 0.28); backdrop-filter: blur(2px); }
.drawer-backdrop { justify-content: flex-end; }
.modal-backdrop { justify-content: center; align-items: center; padding: 16px; }
.drawer-backdrop.open, .modal-backdrop.open { display: flex; }
.drawer { width: 420px; max-width: 92vw; height: 100%; background: #FFFFFF; border-left: 1px solid var(--line); padding: 16px 18px; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; }
.drawer-head { display: flex; align-items: center; justify-content: space-between; padding-bottom: 8px; border-bottom: 1px solid var(--line); }
.drawer-head h3 { margin: 0; font-size: 15.5px; }
.drawer-search { width: 100%; padding: 7px 11px; border: 1px solid var(--line); border-radius: 9px; font-size: 12.5px; font-family: inherit; background: var(--surface); color: var(--ink); }
.drawer-search:focus { background: #FFFFFF; border-color: var(--teal); }
.drawer-filters { display: flex; gap: 5px; flex-wrap: wrap; }
.fbtn { background: var(--surface); border: 1px solid var(--line); color: var(--ink-2); border-radius: 999px; padding: 4px 10px; font-size: 11px; font-weight: 700; cursor: pointer; }
.fbtn.active { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }
.drawer-group-hdr { font-size: 10.5px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; color: var(--teal-dark); padding: 8px 4px 3px; border-bottom: 1px solid var(--line-soft); }
.drawer-list { display: flex; flex-direction: column; gap: 5px; }
.drawer-item { border: 1px solid var(--line); border-radius: 9px; padding: 8px 11px; background: #FFFFFF; cursor: pointer; text-align: left; display: flex; justify-content: space-between; align-items: center; gap: 8px; font-family: inherit; }
.drawer-item:hover { border-color: var(--teal); background: var(--teal-soft); }
.drawer-item.is-current { border-color: var(--teal); background: var(--teal-soft); box-shadow: inset 3px 0 0 var(--teal); }
.drawer-item-title { font-size: 12.5px; font-weight: 700; color: var(--ink); }
.drawer-item-sub { font-size: 11px; color: var(--muted); }
.drawer-badge { font-size: 10px; font-weight: 800; padding: 3px 8px; border-radius: 999px; background: var(--surface); color: var(--muted); border: 1px solid var(--line); flex-shrink: 0; }
.drawer-badge.ok { background: var(--green-soft); color: #047857; border-color: var(--green-border); }
.drawer-badge.no { background: var(--red-soft); color: var(--red); border-color: var(--red-border); }
.drawer-badge.mat { background: var(--teal-soft); color: var(--teal-dark); border-color: var(--teal-border); }

.modal-card { width: 100%; max-width: 480px; background: #FFFFFF; border: 1px solid var(--line); border-radius: 16px; padding: 20px 22px; box-shadow: 0 20px 44px rgba(15, 23, 42, 0.16); }
.kbd-list { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 12px; }
.kbd-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; background: var(--surface); border: 1px solid var(--line); border-radius: 8px; padding: 7px 10px; font-size: 12px; color: var(--ink-2); }
.kbd-key { background: #FFFFFF; border: 1px solid #CBD5E1; border-bottom-width: 2px; border-radius: 6px; padding: 2px 7px; font-size: 11px; font-weight: 800; color: var(--ink); font-family: monospace; }

.toast { position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%); background: var(--ink); color: #FFFFFF; padding: 9px 16px; border-radius: 999px; font-size: 12.5px; font-weight: 600; z-index: 60; opacity: 0; pointer-events: none; transition: opacity .2s ease; }
.toast.show { opacity: 1; }

@media (max-width: 980px) {
  .obj-goal-grid, .mat-grid-2, .explain-grid { grid-template-columns: 1fr; }
  .obj-topics-grid { grid-template-columns: repeat(2, 1fr); }
  .summary-stats { grid-template-columns: repeat(2, 1fr); }
  .topbar-title { display: none; }
}
@media (max-width: 600px) {
  .obj-topics-grid, .kbd-list { grid-template-columns: 1fr; }
  .cover-inner { padding: 22px 18px; }
}
body.tv-mode .slide-panel { max-width: 1360px; }
body.tv-mode .mat-h2 { font-size: 31px; }
body.tv-mode .mat-lead, body.tv-mode .mat-p, body.tv-mode .ex-item, body.tv-mode .arg-row, body.tv-mode .fb-desc { font-size: 16.5px; line-height: 1.54; }
body.tv-mode .q-stem, body.tv-mode .q-prompt { font-size: 19px; line-height: 1.52; }
body.tv-mode .opt-txt { font-size: 17.5px; }
body.tv-mode .concept-box, body.tv-mode .exp-step-body { font-size: 15.5px; }
@media print {
  .topbar, .deck-progress-track, .slide-action-bar, .timer-controls, .drawer-backdrop, .modal-backdrop, .toast { display: none !important; }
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
const TOTAL_STARS = {DECK_META["total_stars"]};
const STORAGE_KEY = "PU_P07_penalaran_deduktif_v2";

const QUIZ_BY_ID = {{}};
const QUIZ_BY_SLIDE = {{}};
QUIZ_DATA.forEach(q => {{ QUIZ_BY_ID[q.qid] = q; QUIZ_BY_SLIDE[q.slideIdx] = q; }});

let currentIdx = 0;
let lastVisitedIdx = 0;
let soundEnabled = true;
let autoTimer = true;
let tvMode = false;
let drawerFilter = "All";
let drawerQuery = "";
let activeTimerId = null;
let activeTimerQid = null;
let lastTickMs = 0;
let tickSaveCounter = 0;
let audioCtx = null;
let resetArmedTimer = null;

const state = {{}};
function initDefaultState() {{
  QUIZ_DATA.forEach(q => {{
    state[q.qid] = {{
      selected: null, submitted: false, revealed: false, evalHidden: false,
      duration: q.duration, remaining: q.duration, elapsed: 0,
      running: false, timedOut: false, flagged: false
    }};
  }});
}}
initDefaultState();

function fmtDuration(sec) {{
  const m = Math.floor(sec / 60), s = sec % 60;
  if (m && s) return m + "m " + String(s).padStart(2, "0") + "d";
  return m ? (m + " menit") : (s + " detik");
}}
function fmtClock(sec) {{
  const s = Math.max(0, Math.floor(sec));
  return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
}}

function saveState() {{
  try {{
    const payload = {{ currentIdx, lastVisitedIdx, soundEnabled, autoTimer, tvMode, q: {{}} }};
    QUIZ_DATA.forEach(m => {{
      const s = state[m.qid];
      payload.q[m.qid] = {{
        selected: s.selected, submitted: s.submitted, revealed: s.revealed,
        duration: s.duration, remaining: Math.round(s.remaining), elapsed: Math.round(s.elapsed),
        timedOut: s.timedOut, flagged: s.flagged
      }};
    }});
    localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
  }} catch (e) {{}}
}}

function loadState() {{
  try {{
    const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem("PU_P07_penalaran_deduktif_v1");
    if (!raw) return;
    const saved = JSON.parse(raw);
    if (typeof saved.soundEnabled === "boolean") soundEnabled = saved.soundEnabled;
    if (typeof saved.autoTimer === "boolean") autoTimer = saved.autoTimer;
    if (typeof saved.tvMode === "boolean") tvMode = saved.tvMode;
    if (typeof saved.lastVisitedIdx === "number" && saved.lastVisitedIdx >= 0 && saved.lastVisitedIdx < TOTAL_SLIDES) lastVisitedIdx = saved.lastVisitedIdx;
    if (saved.q) {{
      QUIZ_DATA.forEach(m => {{
        const sq = saved.q[m.qid];
        if (!sq) return;
        const st = state[m.qid];
        st.selected = sq.selected || null;
        st.submitted = Boolean(sq.submitted);
        st.revealed = Boolean(sq.revealed);
        if (typeof sq.duration === "number" && sq.duration >= 10) st.duration = sq.duration;
        if (typeof sq.remaining === "number") st.remaining = Math.max(0, sq.remaining);
        if (typeof sq.elapsed === "number") st.elapsed = Math.max(0, sq.elapsed);
        st.timedOut = Boolean(sq.timedOut);
        st.flagged = Boolean(sq.flagged);
      }});
    }}
    if (typeof saved.currentIdx === "number" && saved.currentIdx >= 0 && saved.currentIdx < TOTAL_SLIDES) {{
      currentIdx = saved.currentIdx;
      if (currentIdx > 0 && lastVisitedIdx === 0) lastVisitedIdx = currentIdx;
    }}
  }} catch (e) {{}}
}}

function showToast(msg) {{
  const el = document.getElementById("toast");
  if (!el) return;
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(el._tid);
  el._tid = setTimeout(() => el.classList.remove("show"), 2200);
}}

function playTone(type) {{
  if (!soundEnabled) return;
  try {{
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    if (!audioCtx) audioCtx = new AC();
    if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {{}});
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "sine";
    if (type === "ok") {{
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.setValueAtTime(659.25, now + 0.09);
      gain.gain.setValueAtTime(0.06, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
    }} else if (type === "no") {{
      osc.frequency.setValueAtTime(300, now);
      osc.frequency.setValueAtTime(240, now + 0.1);
      gain.gain.setValueAtTime(0.06, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.24);
    }} else {{
      osc.frequency.setValueAtTime(660, now);
      osc.frequency.setValueAtTime(880, now + 0.14);
      gain.gain.setValueAtTime(0.07, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.34);
    }}
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(now); osc.stop(now + 0.36);
  }} catch (e) {{}}
}}

/* Interactive Truth-Table Simulator */
function evalTruthOp(op, p, q) {{
  if (op === "and") return p && q;
  if (op === "or") return p || q;
  if (op === "imp") return (!p) || q;
  return p === q;
}}
function syncTruthSim(sim, p, q) {{
  const op = sim.getAttribute("data-op");
  const res = evalTruthOp(op, p, q);
  const pBtn = sim.querySelector('.tt-tog[data-var="p"]');
  const qBtn = sim.querySelector('.tt-tog[data-var="q"]');
  const out = sim.querySelector(".tt-sim-out");
  if (pBtn) {{ pBtn.textContent = "P = " + (p ? "Benar" : "Salah"); pBtn.classList.toggle("is-t", p); pBtn.classList.toggle("is-f", !p); }}
  if (qBtn) {{ qBtn.textContent = "Q = " + (q ? "Benar" : "Salah"); qBtn.classList.toggle("is-t", q); qBtn.classList.toggle("is-f", !q); }}
  if (out) {{ out.textContent = "Hasil: " + (res ? "BENAR" : "SALAH"); out.classList.toggle("ok", res); out.classList.toggle("no", !res); }}
  const key = (p ? "1" : "0") + (q ? "1" : "0");
  sim.querySelectorAll("tbody tr").forEach(tr => tr.classList.toggle("is-sim-active", tr.getAttribute("data-pq") === key));
}}
function toggleTruthVar(btn) {{
  const sim = btn.closest(".tt-sim");
  if (!sim) return;
  const pBtn = sim.querySelector('.tt-tog[data-var="p"]');
  const qBtn = sim.querySelector('.tt-tog[data-var="q"]');
  let p = pBtn.classList.contains("is-t");
  let q = qBtn.classList.contains("is-t");
  if (btn.getAttribute("data-var") === "p") p = !p; else q = !q;
  syncTruthSim(sim, p, q);
}}
function pickTruthRow(tr) {{
  const sim = tr.closest(".tt-sim");
  const pq = tr.getAttribute("data-pq");
  if (!sim || !pq) return;
  syncTruthSim(sim, pq[0] === "1", pq[1] === "1");
}}

/* Timer Engine (Wall-Clock Drift-Resistant) */
function stopActiveTimer() {{
  if (activeTimerId !== null) {{ clearInterval(activeTimerId); activeTimerId = null; }}
  if (activeTimerQid && state[activeTimerQid]) state[activeTimerQid].running = false;
  activeTimerQid = null;
}}

function updateLiveStarBadge() {{
  let earned = 0;
  QUIZ_DATA.forEach(q => {{ const st = state[q.qid]; if (st.submitted && st.selected === q.answer) earned += q.stars; }});
  const pill = document.getElementById("star-live-pill");
  if (pill) pill.innerHTML = "&#11088; " + earned + " / " + TOTAL_STARS;
}}

function renderTimerUI(qid) {{
  const st = state[qid];
  if (!st || !QUIZ_BY_SLIDE[currentIdx] || QUIZ_BY_SLIDE[currentIdx].qid !== qid) return;
  const clock = document.getElementById("qh-clock");
  const pill = document.getElementById("qh-timer-pill");
  const bar = document.getElementById("qh-timer-bar");
  const toggleBtn = document.getElementById("qh-btn-toggle");
  const flagBtn = document.getElementById("qh-btn-flag");
  const remInt = Math.ceil(st.remaining);

  if (flagBtn) {{ flagBtn.classList.toggle("flagged", st.flagged); flagBtn.innerHTML = st.flagged ? "&#9873; Ditandai" : "&#9873; Ragu"; }}
  if (!clock || !pill || !bar || !toggleBtn) return;

  clock.textContent = remInt <= 0 ? "00:00 (Habis)" : fmtClock(remInt);
  bar.style.width = (st.duration > 0 ? Math.max(0, Math.min(100, (st.remaining / st.duration) * 100)) : 0) + "%";

  pill.classList.remove("warn", "danger", "paused");
  bar.classList.remove("warn", "danger");
  if (remInt <= 10) {{ pill.classList.add("danger"); bar.classList.add("danger"); }}
  else if (remInt <= 20) {{ pill.classList.add("warn"); bar.classList.add("warn"); }}
  if (!st.running && remInt > 0) pill.classList.add("paused");
  toggleBtn.textContent = remInt <= 0 ? "Habis" : (st.running ? "Jeda" : (st.elapsed === 0 && !autoTimer ? "Mulai" : "Lanjut"));
}}

function startTimer(qid) {{
  stopActiveTimer();
  const st = state[qid];
  if (!st || st.remaining <= 0 || st.submitted) {{ renderTimerUI(qid); return; }}
  st.running = true;
  activeTimerQid = qid;
  lastTickMs = Date.now();
  tickSaveCounter = 0;
  renderTimerUI(qid);
  activeTimerId = setInterval(() => {{
    if (!st.running) return;
    const now = Date.now();
    const dt = Math.min(2, Math.max(0.2, (now - lastTickMs) / 1000));
    lastTickMs = now;
    st.remaining = Math.max(0, st.remaining - dt);
    st.elapsed += dt;
    tickSaveCounter += 1;
    if (st.remaining <= 0) {{
      st.remaining = 0; st.running = false; st.timedOut = true;
      stopActiveTimer();
      playTone("timeout");
      syncQuizHost(qid);
      saveState();
    }} else {{
      renderTimerUI(qid);
      if (tickSaveCounter % 5 === 0) saveState();
    }}
  }}, 500);
}}

function toggleTimer(qid) {{
  const st = state[qid];
  if (!st || st.remaining <= 0 || st.submitted) return;
  if (st.running) {{ stopActiveTimer(); renderTimerUI(qid); saveState(); }}
  else startTimer(qid);
}}

function addTime(qid, extraSec) {{
  const st = state[qid];
  if (!st) return;
  st.remaining += extraSec;
  if (st.remaining > st.duration) st.duration = Math.ceil(st.remaining);
  st.timedOut = false;
  if (!st.running && !st.submitted && !st.revealed) startTimer(qid);
  else renderTimerUI(qid);
  saveState();
}}

function setCustomTimer(qid, newSec) {{
  const st = state[qid];
  if (!st || !newSec || newSec < 10) return;
  st.duration = newSec; st.remaining = newSec; st.elapsed = 0; st.timedOut = false;
  if (!st.submitted && !st.revealed) startTimer(qid); else renderTimerUI(qid);
  saveState();
  showToast("Timer diatur ke " + fmtClock(newSec));
}}

function resetQuestion(qid) {{
  const meta = QUIZ_BY_ID[qid], st = state[qid];
  if (!meta || !st) return;
  st.duration = meta.duration; st.remaining = meta.duration; st.elapsed = 0;
  st.timedOut = false; st.submitted = false; st.revealed = false; st.selected = null; st.evalHidden = false;
  renderQuizHost(meta);
  updateLiveStarBadge();
  startTimer(qid);
  saveState();
}}

function toggleFlag(qid) {{
  state[qid].flagged = !state[qid].flagged;
  renderTimerUI(qid);
  saveState();
  showToast(state[qid].flagged ? "Soal ditandai ragu-ragu" : "Tanda ragu dihapus");
}}

/* Data-Driven Single Quiz Host Renderer */
function renderQuizHost(q) {{
  const host = document.getElementById("slide-quiz-host");
  const st = state[q.qid];
  const optKeys = Object.keys(q.options);
  const optRange = optKeys[0] + "–" + optKeys[optKeys.length - 1];
  const isMini = q.mode === "mini";
  const diffCls = q.difficulty === "Dasar" ? "diff-easy" : (q.difficulty === "Menengah" ? "diff-medium" : "diff-hard");

  host.className = "slide-panel quiz-panel active " + (isMini ? "is-mini" : "is-bank");
  host.setAttribute("data-slide-idx", String(q.slideIdx));
  host.setAttribute("data-qid", q.qid);
  host.setAttribute("data-mode", isMini ? "mini" : "bank");
  host.setAttribute("data-sec", String(q.section));

  const presets = Array.from(new Set([q.duration, Math.round(st.duration), 30, 45, 60, 75, 90, 120])).sort((a,b) => a - b);
  const timerOpts = presets.map(s =>
    '<option value="' + s + '"' + (s === Math.round(st.duration) ? " selected" : "") + '>' +
    (s === q.duration ? "Default: " : "Set ") + fmtDuration(s) + "</option>"
  ).join("");

  const optsHtml = optKeys.map(k =>
    '<button type="button" class="opt-btn" data-opt="' + k + '" aria-label="Pilih Opsi ' + k + '" onclick="selectOption(\\'' + q.qid + '\\',\\'' + k + '\\')">' +
    '<span class="opt-key">' + k + '</span><span class="opt-txt">' + q.options[k] + '</span><span class="opt-check-hint">Pilih</span></button>'
  ).join("");

  const stepsHtml = q.steps.map((s, i) =>
    '<div class="exp-step"><div class="exp-step-lbl">' + (i + 1) + ". " + s[0] + '</div><div class="exp-step-body">' + s[1] + '</div></div>'
  ).join("");

  const evalHtml = optKeys.map(k => {{
    const oa = q.option_analysis[k];
    const isOk = oa[0] === "benar";
    return '<div class="eval-row ' + (isOk ? "is-correct" : "") + '" id="qh-eval-' + k + '">' +
      '<div class="eval-key">' + k + '</div><div class="eval-content"><div class="eval-top">' +
      '<span class="eval-opt-short">' + q.options[k] + '</span><span class="eval-tags">' +
      '<span class="user-picked-tag" id="qh-picked-' + k + '" style="display:none">Pilihanmu</span>' +
      '<span class="eval-tag ' + (isOk ? "ok" : "no") + '">' + (isOk ? "Tepat" : "Tidak Tepat") + '</span></span></div>' +
      '<div class="eval-why">' + oa[1] + '</div></div></div>';
  }}).join("");

  host.innerHTML =
    '<div class="q-top-meta">' +
      '<div class="meta-pills">' +
        '<span class="badge ' + (isMini ? "badge-mini" : "badge-bank") + '">' + q.badge + '</span>' +
        '<span class="badge badge-soft">' + q.source + '</span>' +
        '<span class="badge badge-diff ' + diffCls + '">' + q.difficulty + ' &middot; ' + fmtDuration(q.duration) + '</span>' +
        '<span class="badge badge-star">+' + q.stars + ' &#11088;</span>' +
        '<span class="cat-label">' + q.category + '</span>' +
      '</div>' +
      '<div class="timer-controls">' +
        '<button type="button" class="tbtn flag-btn" id="qh-btn-flag" onclick="toggleFlag(\\'' + q.qid + '\\')" title="Tandai ragu-ragu (F)">&#9873; Ragu</button>' +
        '<div class="timer-pill" id="qh-timer-pill" title="Sisa waktu pengerjaan"><span class="timer-dot"></span><span class="timer-clock" id="qh-clock">00:00</span></div>' +
        '<button type="button" class="tbtn" id="qh-btn-toggle" onclick="toggleTimer(\\'' + q.qid + '\\')" title="Jeda / Lanjut (Spasi)">Jeda</button>' +
        '<button type="button" class="tbtn" onclick="addTime(\\'' + q.qid + '\\',15)" title="Tambah 15 detik">+15d</button>' +
        '<select class="tselect" id="qh-tsel" aria-label="Ubah durasi timer" onchange="setCustomTimer(\\'' + q.qid + '\\',Number(this.value))">' + timerOpts + '</select>' +
        '<button type="button" class="tbtn" onclick="resetQuestion(\\'' + q.qid + '\\')" title="Ulang soal &amp; waktu (R)">Reset</button>' +
      '</div>' +
    '</div>' +
    '<div class="timer-bar-track"><div class="timer-bar-fill" id="qh-timer-bar" style="width:100%"></div></div>' +
    '<div class="q-body-wrap">' +
      '<div class="q-stem-card"><div class="q-stem">' + q.stem + '</div>' + (q.prompt ? '<div class="q-prompt">' + q.prompt + '</div>' : '') + '</div>' +
      '<div class="opts-list">' + optsHtml + '</div>' +
    '</div>' +
    '<div class="explain-panel" id="qh-explain" style="display:none">' +
      '<div class="explain-head">' +
        '<div class="explain-head-left"><span class="verdict-pill" id="qh-verdict"></span><span class="elapsed-pill" id="qh-elapsed">Waktu: 00:00</span></div>' +
        '<button type="button" class="tbtn" id="qh-btn-eval" onclick="toggleEvalGrid(\\'' + q.qid + '\\')">Sembunyikan Analisis Opsi</button>' +
      '</div>' +
      '<div class="concept-box"><b>&#128161; Inti Konsep:</b> ' + q.key_concept + '</div>' +
      '<div class="explain-grid" id="qh-exp-grid">' +
        '<div class="exp-col"><div class="exp-col-title">Langkah Pembahasan</div><div class="exp-steps-list">' + stepsHtml + '</div></div>' +
        '<div class="exp-col" id="qh-eval-col"><div class="exp-col-title">Analisis Semua Opsi (' + optRange + ')</div><div class="eval-list">' + evalHtml + '</div></div>' +
      '</div>' +
    '</div>' +
    '<div class="slide-action-bar">' +
      '<div class="sel-status" id="qh-status"></div>' +
      '<div class="action-btns">' +
        '<button type="button" class="btn-secondary" onclick="prevSlide()">' + q.prevLbl + '</button>' +
        '<button type="button" class="btn-outline-sm" id="qh-btn-reveal" onclick="revealExplanation(\\'' + q.qid + '\\')" title="Tampilkan pembahasan (V)">&#128065; Pembahasan</button>' +
        '<button type="button" class="btn-primary" id="qh-btn-submit" onclick="submitAnswer(\\'' + q.qid + '\\')" disabled>Jawab</button>' +
        '<button type="button" class="btn-next-q" id="qh-btn-next" style="display:none" onclick="nextSlide()">' + q.nextLbl + '</button>' +
      '</div>' +
    '</div>';

  syncQuizHost(q.qid);
}}

function syncQuizHost(qid) {{
  const st = state[qid], q = QUIZ_BY_ID[qid];
  if (!st || !q || !QUIZ_BY_SLIDE[currentIdx] || QUIZ_BY_SLIDE[currentIdx].qid !== qid) return;
  const host = document.getElementById("slide-quiz-host");
  const showKey = st.submitted || st.revealed;
  const optKeys = Object.keys(q.options);
  const optRange = optKeys[0] + "–" + optKeys[optKeys.length - 1];

  host.querySelectorAll(".opt-btn").forEach(btn => {{
    const k = btn.getAttribute("data-opt");
    const hint = btn.querySelector(".opt-check-hint");
    btn.classList.remove("selected", "is-correct", "is-wrong");
    btn.disabled = st.submitted;
    if (showKey) {{
      if (k === q.answer) {{ btn.classList.add("is-correct"); if (hint) hint.textContent = (k === st.selected) ? "✓ Benar (Pilihanmu)" : "✓ Kunci Jawaban"; }}
      else if (k === st.selected) {{ btn.classList.add("is-wrong"); if (hint) hint.textContent = "✗ Kurang Tepat"; }}
      else if (hint) hint.textContent = "";
    }} else {{
      if (k === st.selected) {{ btn.classList.add("selected"); if (hint) hint.textContent = "Dipilih"; }}
      else if (hint) hint.textContent = "Pilih";
    }}
  }});

  optKeys.forEach(k => {{
    const row = document.getElementById("qh-eval-" + k);
    const ptag = document.getElementById("qh-picked-" + k);
    if (!row || !ptag) return;
    row.classList.toggle("is-user-wrong", st.selected === k && k !== q.answer);
    ptag.style.display = (st.selected === k) ? "inline-block" : "none";
  }});

  const submitBtn = document.getElementById("qh-btn-submit");
  const nextBtn = document.getElementById("qh-btn-next");
  const revealBtn = document.getElementById("qh-btn-reveal");
  const expPanel = document.getElementById("qh-explain");
  const expGrid = document.getElementById("qh-exp-grid");
  const evalCol = document.getElementById("qh-eval-col");
  const evalBtn = document.getElementById("qh-btn-eval");
  const verdictEl = document.getElementById("qh-verdict");
  const elapsedEl = document.getElementById("qh-elapsed");
  const statusEl = document.getElementById("qh-status");

  submitBtn.style.display = st.submitted ? "none" : "inline-block";
  submitBtn.disabled = !st.selected;
  submitBtn.textContent = st.selected ? ("Jawab (Opsi " + st.selected + ")") : "Jawab";
  revealBtn.style.display = st.submitted ? "none" : "inline-block";
  revealBtn.innerHTML = st.revealed ? "&#128065; Tutup Pembahasan" : "&#128065; Pembahasan";
  nextBtn.style.display = showKey ? "inline-block" : "none";
  expPanel.style.display = showKey ? "flex" : "none";
  elapsedEl.textContent = "Waktu terpakai: " + fmtClock(st.elapsed);

  evalCol.style.display = st.evalHidden ? "none" : "block";
  expGrid.classList.toggle("single-col", st.evalHidden);
  evalBtn.textContent = st.evalHidden ? "Tampilkan Analisis Opsi" : "Sembunyikan Analisis Opsi";

  if (showKey) {{
    verdictEl.classList.remove("ok", "no");
    if (st.submitted && st.selected === q.answer) {{
      verdictEl.classList.add("ok");
      verdictEl.innerHTML = "&#10003; Benar! +" + q.stars + " &#11088; &middot; Kunci: Opsi " + q.answer;
    }} else if (st.submitted) {{
      verdictEl.classList.add("no");
      verdictEl.innerHTML = "&#10007; Kurang Tepat (Pilihan: " + st.selected + " &middot; Kunci: Opsi " + q.answer + ")";
    }} else {{
      verdictEl.innerHTML = "&#128065; Mode Pembahasan Mentor &middot; Kunci: Opsi " + q.answer;
    }}
  }}

  if (st.submitted) statusEl.innerHTML = "Pembahasan terbuka. Klik <b>Lanjut</b> atau tekan <b>Enter</b> untuk slide berikutnya.";
  else if (st.revealed) statusEl.innerHTML = "Mode pembahasan mentor terbuka. Tekan <b>Enter</b> untuk lanjut, atau pilih opsi <b>" + optRange + "</b> lalu klik <b>Jawab</b>.";
  else if (st.selected) statusEl.innerHTML = "Opsi <b>" + st.selected + "</b> dipilih. Klik <b>Jawab</b> (atau tekan <b>Enter</b>) untuk cek hasil &amp; pembahasan.";
  else if (st.timedOut) statusEl.innerHTML = '<b style="color:#0E7490">Waktu habis!</b> Pilih opsi <b>' + optRange + '</b> lalu klik <b>Jawab</b>, atau klik <b>Pembahasan</b>.';
  else statusEl.innerHTML = "Pilih salah satu opsi <b>" + optRange + "</b>, lalu klik tombol <b>Jawab</b> untuk melihat hasil &amp; pembahasan.";

  renderTimerUI(qid);
}}

function selectOption(qid, optKey) {{
  const st = state[qid];
  if (!st || st.submitted) return;
  st.selected = optKey;
  syncQuizHost(qid);
  saveState();
}}

function submitAnswer(qid) {{
  const st = state[qid], q = QUIZ_BY_ID[qid];
  if (!st || !st.selected) return;
  st.submitted = true; st.revealed = true;
  stopActiveTimer();
  playTone(st.selected === q.answer ? "ok" : "no");
  syncQuizHost(qid);
  updateLiveStarBadge();
  saveState();
  const exp = document.getElementById("qh-explain");
  if (exp) setTimeout(() => exp.scrollIntoView({{ behavior: "smooth", block: "nearest" }}), 50);
}}

function revealExplanation(qid) {{
  const st = state[qid];
  if (!st || st.submitted) return;
  st.revealed = !st.revealed;
  if (st.revealed) stopActiveTimer();
  else if (autoTimer && st.remaining > 0) startTimer(qid);
  syncQuizHost(qid);
  saveState();
  if (st.revealed) {{
    const exp = document.getElementById("qh-explain");
    if (exp) setTimeout(() => exp.scrollIntoView({{ behavior: "smooth", block: "nearest" }}), 50);
  }}
}}

function toggleEvalGrid(qid) {{
  state[qid].evalHidden = !state[qid].evalHidden;
  syncQuizHost(qid);
}}

function updateTransitionMiniStats() {{
  let done = 0, stars = 0;
  QUIZ_DATA.forEach(q => {{
    if (q.mode !== "mini") return;
    const st = state[q.qid];
    if (st.submitted) {{ done += 1; if (st.selected === q.answer) stars += q.stars; }}
  }});
  const dEl = document.getElementById("mini-done-stat");
  const sEl = document.getElementById("mini-star-stat");
  if (dEl) dEl.textContent = done + " / 14";
  if (sEl) sEl.innerHTML = stars + " &#11088;";
}}

function updateSummary() {{
  let ok = 0, no = 0, un = 0, stars = 0, totalElapsed = 0;
  const secStats = {{}};
  SECTIONS_META.forEach(s => {{ secStats[s.num] = {{ ok: 0, tot: 0, title: s.title, slideIdx: s.slideIdx }}; }});

  const grid = document.getElementById("summary-grid");
  const tb = document.getElementById("topic-breakdown");
  if (!grid || !tb) return;
  grid.innerHTML = "";

  QUIZ_DATA.forEach(q => {{
    const st = state[q.qid];
    totalElapsed += st.elapsed;
    secStats[q.section].tot += 1;
    let cls = "", lbl = "Kosong";
    if (!st.submitted) un += 1;
    else if (st.selected === q.answer) {{ ok += 1; stars += q.stars; secStats[q.section].ok += 1; cls = "ok"; lbl = st.selected + " ✓"; }}
    else {{ no += 1; cls = "no"; lbl = st.selected + "→" + q.answer; }}
    if (st.flagged) cls += " flagged";
    const cell = document.createElement("button");
    cell.type = "button"; cell.className = "sum-cell " + cls;
    cell.innerHTML = "<span><b>" + q.label + "</b> <small>(" + q.stars + "★)</small></span><span>" + lbl + "</span>";
    cell.onclick = () => goToSlide(q.slideIdx);
    grid.appendChild(cell);
  }});

  tb.innerHTML = "";
  SECTIONS_META.forEach(s => {{
    const ts = secStats[s.num];
    const pct = ts.tot ? Math.round((ts.ok / ts.tot) * 100) : 0;
    const card = document.createElement("div");
    card.className = "tb-card"; card.onclick = () => goToSlide(s.slideIdx);
    card.innerHTML = '<div class="tb-top"><span>' + s.num + '. ' + s.title + '</span><span>' + ts.ok + '/' + ts.tot + '</span></div><div class="tb-bar-bg"><div class="tb-bar-fill" style="width:' + pct + '%"></div></div>';
    tb.appendChild(card);
  }});

  document.getElementById("sum-stars").innerHTML = stars + " / " + TOTAL_STARS + " &#11088;";
  document.getElementById("sum-correct").textContent = ok;
  document.getElementById("sum-wrong").textContent = no;
  document.getElementById("sum-unanswered").textContent = un;
  document.getElementById("sum-score").textContent = Math.round((ok / QUIZ_DATA.length) * 100) + "%";
  document.getElementById("sum-time").textContent = fmtClock(totalElapsed);
}}

function copyResults() {{
  let ok = 0, stars = 0, totalElapsed = 0;
  const lines = ["Rekap Hasil — Penalaran Deduktif (Pertemuan ke-07 | SNBT)", ""];
  QUIZ_DATA.forEach(q => {{
    const st = state[q.qid];
    totalElapsed += st.elapsed;
    if (st.submitted && st.selected === q.answer) {{ ok += 1; stars += q.stars; }}
    const status = !st.submitted ? "Kosong" : (st.selected === q.answer ? "Benar (" + st.selected + ", +" + q.stars + "⭐)" : "Salah (" + st.selected + " -> " + q.answer + ")");
    lines.push(q.label + " [" + q.source + "]: " + status + " | " + fmtClock(st.elapsed));
  }});
  lines.splice(1, 0, "StarChamp: " + stars + "/" + TOTAL_STARS + " ⭐ | Benar: " + ok + "/" + QUIZ_DATA.length + " (" + Math.round((ok/QUIZ_DATA.length)*100) + "%) | Waktu: " + fmtClock(totalElapsed));
  navigator.clipboard.writeText(lines.join("\\n")).then(() => showToast("Rekap hasil disalin ke clipboard")).catch(() => showToast("Gagal menyalin otomatis"));
}}

function updateCoverStartBtn() {{
  const btn = document.getElementById("btn-start-main");
  if (!btn) return;
  const hasProgress = lastVisitedIdx > 1 || QUIZ_DATA.some(m => state[m.qid].submitted || state[m.qid].elapsed > 0);
  btn.innerHTML = (hasProgress && lastVisitedIdx > 0 && lastVisitedIdx < TOTAL_SLIDES - 1)
    ? ("Lanjutkan Slide " + (lastVisitedIdx + 1) + " &rarr;") : "Mulai Presentasi &rarr;";
}}

function goToSlide(idx, skipHash) {{
  const target = Math.max(0, Math.min(TOTAL_SLIDES - 1, idx));
  stopActiveTimer();
  document.querySelectorAll(".slide-panel").forEach(el => el.classList.remove("active"));
  currentIdx = target;
  if (target > 0 && target < TOTAL_SLIDES - 1) lastVisitedIdx = target;

  const qObj = QUIZ_BY_SLIDE[target];
  if (qObj) {{
    renderQuizHost(qObj);
    const st = state[qObj.qid];
    if (autoTimer && !st.submitted && !st.revealed) startTimer(qObj.qid);
  }} else {{
    const panel = document.querySelector('.slide-panel[data-slide-idx="' + target + '"]');
    if (panel) {{
      panel.classList.add("active");
      const sType = panel.getAttribute("data-type");
      if (sType === "cover") updateCoverStartBtn();
      else if (sType === "transition") updateTransitionMiniStats();
      else if (sType === "summary") updateSummary();
    }}
  }}

  document.getElementById("slide-counter").textContent = (target + 1) + " / " + TOTAL_SLIDES;
  document.getElementById("deck-progress-fill").style.width = ((target / (TOTAL_SLIDES - 1)) * 100) + "%";
  updateLiveStarBadge();
  if (!skipHash) {{
    try {{ history.replaceState(null, "", target === 0 ? "#cover" : "#slide=" + target); }} catch (e) {{}}
  }}
  saveState();
  window.scrollTo({{ top: 0, behavior: "smooth" }});
}}

function nextSlide() {{ goToSlide(currentIdx + 1); }}
function prevSlide() {{ goToSlide(currentIdx - 1); }}
function startPresentation() {{ goToSlide((lastVisitedIdx > 0 && lastVisitedIdx < TOTAL_SLIDES - 1) ? lastVisitedIdx : 1); }}

function confirmResetAll() {{
  const btn = document.getElementById("btn-reset-all");
  if (!btn) return;
  if (!btn.classList.contains("armed")) {{
    btn.classList.add("armed");
    btn.textContent = "Klik Lagi untuk Konfirmasi Reset";
    clearTimeout(resetArmedTimer);
    resetArmedTimer = setTimeout(() => {{ btn.classList.remove("armed"); btn.textContent = "Ulangi Semua Soal"; }}, 3500);
    return;
  }}
  clearTimeout(resetArmedTimer);
  btn.classList.remove("armed"); btn.textContent = "Ulangi Semua Soal";
  stopActiveTimer();
  initDefaultState();
  lastVisitedIdx = 0;
  updateLiveStarBadge();
  try {{ localStorage.removeItem(STORAGE_KEY); localStorage.removeItem("PU_P07_penalaran_deduktif_v1"); }} catch (e) {{}}
  showToast("Seluruh progres, bintang, dan timer direset");
  goToSlide(1);
}}

function toggleSound() {{
  soundEnabled = !soundEnabled;
  const btn = document.getElementById("btn-sound");
  btn.textContent = soundEnabled ? "Suara: Nyala" : "Suara: Mati";
  btn.classList.toggle("is-active", soundEnabled);
  saveState();
}}

function toggleAutoTimer() {{
  autoTimer = !autoTimer;
  const btn = document.getElementById("btn-autotimer");
  btn.textContent = autoTimer ? "Auto-Timer: Nyala" : "Auto-Timer: Mati";
  btn.classList.toggle("is-active", autoTimer);
  const qObj = QUIZ_BY_SLIDE[currentIdx];
  if (qObj) {{
    const st = state[qObj.qid];
    if (autoTimer && !st.submitted && !st.revealed) startTimer(qObj.qid);
    else {{ stopActiveTimer(); renderTimerUI(qObj.qid); }}
  }}
  saveState();
}}

function applyTvMode() {{
  document.body.classList.toggle("tv-mode", tvMode);
  const btn = document.getElementById("btn-tv-mode");
  if (btn) {{ btn.textContent = tvMode ? "Teks: TV Besar" : "Teks: Normal"; btn.classList.toggle("is-active", tvMode); }}
}}
function toggleTvMode() {{ tvMode = !tvMode; applyTvMode(); saveState(); }}
function toggleFullscreen() {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(() => {{}});
  else document.exitFullscreen().catch(() => {{}});
}}

function toggleHelpModal(open) {{
  const m = document.getElementById("help-backdrop");
  if (m) m.classList.toggle("open", open);
}}

function setDrawerFilter(val) {{
  drawerFilter = val;
  document.querySelectorAll(".fbtn").forEach(b => b.classList.toggle("active", b.getAttribute("data-filter") === val));
  renderDrawerList();
}}
function onDrawerSearch(val) {{ drawerQuery = (val || "").trim().toLowerCase(); renderDrawerList(); }}

function toggleDrawer(open) {{
  const bd = document.getElementById("drawer-backdrop");
  if (open) {{
    renderDrawerList();
    bd.classList.add("open");
    const curEl = bd.querySelector(".drawer-item.is-current");
    if (curEl) setTimeout(() => curEl.scrollIntoView({{ block: "center" }}), 40);
  }} else {{
    bd.classList.remove("open");
  }}
}}

function renderDrawerList() {{
  const box = document.getElementById("drawer-list");
  box.innerHTML = "";
  let lastGrp = null;

  NAV_ITEMS.forEach(item => {{
    const st = item.qid ? state[item.qid] : null;
    const meta = item.qid ? QUIZ_BY_ID[item.qid] : null;
    if (drawerFilter === "Materi" && item.kind !== "materi") return;
    if (drawerFilter === "Mini" && item.kind !== "mini") return;
    if (drawerFilter === "Bank" && item.kind !== "bank") return;
    if (drawerFilter === "Flagged" && !(st && st.flagged)) return;
    if (drawerQuery && !(item.title + " " + item.sub + " " + item.group + " " + (item.idx + 1)).toLowerCase().includes(drawerQuery)) return;

    if (item.group !== lastGrp) {{
      lastGrp = item.group;
      const hdr = document.createElement("div");
      hdr.className = "drawer-group-hdr"; hdr.textContent = item.group;
      box.appendChild(hdr);
    }}

    let bCls = "mat", bTxt = "Slide " + (item.idx + 1);
    if (meta && st) {{
      bCls = ""; bTxt = fmtClock(st.duration);
      if (st.submitted) {{
        if (st.selected === meta.answer) {{ bCls = "ok"; bTxt = "✓ +" + meta.stars + "★"; }}
        else {{ bCls = "no"; bTxt = "✗ (" + st.selected + "→" + meta.answer + ")"; }}
      }} else if (st.selected) bTxt = "Dipilih " + st.selected;
    }}
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "drawer-item" + (item.idx === currentIdx ? " is-current" : "");
    btn.innerHTML = '<div><div class="drawer-item-title">' + item.title + ((st && st.flagged) ? " &#9873;" : "") + '</div><div class="drawer-item-sub">' + item.sub + '</div></div><span class="drawer-badge ' + bCls + '">' + bTxt + '</span>';
    btn.onclick = () => {{ toggleDrawer(false); goToSlide(item.idx); }};
    box.appendChild(btn);
  }});

  if (!box.children.length) box.innerHTML = '<div style="padding:18px;text-align:center;color:#64748B;font-size:13px">Tidak ada slide yang cocok.</div>';
}}

/* Keyboard Shortcuts (Modifier-Safe) */
document.addEventListener("keydown", e => {{
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA" || e.target.tagName === "SELECT") return;
  if (e.key === "Escape") {{ toggleDrawer(false); toggleHelpModal(false); return; }}
  if (e.key === "?") {{ e.preventDefault(); const m = document.getElementById("help-backdrop"); toggleHelpModal(!m.classList.contains("open")); return; }}
  if (e.key === "ArrowRight") {{ e.preventDefault(); nextSlide(); return; }}
  if (e.key === "ArrowLeft") {{ e.preventDefault(); prevSlide(); return; }}

  const qObj = QUIZ_BY_SLIDE[currentIdx];
  if (e.key === "Enter") {{
    if (currentIdx === 0) {{ e.preventDefault(); startPresentation(); }}
    else if (qObj) {{
      e.preventDefault();
      const st = state[qObj.qid];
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
    const map = {{ "1":"A","2":"B","3":"C","4":"D","5":"E","a":"A","b":"B","c":"C","d":"D","e":"E" }};
    const opt = map[k];
    if (opt && qObj.options[opt]) selectOption(qObj.qid, opt);
  }}
}});

/* Touch Swipe Support */
let touchStartX = 0, touchStartY = 0;
document.addEventListener("touchstart", e => {{ if (e.touches.length === 1) {{ touchStartX = e.touches[0].clientX; touchStartY = e.touches[0].clientY; }} }}, {{ passive: true }});
document.addEventListener("touchend", e => {{
  if (e.changedTouches.length !== 1) return;
  const dx = e.changedTouches[0].clientX - touchStartX;
  const dy = e.changedTouches[0].clientY - touchStartY;
  if (Math.abs(dx) > 65 && Math.abs(dx) > Math.abs(dy) * 1.6) {{
    if (dx < 0) nextSlide(); else prevSlide();
  }}
}}, {{ passive: true }});

/* Pause Timer on Hidden Tab & Sync URL Hash */
document.addEventListener("visibilitychange", () => {{
  if (document.hidden && activeTimerQid) {{ stopActiveTimer(); saveState(); }}
}});
window.addEventListener("pagehide", saveState);
window.addEventListener("hashchange", () => {{
  const h = location.hash;
  if (h === "#cover") goToSlide(0, true);
  else if (h.startsWith("#slide=")) {{
    const n = Number(h.slice(7));
    if (!Number.isNaN(n) && n >= 0 && n < TOTAL_SLIDES && n !== currentIdx) goToSlide(n, true);
  }}
}});

(function boot() {{
  document.querySelectorAll(".rg-logo").forEach(img => {{ img.src = LOGO_URI; }});
  loadState();
  const h = location.hash;
  if (h && h.startsWith("#slide=")) {{
    const n = Number(h.slice(7));
    if (!Number.isNaN(n) && n >= 0 && n < TOTAL_SLIDES) currentIdx = n;
  }}
  const sBtn = document.getElementById("btn-sound");
  if (sBtn) {{ sBtn.textContent = soundEnabled ? "Suara: Nyala" : "Suara: Mati"; sBtn.classList.toggle("is-active", soundEnabled); }}
  const aBtn = document.getElementById("btn-autotimer");
  if (aBtn) {{ aBtn.textContent = autoTimer ? "Auto-Timer: Nyala" : "Auto-Timer: Mati"; aBtn.classList.toggle("is-active", autoTimer); }}
  applyTvMode();
  goToSlide(currentIdx, true);
}})();
"""

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Slide Presentasi Interaktif Penalaran Deduktif (Pertemuan ke-07 | XII SMA | SNBT) — Brain Academy by Ruangguru">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%2300A8B5'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Segoe UI,Arial,sans-serif' font-size='28' font-weight='800' fill='%23ffffff'%3ERG%3C/text%3E%3C/svg%3E">
  <title>{DECK_META["topic"]} &middot; {DECK_META["brand"]}</title>
  <style>{css}</style>
</head>
<body>
  <div class="app-shell">
    <header class="topbar">
      <div class="topbar-left">
        <a class="nav-btn" href="../../index.html" title="Kembali ke Beranda Semua Materi">&#8962; Beranda</a>
        <img class="topbar-logo rg-logo" alt="Ruangguru" onclick="goToSlide(0)" title="Kembali ke Cover">
        <span class="topbar-title">{DECK_META["topic"]} &middot; {DECK_META["code"]}</span>
        <button type="button" class="star-live-pill" id="star-live-pill" onclick="goToSlide({summary_idx})" title="Lihat Rekap Bintang StarChamp">&#11088; 0 / {DECK_META["total_stars"]}</button>
      </div>
      <div class="topbar-right">
        <button type="button" class="nav-btn is-active" id="btn-autotimer" onclick="toggleAutoTimer()" title="Jalankan timer otomatis saat masuk kuis">Auto-Timer: Nyala</button>
        <button type="button" class="nav-btn is-active" id="btn-sound" onclick="toggleSound()">Suara: Nyala</button>
        <button type="button" class="nav-btn" id="btn-tv-mode" onclick="toggleTvMode()" title="Perbesar teks untuk layar TV / proyektor">Teks: Normal</button>
        <button type="button" class="nav-btn" onclick="goToSlide(1)" title="Tujuan Pembelajaran &amp; Peta 7 Materi">Peta Materi</button>
        <button type="button" class="nav-btn" onclick="toggleFullscreen()" title="Mode Layar Penuh">Layar Penuh</button>
        <button type="button" class="nav-btn" onclick="toggleDrawer(true)">Daftar Slide ({total_slides})</button>
        <button type="button" class="nav-btn" onclick="goToSlide({summary_idx})">Skor</button>
        <button type="button" class="nav-btn" onclick="toggleHelpModal(true)" title="Pintasan Keyboard (?)">?</button>
        <button type="button" class="slide-counter" id="slide-counter" onclick="toggleDrawer(true)" title="Buka Navigasi Slide">1 / {total_slides}</button>
        <button type="button" class="nav-btn" aria-label="Slide Sebelumnya" onclick="prevSlide()">&larr;</button>
        <button type="button" class="nav-btn" aria-label="Slide Berikutnya" onclick="nextSlide()">&rarr;</button>
      </div>
    </header>
    <div class="deck-progress-track"><div class="deck-progress-fill" id="deck-progress-fill"></div></div>
    <main class="stage">
      {"".join(static_slides)}
      <section class="slide-panel quiz-panel" id="slide-quiz-host" data-type="quiz"></section>
    </main>
  </div>

  <div class="drawer-backdrop" id="drawer-backdrop" onclick="if(event.target===this) toggleDrawer(false)">
    <aside class="drawer" role="dialog" aria-label="Navigasi Slide &amp; Kuis">
      <div class="drawer-head">
        <h3>Navigasi Presentasi ({total_slides} Slide)</h3>
        <button type="button" class="nav-btn" onclick="toggleDrawer(false)">Tutup</button>
      </div>
      <input type="search" class="drawer-search" placeholder="Cari topik, kata kunci, atau nomor slide..." oninput="onDrawerSearch(this.value)" aria-label="Cari slide">
      <div class="drawer-filters">
        <button type="button" class="fbtn active" data-filter="All" onclick="setDrawerFilter('All')">Semua</button>
        <button type="button" class="fbtn" data-filter="Materi" onclick="setDrawerFilter('Materi')">Materi (13)</button>
        <button type="button" class="fbtn" data-filter="Mini" onclick="setDrawerFilter('Mini')">Mini Kuis (14)</button>
        <button type="button" class="fbtn" data-filter="Bank" onclick="setDrawerFilter('Bank')">Bank Soal (21)</button>
        <button type="button" class="fbtn" data-filter="Flagged" onclick="setDrawerFilter('Flagged')">&#9873; Ragu</button>
      </div>
      <div class="drawer-list" id="drawer-list"></div>
    </aside>
  </div>

  <div class="modal-backdrop" id="help-backdrop" onclick="if(event.target===this) toggleHelpModal(false)">
    <div class="modal-card" role="dialog" aria-label="Pintasan Keyboard">
      <div class="drawer-head">
        <h3>Pintasan Keyboard Presentasi</h3>
        <button type="button" class="nav-btn" onclick="toggleHelpModal(false)">Tutup</button>
      </div>
      <div class="kbd-list">
        <div class="kbd-row"><span>Pindah Slide</span><span class="kbd-key">&larr; / &rarr;</span></div>
        <div class="kbd-row"><span>Pilih Opsi</span><span class="kbd-key">A–E / 1–5</span></div>
        <div class="kbd-row"><span>Jawab / Lanjut</span><span class="kbd-key">Enter</span></div>
        <div class="kbd-row"><span>Jeda / Lanjut Timer</span><span class="kbd-key">Spasi</span></div>
        <div class="kbd-row"><span>Pembahasan Mentor</span><span class="kbd-key">V</span></div>
        <div class="kbd-row"><span>Reset Soal &amp; Timer</span><span class="kbd-key">R</span></div>
        <div class="kbd-row"><span>Tandai Ragu</span><span class="kbd-key">F</span></div>
        <div class="kbd-row"><span>Tutup Panel / Bantuan</span><span class="kbd-key">Esc / ?</span></div>
      </div>
    </div>
  </div>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script>{js}</script>
</body>
</html>"""


def main():
    html_str = build_interactive_html()
    out_dir = ROOT / "Materi" / "01 - Penalaran Deduktif (Pertemuan 07)"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "Slide Interaktif - Penalaran Deduktif (P07).html"
    out_path.write_text(html_str, encoding="utf-8")
    print(f"Generated {out_path.relative_to(ROOT)} ({len(html_str):,} bytes)")


if __name__ == "__main__":
    main()
