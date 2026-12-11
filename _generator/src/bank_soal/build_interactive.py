# -*- coding: utf-8 -*-
"""Generator Aplikasi Slide Interaktif HTML Mandiri (Clean White-Dominated, Alur Sesi):
- index.html (entrypoint GitHub Pages di root)
- output/bank_soal/TS-0X4L6GF1_Bank_Soal_Interactive.html

Alur 90 Panel:
- Slide 1         : Cover polos white-dominated + logo Ruangguru
- Slide 2         : Bagaimana Sesi Ini Berjalan (alur 4 tahap)
- Slide 3, 6, ... : Slide Transisi kreatif & custom menuju tiap soal
- Slide 4, 7, ... : Slide Soal (1..29) dengan timer adaptif (35 dtk - 3 menit)
- Slide 5, 8, ... : Slide Pembahasan & Reveal Jawaban
- Slide 90        : Ringkasan Skor & Analitik
"""
import json
import pathlib
import sys

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from bank_soal.data import (
    DECK_META,
    QUESTIONS,
    SESSION_FLOW,
    TRANSITIONS,
    logo_data_uri,
    render_visual,
)

ROOT = _SRC_DIR.parent.parent


def _fmt_duration(sec):
    m, s = divmod(sec, 60)
    if m and s:
        return f"{m}m {s:02d}d"
    if m:
        return f"{m} menit"
    return f"{s} detik"


def _build_flow_slide_html(idx):
    cards = "".join(
        f'''<div class="flow-card acc-{item["accent"]}">
          <div class="flow-num">{item["step"]}</div>
          <div class="flow-title">{item["title"]}</div>
          <div class="flow-desc">{item["desc"]}</div>
        </div>'''
        for item in SESSION_FLOW
    )
    return f'''<section class="slide-panel flow-panel" id="slide-flow" data-slide-idx="{idx}" data-type="flow">
  <div class="flow-wrap">
    <div class="flow-hero">
      <span class="badge badge-q" style="margin-bottom:8px">PANDUAN SESI</span>
      <h2>Bagaimana Sesi Ini Akan Berjalan?</h2>
      <p>Kita membahas seluruh <b>29 soal</b> secara bertahap dari <b>Easy &rarr; Medium &rarr; Hard</b>.</p>
    </div>
    <div class="flow-grid">{cards}</div>
    <div class="flow-note">
      <b>Catatan Penting:</b> Tidak ada pengumpulan nilai &mdash; cukup berusaha menjawab saat tampil di layar TV. Salah atau benar tidak berpengaruh, karena tujuan utama kita adalah membahas bersama!
    </div>
    <div class="flow-actions">
      <button type="button" class="btn-secondary" onclick="prevSlide()">&larr; Kembali ke Cover</button>
      <button type="button" class="btn-start" onclick="nextSlide()">Siap! Lanjut ke Soal 01 &rarr;</button>
    </div>
  </div>
</section>'''


def _build_transition_slide_html(q, idx):
    n = q["num"]
    total_q = DECK_META["total_questions"]
    diff = q["difficulty"]
    diff_cls = f"diff-{diff.lower()}"
    headline, subline = TRANSITIONS.get(n, (f"Bersiap untuk Soal {n:02d}", "Cermati stimulus dan kelola waktumu."))
    dur_txt = _fmt_duration(q["duration_sec"])

    return f'''<section class="slide-panel trans-panel" id="slide-t-{n}" data-slide-idx="{idx}" data-type="transition" data-q="{n}">
  <div class="trans-card {diff_cls}">
    <div class="trans-pills">
      <span class="badge badge-q">MENUJU SOAL {n:02d} / {total_q}</span>
      <span class="badge badge-diff {diff_cls}">Level {diff}</span>
    </div>
    <h2 class="trans-h1">{headline}</h2>
    <p class="trans-sub">{subline}</p>
    <div class="trans-meta">
      <span>Topik: <b>{q["category"]}</b></span>
      <span>&middot;</span>
      <span>Waktu: <b>{dur_txt}</b></span>
    </div>
    <div class="trans-actions">
      <button type="button" class="btn-secondary" onclick="prevSlide()">&larr; Sebelumnya</button>
      <button type="button" class="btn-start" onclick="nextSlide()">Tampilkan Soal {n:02d} &rarr;</button>
    </div>
  </div>
</section>'''


def _build_question_slide_html(q, idx):
    n = q["num"]
    total_q = DECK_META["total_questions"]
    diff = q["difficulty"]
    diff_cls = f"diff-{diff.lower()}"
    visual_key = q.get("visual")
    visual_html = f'<div class="q-visual-wrap">{render_visual(visual_key)}</div>' if visual_key else ""
    prompt_html = f'<div class="q-prompt">{q["prompt"]}</div>' if q["prompt"] else ""

    opts_html = "".join(
        f'''<button type="button" class="opt-btn" data-q="{n}" data-opt="{k}" aria-label="Pilih Opsi {k}" onclick="selectOption({n}, '{k}')">
          <span class="opt-key">{k}</span>
          <span class="opt-txt">{v}</span>
          <span class="opt-check-hint">Pilih</span>
        </button>'''
        for k, v in q["options"].items()
    )

    layout_cls = "q-layout with-visual" if visual_key else "q-layout"
    steps_inline = "".join(
        f'''<div class="inline-step"><b>{title}:</b> {desc}</div>'''
        for title, desc in q["steps"]
    )
    note_inline = f'<div class="note-box">{q["answer_note"]}</div>' if q.get("answer_note") else ""
    next_q_lbl = "Lihat Ringkasan Skor &rarr;" if n == total_q else f"Soal Selanjutnya ({n+1:02d}) &rarr;"
    next_q_target = "goToSlide(TOTAL_SLIDES - 1)" if n == total_q else f"goToSlide(transSlideIdx({n+1}))"

    return f'''<section class="slide-panel" id="slide-q-{n}" data-slide-idx="{idx}" data-type="question" data-q="{n}">
  <div class="q-top-meta">
    <div class="meta-pills">
      <span class="badge badge-q">SOAL {n:02d} / {total_q}</span>
      <span class="badge badge-diff {diff_cls}">{diff} &middot; {_fmt_duration(q["duration_sec"])}</span>
      <span class="cat-label">{q["category"]}</span>
    </div>
    <div class="timer-controls" data-q="{n}">
      <button type="button" class="tbtn flag-btn" id="btn-flag-{n}" onclick="toggleFlag({n})" title="Tandai ragu-ragu (F)">&#9873; Ragu</button>
      <div class="timer-pill" id="timer-pill-{n}" title="Sisa waktu pengerjaan">
        <span class="timer-dot"></span>
        <span class="timer-clock" id="timer-clock-{n}">{q["duration_sec"]//60:02d}:{q["duration_sec"]%60:02d}</span>
      </div>
      <button type="button" class="tbtn" id="btn-toggle-{n}" onclick="toggleTimer({n})" title="Jeda / Lanjut (Spasi)">Jeda</button>
      <button type="button" class="tbtn" onclick="addTime({n}, 15)" title="Tambah 15 detik">+15d</button>
      <button type="button" class="tbtn" onclick="resetTimer({n})" title="Ulang soal & waktu (R)">Reset</button>
    </div>
  </div>
  <div class="timer-bar-track">
    <div class="timer-bar-fill" id="timer-bar-{n}" style="width:100%"></div>
  </div>

  <div class="{layout_cls}">
    <div class="q-stem-card">
      <div class="q-stem">{q["stem"]}</div>
      {visual_html}
      {prompt_html}
    </div>
    <div class="opts-list">{opts_html}</div>
  </div>

  <div class="inline-explain-card" id="inline-explain-{n}" style="display:none">
    <div class="inline-explain-head">
      <span class="verdict-pill" id="inline-verdict-{n}"></span>
      <button type="button" class="tbtn" onclick="nextSlide()">Lihat Analisis Semua Opsi (A–E) &rarr;</button>
    </div>
    <div class="concept-box" style="margin-bottom:8px"><b>Inti Pembahasan:</b> {q["key_concept"]}</div>
    <div class="inline-steps-list">{steps_inline}</div>
    {note_inline}
  </div>

  <div class="slide-action-bar">
    <div class="sel-status" id="sel-status-{n}">Pilih salah satu opsi <b>A–E</b>, lalu klik tombol <b>Jawab</b> untuk melihat hasil &amp; pembahasan.</div>
    <div class="action-btns">
      <button type="button" class="btn-secondary" onclick="prevSlide()">&larr; Transisi</button>
      <button type="button" class="btn-primary" id="btn-submit-{n}" onclick="submitAnswer({n})" disabled>Jawab</button>
      <button type="button" class="btn-next-q" id="btn-next-q-{n}" style="display:none" onclick="{next_q_target}">{next_q_lbl}</button>
    </div>
  </div>
</section>'''


def _build_answer_slide_html(q, idx):
    n = q["num"]
    total_q = DECK_META["total_questions"]
    diff = q["difficulty"]
    diff_cls = f"diff-{diff.lower()}"
    ans = q["answer"]
    ans_opt_text = q["options"][ans]
    note_html = f'<div class="note-box">{q["answer_note"]}</div>' if q.get("answer_note") else ""
    orig_lbl = f"Soal {n:02d} &middot; Asal PDF #{q['orig_num']}" if q.get("orig_num") else f"Soal {n:02d}"

    steps_html = "".join(
        f'''<div class="step-item">
          <div class="step-lbl">{title}</div>
          <div class="step-body">{desc}</div>
        </div>'''
        for title, desc in q["steps"]
    )

    eval_rows = []
    for k, opt_txt in q["options"].items():
        status, reason = q["option_analysis"][k]
        is_ok = (status == "benar")
        tag_lbl = "Tepat" if is_ok else "Tidak Tepat"
        eval_rows.append(f'''<div class="eval-row" id="eval-row-{n}-{k}" data-correct="{1 if is_ok else 0}">
  <div class="eval-key">{k}</div>
  <div class="eval-content">
    <div class="eval-top">
      <span class="eval-opt-short">{opt_txt}</span>
      <span class="eval-tags">
        <span class="user-picked-tag" id="picked-tag-{n}-{k}" style="display:none">Jawaban Siswa</span>
        <span class="eval-tag {"ok" if is_ok else "no"}" id="eval-tag-{n}-{k}">{tag_lbl}</span>
      </span>
    </div>
    <div class="eval-why" id="eval-why-{n}-{k}">{reason}</div>
  </div>
</div>''')

    next_lbl = "Lihat Ringkasan Skor &rarr;" if n == total_q else f"Transisi ke Soal {n+1:02d} &rarr;"

    return f'''<section class="slide-panel" id="slide-a-{n}" data-slide-idx="{idx}" data-type="answer" data-q="{n}">
  <div class="q-top-meta">
    <div class="meta-pills">
      <span class="badge badge-a">PEMBAHASAN &amp; REVEAL &middot; SOAL {n:02d} / {total_q}</span>
      <span class="badge badge-diff {diff_cls}">{diff}</span>
      <span class="cat-label">{q["category"]}</span>
    </div>
    <div class="ans-status-group">
      <span class="elapsed-pill" id="ans-elapsed-{n}" title="Waktu terpakai">Waktu: 00:00</span>
      <span class="user-result-pill" id="user-result-{n}">Belum dijawab</span>
      <button type="button" class="btn-reveal" id="btn-reveal-{n}" onclick="revealAnswer({n})" title="Buka kunci jawaban (V)">&#128065; Reveal Kunci Jawaban</button>
      <span class="ans-pill" id="ans-pill-{n}" style="display:none">Kunci: {ans}</span>
    </div>
  </div>

  <div class="a-grid">
    <div class="a-col">
      <div class="card steps-card">
        <div class="card-title"><span>1. Penjelasan Cara Mengerjakan (Mentor)</span><span>{orig_lbl}</span></div>
        {steps_html}
      </div>
      <div class="card profile" id="profile-card-{n}">
        <div class="card-title"><span>2. Profil Jawaban</span><span id="profile-key-lbl-{n}">Menunggu Reveal</span></div>
        <div id="profile-locked-{n}" class="locked-box">
          <div class="locked-msg">Jelaskan cara mengerjakan terlebih dahulu. Setelah siswa paham, klik <b>Reveal Kunci Jawaban</b> (atau tekan <b>V</b>) untuk mengecek hasilnya!</div>
          <button type="button" class="btn-reveal-lg" onclick="revealAnswer({n})">&#128065; Reveal Kunci Jawaban Sekarang</button>
        </div>
        <div id="profile-unlocked-{n}" style="display:none">
          <div class="profile-head">
            <div class="ans-big">{ans}</div>
            <div class="ans-opt-text">{ans_opt_text}</div>
          </div>
          <div class="concept-box"><b>Inti Pembahasan:</b> {q["key_concept"]}</div>
          {note_html}
        </div>
      </div>
    </div>
    <div class="a-col">
      <div class="card eval-card">
        <div class="card-title"><span>Analisis Opsi (A – E)</span><span id="eval-hdr-lbl-{n}">Terkunci sebelum Reveal</span></div>
        <div class="eval-list">{"".join(eval_rows)}</div>
      </div>
    </div>
  </div>

  <div class="slide-action-bar">
    <div class="sel-status" id="ans-hint-{n}">Tekan <b>V</b> untuk Reveal Kunci Jawaban, atau <b>&rarr;</b> untuk transisi ke soal berikutnya.</div>
    <div class="action-btns">
      <button type="button" class="btn-secondary" onclick="prevSlide()">&larr; Kembali ke Soal {n:02d}</button>
      <button type="button" class="btn-primary" onclick="nextSlide()">{next_lbl}</button>
    </div>
  </div>
</section>'''


def build_interactive_html():
    logo_uri = logo_data_uri()
    total_q = DECK_META["total_questions"]
    counts = {d: sum(1 for q in QUESTIONS if q["difficulty"] == d) for d in ("Easy", "Medium", "Hard")}

    slides_html = []
    cover_html = f'''<section class="slide-panel active cover-panel" id="slide-cover" data-slide-idx="0" data-type="cover">
  <div class="cover-card">
    <img class="cover-logo" src="{logo_uri}" alt="Ruangguru">
    <div class="cover-code">{DECK_META["code"]}</div>
    <h1 class="cover-h1">{DECK_META["subtitle"]}</h1>
    <div class="cover-sub">{DECK_META["title"]}</div>
    <div class="cover-divider"></div>
    <p class="cover-desc">{DECK_META["description"]}</p>
    <div class="cover-meta-row">
      <div class="cover-chip"><b>{counts["Easy"]} Easy &middot; {counts["Medium"]} Medium &middot; {counts["Hard"]} Hard</b></div>
      <div class="cover-chip"><b>35 dtk – 3 mnt</b> Timer Adaptif</div>
      <div class="cover-chip"><b>Mode Mentor</b> Reveal Jawaban Bertahap</div>
    </div>
    <div class="cover-actions">
      <button type="button" class="btn-start" id="btn-start-main" onclick="startQuiz()">Lihat Alur Sesi &amp; Mulai &rarr;</button>
      <button type="button" class="btn-outline" onclick="toggleDrawer(true)">Pilih Nomor Soal</button>
    </div>
    <div class="cover-hint">Pintasan: <b>&larr;/&rarr;</b> pindah &middot; <b>A–E</b> pilih opsi &middot; <b>Spasi</b> jeda &middot; <b>V</b> reveal kunci &middot; <b>R</b> reset &middot; <b>F</b> ragu</div>
  </div>
</section>'''
    slides_html.append(cover_html)
    slides_html.append(_build_flow_slide_html(1))

    idx = 2
    for q in QUESTIONS:
        slides_html.append(_build_transition_slide_html(q, idx))
        idx += 1
        slides_html.append(_build_question_slide_html(q, idx))
        idx += 1
        slides_html.append(_build_answer_slide_html(q, idx))
        idx += 1

    summary_idx = idx
    summary_html = f'''<section class="slide-panel" id="slide-summary" data-slide-idx="{summary_idx}" data-type="summary">
  <div class="summary-card">
    <div class="badge badge-q" style="margin-bottom:8px">RINGKASAN HASIL &amp; ANALITIK</div>
    <h2 class="summary-title">Evaluasi Pengerjaan Bank Soal</h2>
    <p class="summary-sub">{DECK_META["title"]} ({DECK_META["code"]})</p>
    <div class="summary-stats">
      <div class="stat-box ok"><div class="stat-num" id="sum-correct">0</div><div class="stat-lbl">Jawaban Benar</div></div>
      <div class="stat-box no"><div class="stat-num" id="sum-wrong">0</div><div class="stat-lbl">Kurang Tepat</div></div>
      <div class="stat-box mut"><div class="stat-num" id="sum-unanswered">{total_q}</div><div class="stat-lbl">Belum Dijawab</div></div>
      <div class="stat-box teal"><div class="stat-num" id="sum-score">0%</div><div class="stat-lbl">Skor Akurasi</div></div>
      <div class="stat-box"><div class="stat-num" id="sum-time">00:00</div><div class="stat-lbl">Total Waktu (<span id="sum-avg">0d</span>/soal)</div></div>
    </div>
    <div class="tier-breakdown" id="tier-breakdown"></div>
    <div class="summary-grid" id="summary-grid"></div>
    <div class="summary-actions">
      <button type="button" class="btn-secondary" onclick="goToSlide(0)">Kembali ke Cover</button>
      <button type="button" class="btn-secondary" onclick="copyResults()">Salin Rekap Hasil</button>
      <button type="button" class="btn-primary" onclick="resetAllQuiz()">Ulangi Semua Soal</button>
    </div>
  </div>
</section>'''
    slides_html.append(summary_html)

    q_meta_json = json.dumps([
        {
            "num": q["num"],
            "orig": q.get("orig_num", q["num"]),
            "answer": q["answer"],
            "duration": q["duration_sec"],
            "difficulty": q["difficulty"],
            "category": q["category"],
        }
        for q in QUESTIONS
    ], ensure_ascii=False)

    css = """
:root {
  --bg: #FFFFFF;
  --surface: #F8FAFC;
  --ink: #0F172A;
  --ink-2: #334155;
  --muted: #64748B;
  --line: #E2E8F0;
  --line-soft: #F1F5F9;
  --teal: #00A8B5;
  --teal-dark: #0E7490;
  --teal-soft: #F0FDFA;
  --teal-border: #99F6E4;
  --green: #059669;
  --green-soft: #ECFDF5;
  --green-border: #A7F3D0;
  --red: #DC2626;
  --red-soft: #FEF2F2;
  --red-border: #FECACA;
  --amber: #D97706;
  --amber-soft: #FFFBEB;
  --amber-border: #FDE68A;
  --amber-ink: #92400E;
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  min-height: 100vh;
  background: #FFFFFF;
  color: var(--ink);
  font-family: "Segoe UI", "Inter", system-ui, -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}
button:focus-visible { outline: 2.5px solid var(--teal); outline-offset: 2px; }
.app-shell { min-height: 100vh; display: flex; flex-direction: column; background: #FFFFFF; }

/* Global Top Bar & Deck Progress */
.topbar {
  position: sticky; top: 0; z-index: 30; height: 52px;
  background: rgba(255,255,255,0.97); backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
  display: flex; align-items: center; justify-content: space-between; padding: 0 20px; gap: 10px;
}
.deck-progress-track { position: sticky; top: 52px; z-index: 29; width: 100%; height: 3px; background: var(--line-soft); }
.deck-progress-fill { height: 100%; width: 0%; background: var(--teal); transition: width 0.25s ease; }
.topbar-left { display: flex; align-items: center; gap: 11px; min-width: 0; }
.topbar-logo { height: 23px; width: auto; cursor: pointer; }
.topbar-title { font-size: 12.5px; font-weight: 700; color: var(--ink-2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.topbar-right { display: flex; align-items: center; gap: 6px; flex-shrink: 0; flex-wrap: wrap; }
.nav-btn {
  background: #FFFFFF; border: 1px solid var(--line); color: var(--ink-2);
  border-radius: 8px; padding: 5px 9px; font-size: 11.5px; font-weight: 600; cursor: pointer;
  transition: all .15s ease; text-decoration: none; display: inline-flex; align-items: center; gap: 4px;
}
.nav-btn:hover { border-color: var(--teal); color: var(--teal-dark); background: var(--teal-soft); }
.nav-btn.is-active { background: var(--teal-soft); border-color: var(--teal); color: var(--teal-dark); }
.slide-counter { font-size: 12px; font-weight: 700; color: var(--muted); padding: 0 4px; font-variant-numeric: tabular-nums; }

/* Main Stage */
.stage {
  flex: 1; display: flex; justify-content: center; align-items: stretch;
  padding: 14px 22px 18px; background: #FFFFFF;
}
.slide-panel { display: none; width: 100%; max-width: 1180px; background: #FFFFFF; flex-direction: column; gap: 10px; }
.slide-panel.active { display: flex; }

/* Cover */
.cover-panel { justify-content: center; align-items: center; min-height: calc(100vh - 96px); }
.cover-card {
  width: 100%; max-width: 760px; background: #FFFFFF; border: 1px solid var(--line);
  border-radius: 18px; padding: 38px 40px; text-align: center;
  box-shadow: 0 10px 30px rgba(15, 23, 42, 0.04);
}
.cover-logo { height: 68px; width: auto; display: block; margin: 0 auto 18px; }
.cover-code {
  display: inline-block; padding: 4px 14px; border-radius: 999px; background: var(--surface);
  border: 1px solid var(--line); color: var(--muted); font-size: 11.5px; font-weight: 700;
  letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 12px;
}
.cover-h1 { margin: 0 0 6px; font-size: clamp(26px, 3vw, 34px); font-weight: 800; color: var(--ink); letter-spacing: -0.02em; line-height: 1.15; }
.cover-sub { font-size: 17.5px; font-weight: 600; color: var(--teal); margin-bottom: 16px; }
.cover-divider { width: 72px; height: 3px; background: var(--teal); border-radius: 999px; margin: 0 auto 14px; opacity: 0.8; }
.cover-desc { margin: 0 0 20px; font-size: 14px; color: var(--muted); }
.cover-meta-row { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }
.cover-chip { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 7px 13px; font-size: 12.5px; color: var(--ink-2); }
.cover-chip b { color: var(--ink); }
.cover-actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }
.btn-start {
  background: var(--teal); color: #FFFFFF; border: none; border-radius: 10px;
  padding: 12px 24px; font-size: 14.5px; font-weight: 700; cursor: pointer;
  box-shadow: 0 4px 12px rgba(0, 168, 181, 0.22); transition: all .15s ease;
}
.btn-start:hover { background: var(--teal-dark); transform: translateY(-1px); }
.btn-outline {
  background: #FFFFFF; color: var(--ink-2); border: 1px solid var(--line);
  border-radius: 10px; padding: 12px 20px; font-size: 14px; font-weight: 600; cursor: pointer;
}
.btn-outline:hover { border-color: var(--teal); color: var(--teal-dark); }
.cover-hint { margin-top: 18px; font-size: 12px; color: var(--muted); }

/* Flow Slide */
.flow-panel { justify-content: center; min-height: calc(100vh - 96px); }
.flow-wrap { display: flex; flex-direction: column; gap: 18px; }
.flow-hero { text-align: center; }
.flow-hero h2 { margin: 0 0 6px; font-size: clamp(22px, 2.4vw, 28px); font-weight: 800; }
.flow-hero p { margin: 0; color: var(--muted); font-size: 14.5px; }
.flow-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.flow-card {
  background: #FFFFFF; border: 1px solid var(--line); border-top: 4px solid var(--teal);
  border-radius: 13px; padding: 18px 16px; display: flex; flex-direction: column; gap: 9px;
}
.flow-card.acc-blue { border-top-color: #0284C7; }
.flow-card.acc-amber { border-top-color: #D97706; }
.flow-card.acc-green { border-top-color: #059669; }
.flow-num {
  display: inline-flex; align-items: center; justify-content: center;
  width: 32px; height: 32px; border-radius: 8px; background: var(--surface);
  border: 1px solid var(--line); font-size: 13px; font-weight: 800;
}
.flow-title { font-size: 15px; font-weight: 800; line-height: 1.3; color: var(--ink); }
.flow-desc { font-size: 13px; line-height: 1.48; color: var(--ink-2); }
.flow-note {
  background: var(--surface); border: 1px solid var(--line); border-radius: 10px;
  padding: 11px 16px; text-align: center; font-size: 13.5px; color: var(--ink-2);
}
.flow-actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }

/* Transition Slide */
.trans-panel { justify-content: center; align-items: center; min-height: calc(100vh - 96px); }
.trans-card {
  width: 100%; max-width: 780px; background: #FFFFFF; border: 1px solid var(--line);
  border-top: 5px solid var(--teal); border-radius: 18px; padding: 42px 38px; text-align: center;
  box-shadow: 0 10px 28px rgba(15, 23, 42, 0.04);
}
.trans-card.diff-medium { border-top-color: #0284C7; }
.trans-card.diff-hard { border-top-color: #D97706; }
.trans-pills { display: inline-flex; gap: 8px; align-items: center; margin-bottom: 18px; }
.trans-h1 { margin: 0 0 12px; font-size: clamp(24px, 2.8vw, 33px); font-weight: 800; color: var(--ink); line-height: 1.2; }
.trans-sub { margin: 0 auto 22px; max-width: 600px; font-size: 15.5px; color: var(--ink-2); line-height: 1.5; }
.trans-meta {
  display: inline-flex; flex-wrap: wrap; justify-content: center; gap: 10px;
  background: var(--surface); border: 1px solid var(--line); border-radius: 999px;
  padding: 7px 18px; font-size: 13px; color: var(--muted); margin-bottom: 26px;
}
.trans-meta b { color: var(--ink); }
.trans-actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }

/* Meta & Badges */
.q-top-meta { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px; }
.meta-pills { display: flex; align-items: center; flex-wrap: wrap; gap: 7px; }
.badge { display: inline-flex; align-items: center; padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 800; letter-spacing: 0.04em; }
.badge-q { background: var(--teal-soft); color: var(--teal-dark); border: 1px solid var(--teal-border); }
.badge-a { background: var(--green-soft); color: #047857; border: 1px solid var(--green-border); }
.badge-diff { background: var(--surface); color: var(--ink-2); border: 1px solid var(--line); font-weight: 700; }
.badge-diff.diff-easy { background: #F0FDF4; color: #15803D; border-color: #BBF7D0; }
.badge-diff.diff-medium { background: #F0F9FF; color: #0369A1; border-color: #BAE6FD; }
.badge-diff.diff-hard { background: #FFFBEB; color: #B45309; border-color: #FDE68A; }
.cat-label { font-size: 12.5px; font-weight: 600; color: var(--muted); }

/* Timer */
.timer-controls { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.timer-pill {
  display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px;
  border-radius: 999px; background: var(--surface); border: 1.5px solid var(--line);
  font-variant-numeric: tabular-nums; font-weight: 800; font-size: 13.5px; color: var(--ink);
}
.timer-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--teal); }
.timer-pill.warn { background: var(--amber-soft); border-color: var(--amber-border); color: var(--amber-ink); }
.timer-pill.warn .timer-dot { background: var(--amber); }
.timer-pill.danger { background: var(--red-soft); border-color: var(--red-border); color: var(--red); animation: pulse 1s infinite; }
.timer-pill.danger .timer-dot { background: var(--red); }
.timer-pill.paused { opacity: 0.78; }
.timer-pill.paused .timer-dot { background: var(--muted); animation: none; }
@keyframes pulse { 0%,100% { transform: scale(1); } 50% { transform: scale(1.03); } }
.tbtn {
  background: #FFFFFF; border: 1px solid var(--line); color: var(--ink-2);
  border-radius: 8px; padding: 5px 9px; font-size: 11.5px; font-weight: 600; cursor: pointer;
}
.tbtn:hover { border-color: var(--teal); color: var(--teal-dark); background: var(--teal-soft); }
.flag-btn.flagged { background: var(--amber-soft); border-color: var(--amber-border); color: var(--amber-ink); font-weight: 700; }
.timer-bar-track { width: 100%; height: 4px; background: var(--line-soft); border-radius: 999px; overflow: hidden; }
.timer-bar-fill { height: 100%; background: var(--teal); border-radius: 999px; transition: width 0.35s linear, background-color 0.25s ease; }
.timer-bar-fill.warn { background: var(--amber); }
.timer-bar-fill.danger { background: var(--red); }

/* Question Content */
.q-layout { display: flex; flex-direction: column; gap: 10px; }
.q-layout.with-visual { display: grid; grid-template-columns: 1.05fr 0.95fr; gap: 16px; align-items: start; }
.q-stem-card {
  background: #FFFFFF; border: 1px solid var(--line); border-left: 4px solid var(--teal);
  border-radius: 12px; padding: 15px 19px;
}
.q-stem { font-size: clamp(13.5px, 1.15vw, 15px); line-height: 1.5; color: var(--ink); }
.q-prompt { margin-top: 10px; font-size: clamp(14px, 1.2vw, 15.5px); font-weight: 700; color: var(--ink); line-height: 1.42; }
.q-visual-wrap { margin-top: 10px; }
.q-ol { margin: 6px 0 0; padding-left: 20px; }
.q-ol li { margin-bottom: 3px; }
.eq-box {
  margin: 12px auto 4px; display: block; width: fit-content; padding: 9px 20px;
  background: var(--surface); border: 1px solid var(--line); border-radius: 10px; font-size: 19px; font-weight: 700;
}
.q-tbl { width: 100%; border-collapse: collapse; font-size: 13.5px; margin-top: 8px; }
.q-tbl th { background: var(--surface); padding: 7px 10px; border: 1px solid var(--line); font-weight: 700; }
.q-tbl td { padding: 7px 10px; border: 1px solid var(--line); text-align: center; background: #FFFFFF; }

.opts-list { display: flex; flex-direction: column; gap: 8px; }
.opt-btn {
  width: 100%; text-align: left; display: flex; align-items: center; gap: 12px;
  background: #FFFFFF; border: 1.5px solid var(--line); border-radius: 10px;
  padding: 10px 14px; cursor: pointer; transition: all .15s ease; font-family: inherit;
}
.opt-btn:hover:not(:disabled) { border-color: var(--teal); background: var(--teal-soft); }
.opt-btn.selected { border-color: var(--teal); background: var(--teal-soft); box-shadow: 0 0 0 3px rgba(0, 168, 181, 0.12); }
.opt-btn.is-correct { border-color: var(--green); background: var(--green-soft); box-shadow: 0 0 0 3px rgba(5, 150, 105, 0.14); }
.opt-btn.is-wrong { border-color: var(--red); background: var(--red-soft); box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.12); }
.opt-btn:disabled { cursor: default; }
.opt-key {
  flex: 0 0 29px; height: 29px; border-radius: 50%; background: var(--surface);
  border: 1px solid #CBD5E1; color: var(--ink-2); font-weight: 800; font-size: 13px;
  display: flex; align-items: center; justify-content: center;
}
.opt-btn.selected .opt-key { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }
.opt-btn.is-correct .opt-key { background: var(--green); border-color: var(--green); color: #FFFFFF; }
.opt-btn.is-wrong .opt-key { background: var(--red); border-color: var(--red); color: #FFFFFF; }
.opt-txt { flex: 1; font-size: clamp(13px, 1.1vw, 14.5px); line-height: 1.4; color: var(--ink); }
.opt-check-hint { font-size: 11px; font-weight: 700; color: var(--muted); opacity: 0; transition: opacity .15s; flex-shrink: 0; }
.opt-btn:hover .opt-check-hint, .opt-btn.selected .opt-check-hint, .opt-btn.is-correct .opt-check-hint, .opt-btn.is-wrong .opt-check-hint { opacity: 1; color: var(--teal-dark); }
.opt-btn.is-correct .opt-check-hint { color: #047857; }
.opt-btn.is-wrong .opt-check-hint { color: var(--red); }

/* Inline Explanation Panel */
.inline-explain-card {
  background: #FFFFFF; border: 1px solid var(--line); border-left: 4px solid var(--green);
  border-radius: 12px; padding: 13px 16px;
}
.inline-explain-head {
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px; margin-bottom: 9px;
}
.verdict-pill {
  display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px; border-radius: 999px;
  font-size: 12.5px; font-weight: 800;
}
.verdict-pill.ok { background: var(--green-soft); color: #047857; border: 1px solid var(--green-border); }
.verdict-pill.no { background: var(--red-soft); color: var(--red); border: 1px solid var(--red-border); }
.inline-steps-list { display: flex; flex-direction: column; gap: 6px; }
.inline-step {
  background: var(--surface); border: 1px solid var(--line-soft); border-radius: 8px;
  padding: 8px 11px; font-size: 13px; line-height: 1.44; color: var(--ink-2);
}

/* Action Bar */
.slide-action-bar {
  margin-top: auto; padding-top: 10px; border-top: 1px solid var(--line-soft);
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
}
.sel-status { font-size: 12.5px; color: var(--muted); }
.action-btns { display: flex; gap: 9px; }
.btn-primary {
  background: var(--teal); color: #FFFFFF; border: none; border-radius: 9px;
  padding: 9px 17px; font-size: 13px; font-weight: 700; cursor: pointer;
}
.btn-primary:hover:not(:disabled) { background: var(--teal-dark); }
.btn-primary:disabled { background: #CBD5E1; color: #FFFFFF; cursor: not-allowed; }
.btn-next-q {
  background: var(--green); color: #FFFFFF; border: none; border-radius: 9px;
  padding: 9px 18px; font-size: 13px; font-weight: 700; cursor: pointer;
}
.btn-next-q:hover { background: #047857; }
.btn-secondary {
  background: #FFFFFF; color: var(--ink-2); border: 1px solid var(--line); border-radius: 9px;
  padding: 9px 15px; font-size: 13px; font-weight: 600; cursor: pointer;
}
.btn-secondary:hover { border-color: var(--teal); color: var(--teal-dark); }

/* Answer & Reveal Slide */
.ans-status-group { display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
.elapsed-pill {
  padding: 4px 10px; border-radius: 999px; font-size: 11.5px; font-weight: 700;
  background: var(--surface); color: var(--muted); border: 1px solid var(--line); font-variant-numeric: tabular-nums;
}
.user-result-pill {
  padding: 4px 11px; border-radius: 999px; font-size: 11.5px; font-weight: 700;
  background: var(--surface); color: var(--muted); border: 1px solid var(--line);
}
.user-result-pill.is-ok { background: var(--green-soft); color: #047857; border-color: var(--green-border); }
.user-result-pill.is-no { background: var(--red-soft); color: var(--red); border-color: var(--red-border); }
.btn-reveal {
  background: var(--ink); color: #FFFFFF; border: none; border-radius: 999px;
  padding: 5px 13px; font-size: 12px; font-weight: 700; cursor: pointer;
}
.btn-reveal:hover { background: var(--teal-dark); }
.btn-reveal-lg {
  margin-top: 8px; background: var(--green); color: #FFFFFF; border: none; border-radius: 9px;
  padding: 9px 15px; font-size: 13px; font-weight: 700; cursor: pointer; width: 100%;
}
.btn-reveal-lg:hover { background: #047857; }
.locked-box {
  background: var(--surface); border: 1px dashed #CBD5E1; border-radius: 9px;
  padding: 11px 13px; font-size: 12.5px; color: var(--ink-2); line-height: 1.45;
}
.ans-pill {
  background: var(--green); color: #FFFFFF; font-size: 12px; font-weight: 800; padding: 4px 13px; border-radius: 999px;
}
.a-grid { display: grid; grid-template-columns: 0.94fr 1.06fr; gap: 14px; align-items: start; }
.a-col { display: flex; flex-direction: column; gap: 10px; }
.card { background: #FFFFFF; border: 1px solid var(--line); border-radius: 12px; padding: 13px 16px; }
.card.profile { border-top: 4px solid var(--line); }
.card.profile.is-revealed { border-top-color: var(--green); }
.card-title {
  font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--muted); margin: 0 0 8px; display: flex; justify-content: space-between;
}
.profile-head { display: flex; align-items: flex-start; gap: 11px; margin-bottom: 8px; }
.ans-big {
  flex: 0 0 36px; height: 36px; border-radius: 9px; background: var(--green); color: #FFFFFF;
  font-size: 17px; font-weight: 800; display: flex; align-items: center; justify-content: center;
}
.ans-opt-text { font-size: 14px; font-weight: 700; color: var(--ink); line-height: 1.38; }
.concept-box {
  background: var(--surface); border-left: 3.5px solid var(--teal); border-radius: 6px;
  padding: 8px 11px; font-size: 13px; line-height: 1.42; color: var(--ink-2);
}
.note-box {
  margin-top: 8px; background: var(--amber-soft); border: 1px solid var(--amber-border);
  border-radius: 6px; padding: 7px 10px; font-size: 12px; line-height: 1.38; color: var(--amber-ink);
}
.steps-card { display: flex; flex-direction: column; gap: 8px; }
.step-item { background: var(--surface); border: 1px solid var(--line-soft); border-radius: 8px; padding: 9px 12px; }
.step-lbl { font-size: 12px; font-weight: 800; color: var(--teal-dark); margin-bottom: 3px; }
.step-body { font-size: 13px; line-height: 1.44; color: var(--ink-2); }
.mut-note { display: inline-block; margin-top: 3px; color: var(--muted); font-size: 11.5px; }

.eval-list { display: flex; flex-direction: column; gap: 7px; }
.eval-row {
  display: flex; align-items: flex-start; gap: 10px; padding: 8px 11px;
  border-radius: 9px; border: 1px solid var(--line); background: #FFFFFF;
}
.eval-row.is-correct { background: var(--green-soft); border-color: var(--green-border); }
.eval-row.is-user-wrong { background: var(--red-soft); border-color: var(--red-border); }
.eval-key {
  flex: 0 0 24px; height: 24px; border-radius: 50%; background: var(--surface);
  border: 1px solid #CBD5E1; color: var(--ink-2); font-weight: 800; font-size: 12px;
  display: flex; align-items: center; justify-content: center; margin-top: 2px;
}
.eval-row.is-correct .eval-key { background: var(--green); border-color: var(--green); color: #FFFFFF; }
.eval-row.is-user-wrong .eval-key { background: var(--red); border-color: var(--red); color: #FFFFFF; }
.eval-content { flex: 1; min-width: 0; }
.eval-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; margin-bottom: 2px; }
.eval-opt-short { font-size: 12.5px; font-weight: 700; color: var(--ink); line-height: 1.32; }
.eval-tags { display: flex; align-items: center; gap: 4px; flex-shrink: 0; }
.user-picked-tag {
  font-size: 9.5px; font-weight: 800; padding: 2px 7px; border-radius: 999px;
  background: #E0F2FE; color: #0369A1; text-transform: uppercase;
}
.eval-tag {
  font-size: 9.5px; font-weight: 800; padding: 2px 7px; border-radius: 999px;
  text-transform: uppercase; letter-spacing: 0.04em;
}
.eval-tag.ok { background: var(--green); color: #FFFFFF; }
.eval-tag.no { background: var(--surface); color: var(--muted); border: 1px solid var(--line); }
.eval-tag.hidden { display: none; }
.eval-why { font-size: 12.5px; line-height: 1.38; color: var(--ink-2); }
.eval-why.hidden { display: none; }

/* Fractions */
.frac { display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; margin: 0 3px; line-height: 1.05; font-size: 0.88em; }
.frac .fn { border-bottom: 1.4px solid currentColor; padding: 0 3px 1px; }
.frac .fd { padding: 1px 3px 0; }

/* Summary */
.summary-card { background: #FFFFFF; border: 1px solid var(--line); border-radius: 16px; padding: 24px 26px; text-align: center; }
.summary-title { margin: 0 0 4px; font-size: 22px; font-weight: 800; }
.summary-sub { margin: 0 0 16px; color: var(--muted); font-size: 13.5px; }
.summary-stats { display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin-bottom: 14px; }
.stat-box { background: var(--surface); border: 1px solid var(--line); border-radius: 11px; padding: 11px 10px; }
.stat-box.ok { background: var(--green-soft); border-color: var(--green-border); }
.stat-box.no { background: var(--red-soft); border-color: var(--red-border); }
.stat-box.teal { background: var(--teal-soft); border-color: var(--teal-border); }
.stat-num { font-size: 22px; font-weight: 800; font-variant-numeric: tabular-nums; }
.stat-lbl { font-size: 11.5px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.tier-breakdown { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-bottom: 16px; text-align: left; }
.tier-card { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; }
.tier-card-top { display: flex; justify-content: space-between; font-size: 12.5px; font-weight: 700; margin-bottom: 6px; }
.tier-bar-bg { height: 6px; background: var(--line); border-radius: 999px; overflow: hidden; }
.tier-bar-fill { height: 100%; border-radius: 999px; background: var(--teal); }
.summary-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(136px, 1fr)); gap: 8px; margin-bottom: 18px; text-align: left; }
.sum-cell {
  border: 1px solid var(--line); border-radius: 9px; padding: 7px 10px; background: #FFFFFF;
  cursor: pointer; font-size: 11.5px; display: flex; justify-content: space-between; align-items: center; gap: 4px;
}
.sum-cell:hover { border-color: var(--teal); }
.sum-cell.ok { background: var(--green-soft); border-color: var(--green-border); }
.sum-cell.no { background: var(--red-soft); border-color: var(--red-border); }
.sum-cell.flagged { box-shadow: inset 0 0 0 1.5px var(--amber); }
.summary-actions { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; }

/* Question Navigator Drawer */
.drawer-backdrop {
  display: none; position: fixed; inset: 0; z-index: 50;
  background: rgba(15, 23, 42, 0.25); backdrop-filter: blur(2px); justify-content: flex-end;
}
.drawer-backdrop.open { display: flex; }
.drawer {
  width: 400px; max-width: 92vw; height: 100%; background: #FFFFFF;
  border-left: 1px solid var(--line); padding: 16px 18px; overflow-y: auto;
  display: flex; flex-direction: column; gap: 10px;
}
.drawer-head { display: flex; align-items: center; justify-content: space-between; padding-bottom: 8px; border-bottom: 1px solid var(--line); }
.drawer-head h3 { margin: 0; font-size: 15.5px; }
.drawer-filters { display: flex; gap: 5px; flex-wrap: wrap; }
.fbtn {
  background: var(--surface); border: 1px solid var(--line); color: var(--ink-2);
  border-radius: 999px; padding: 4px 10px; font-size: 11px; font-weight: 700; cursor: pointer;
}
.fbtn.active { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }
.drawer-group-hdr {
  font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--muted); padding: 6px 4px 2px; border-bottom: 1px solid var(--line-soft);
}
.drawer-list { display: flex; flex-direction: column; gap: 6px; }
.drawer-item {
  border: 1px solid var(--line); border-radius: 9px; padding: 8px 11px; background: #FFFFFF;
  cursor: pointer; text-align: left; display: flex; justify-content: space-between; align-items: center; gap: 8px;
}
.drawer-item:hover { border-color: var(--teal); background: var(--teal-soft); }
.drawer-item-title { font-size: 12.5px; font-weight: 700; color: var(--ink); }
.drawer-item-sub { font-size: 11px; color: var(--muted); }
.drawer-badge {
  font-size: 10.5px; font-weight: 800; padding: 3px 8px; border-radius: 999px;
  background: var(--surface); color: var(--muted); border: 1px solid var(--line); flex-shrink: 0;
}
.drawer-badge.ok { background: var(--green-soft); color: #047857; border-color: var(--green-border); }
.drawer-badge.no { background: var(--red-soft); color: var(--red); border-color: var(--red-border); }

.toast {
  position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%);
  background: var(--ink); color: #FFFFFF; padding: 9px 16px; border-radius: 999px;
  font-size: 12.5px; font-weight: 600; z-index: 60; opacity: 0; pointer-events: none; transition: opacity .2s ease;
}
.toast.show { opacity: 1; }

@media (max-width: 960px) {
  .flow-grid { grid-template-columns: repeat(2, 1fr); }
  .q-layout.with-visual, .a-grid, .tier-breakdown { grid-template-columns: 1fr; }
  .summary-stats { grid-template-columns: repeat(2, 1fr); }
  .topbar-title { display: none; }
}
@media (max-width: 600px) {
  .flow-grid { grid-template-columns: 1fr; }
}
/* TV Mode Scaling */
body.tv-mode .slide-panel { max-width: 1360px; }
body.tv-mode .q-stem { font-size: 18px; line-height: 1.54; }
body.tv-mode .q-prompt { font-size: 18.5px; }
body.tv-mode .opt-txt { font-size: 17px; }
body.tv-mode .inline-step, body.tv-mode .concept-box { font-size: 15.5px; line-height: 1.5; }

@media print {
  .topbar, .deck-progress-track, .slide-action-bar, .timer-controls, .drawer-backdrop, .toast { display: none !important; }
  .slide-panel.active { display: flex !important; }
}
"""

    js = f"""
const Q_META = {q_meta_json};
const TOTAL_SLIDES = {summary_idx + 1};
const STORAGE_KEY = "{DECK_META['code']}_mentor_v4";

let currentIdx = 0;
let soundEnabled = true;
let autoTimer = true;
let stagedReveal = true;
let tvMode = false;
let drawerFilter = "All";
let activeTimerId = null;

const state = {{}};
function initDefaultState() {{
  Q_META.forEach(q => {{
    state[q.num] = {{
      selected: null,
      submitted: false,
      remaining: q.duration,
      duration: q.duration,
      elapsed: 0,
      answer: q.answer,
      running: false,
      timedOut: false,
      flagged: false,
      revealed: false
    }};
  }});
}}
initDefaultState();

function qSlideIdx(qNum) {{ return 3 + (qNum - 1) * 3; }}
function transSlideIdx(qNum) {{ return 2 + (qNum - 1) * 3; }}

function saveState() {{
  try {{
    const payload = {{ currentIdx, soundEnabled, autoTimer, stagedReveal, tvMode, q: {{}} }};
    Q_META.forEach(m => {{
      const s = state[m.num];
      payload.q[m.num] = {{
        selected: s.selected,
        submitted: s.submitted,
        remaining: s.remaining,
        duration: s.duration,
        elapsed: s.elapsed,
        timedOut: s.timedOut,
        flagged: s.flagged,
        revealed: s.revealed
      }};
    }});
    localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
  }} catch (e) {{}}
}}

function loadState() {{
  try {{
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return;
    const saved = JSON.parse(raw);
    if (typeof saved.soundEnabled === "boolean") soundEnabled = saved.soundEnabled;
    if (typeof saved.autoTimer === "boolean") autoTimer = saved.autoTimer;
    if (typeof saved.stagedReveal === "boolean") stagedReveal = saved.stagedReveal;
    if (typeof saved.tvMode === "boolean") tvMode = saved.tvMode;
    if (saved.q) {{
      Q_META.forEach(m => {{
        const sq = saved.q[m.num];
        if (!sq) return;
        state[m.num].selected = sq.selected || null;
        state[m.num].submitted = Boolean(sq.submitted);
        if (typeof sq.remaining === "number") state[m.num].remaining = sq.remaining;
        if (typeof sq.duration === "number") state[m.num].duration = sq.duration;
        if (typeof sq.elapsed === "number") state[m.num].elapsed = sq.elapsed;
        state[m.num].timedOut = Boolean(sq.timedOut);
        state[m.num].flagged = Boolean(sq.flagged);
        state[m.num].revealed = Boolean(sq.revealed);
      }});
    }}
    if (typeof saved.currentIdx === "number" && saved.currentIdx >= 0 && saved.currentIdx < TOTAL_SLIDES) {{
      currentIdx = saved.currentIdx;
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

function stopActiveTimer() {{
  if (activeTimerId !== null) {{
    clearInterval(activeTimerId);
    activeTimerId = null;
  }}
  Q_META.forEach(q => {{ state[q.num].running = false; }});
}}

function beepTimeout() {{
  if (!soundEnabled) return;
  try {{
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = "sine";
    osc.frequency.setValueAtTime(660, ctx.currentTime);
    osc.frequency.setValueAtTime(880, ctx.currentTime + 0.14);
    gain.gain.setValueAtTime(0.08, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.35);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start();
    osc.stop(ctx.currentTime + 0.36);
  }} catch (e) {{}}
}}

function fmtClock(sec) {{
  const s = Math.max(0, Math.floor(sec));
  const m = Math.floor(s / 60);
  const r = s % 60;
  return String(m).padStart(2, "0") + ":" + String(r).padStart(2, "0");
}}

function renderTimerUI(qNum) {{
  const st = state[qNum];
  const clock = document.getElementById("timer-clock-" + qNum);
  const pill = document.getElementById("timer-pill-" + qNum);
  const bar = document.getElementById("timer-bar-" + qNum);
  const toggleBtn = document.getElementById("btn-toggle-" + qNum);
  const flagBtn = document.getElementById("btn-flag-" + qNum);
  if (flagBtn) {{
    flagBtn.classList.toggle("flagged", st.flagged);
    flagBtn.innerHTML = st.flagged ? "&#9873; Ditandai" : "&#9873; Ragu";
  }}
  if (!clock || !pill || !bar || !toggleBtn) return;

  clock.textContent = st.remaining <= 0 ? "00:00 (Habis)" : fmtClock(st.remaining);
  const pct = Math.max(0, Math.min(100, (st.remaining / st.duration) * 100));
  bar.style.width = pct + "%";

  pill.classList.remove("warn", "danger", "paused");
  bar.classList.remove("warn", "danger");

  if (st.remaining <= 10) {{
    pill.classList.add("danger");
    bar.classList.add("danger");
  }} else if (st.remaining <= 20) {{
    pill.classList.add("warn");
    bar.classList.add("warn");
  }}
  if (!st.running && st.remaining > 0) {{
    pill.classList.add("paused");
  }}
  toggleBtn.textContent = st.remaining <= 0 ? "Habis" : (st.running ? "Jeda" : (st.elapsed === 0 && !autoTimer ? "Mulai" : "Lanjut"));
}}

function startTimer(qNum) {{
  stopActiveTimer();
  const st = state[qNum];
  if (st.remaining <= 0) {{
    renderTimerUI(qNum);
    return;
  }}
  st.running = true;
  renderTimerUI(qNum);
  activeTimerId = setInterval(() => {{
    if (!st.running) return;
    st.remaining -= 1;
    st.elapsed += 1;
    if (st.remaining <= 0) {{
      st.remaining = 0;
      st.running = false;
      st.timedOut = true;
      stopActiveTimer();
      beepTimeout();
      const statusEl = document.getElementById("sel-status-" + qNum);
      if (statusEl && !st.selected) {{
        statusEl.innerHTML = '<b style="color:#0E7490">Waktu habis!</b> Siswa sudah berusaha menjawab &mdash; lanjut ke penjelasan mentor untuk membahas caranya.';
      }}
    }}
    renderTimerUI(qNum);
    saveState();
  }}, 1000);
}}

function toggleTimer(qNum) {{
  const st = state[qNum];
  if (st.remaining <= 0) return;
  if (st.running) {{
    stopActiveTimer();
    renderTimerUI(qNum);
    saveState();
  }} else {{
    startTimer(qNum);
  }}
}}

function resetTimer(qNum) {{
  const st = state[qNum];
  const origDur = Q_META.find(m => m.num === qNum).duration;
  st.duration = origDur;
  st.remaining = origDur;
  st.elapsed = 0;
  st.timedOut = false;
  st.submitted = false;
  st.revealed = false;
  st.selected = null;
  syncQuestionView(qNum);
  syncAnswerView(qNum);
  startTimer(qNum);
  saveState();
}}

function addTime(qNum, extraSec) {{
  const st = state[qNum];
  st.remaining += extraSec;
  if (st.remaining > st.duration) st.duration = st.remaining;
  st.timedOut = false;
  if (!st.running && !st.submitted) startTimer(qNum);
  else renderTimerUI(qNum);
  saveState();
}}

function toggleFlag(qNum) {{
  state[qNum].flagged = !state[qNum].flagged;
  renderTimerUI(qNum);
  saveState();
  showToast(state[qNum].flagged ? "Soal " + String(qNum).padStart(2, "0") + " ditandai ragu-ragu" : "Tanda ragu-ragu dihapus");
}}

function selectOption(qNum, optKey) {{
  const st = state[qNum];
  if (st.submitted) return;
  st.selected = optKey;
  syncQuestionView(qNum);
  syncAnswerView(qNum);
  saveState();
}}

function submitAnswer(qNum) {{
  const st = state[qNum];
  if (!st.selected) return;
  st.submitted = true;
  st.revealed = true;
  stopActiveTimer();
  syncQuestionView(qNum);
  syncAnswerView(qNum);
  saveState();
  const explainCard = document.getElementById("inline-explain-" + qNum);
  if (explainCard) {{
    setTimeout(() => explainCard.scrollIntoView({{ behavior: "smooth", block: "nearest" }}), 60);
  }}
}}

function revealAnswer(qNum) {{
  state[qNum].revealed = true;
  syncAnswerView(qNum);
  saveState();
}}

function syncQuestionView(qNum) {{
  const st = state[qNum];
  const btns = document.querySelectorAll('.opt-btn[data-q="' + qNum + '"]');
  btns.forEach(btn => {{
    const k = btn.getAttribute("data-opt");
    const hint = btn.querySelector(".opt-check-hint");
    btn.classList.remove("selected", "is-correct", "is-wrong");
    btn.disabled = st.submitted;
    if (st.submitted) {{
      if (k === st.answer) {{
        btn.classList.add("is-correct");
        if (hint) hint.textContent = (k === st.selected) ? "✓ Benar (Pilihanmu)" : "✓ Jawaban Benar";
      }} else if (k === st.selected) {{
        btn.classList.add("is-wrong");
        if (hint) hint.textContent = "✗ Kurang Tepat";
      }} else if (hint) {{
        hint.textContent = "";
      }}
    }} else {{
      if (k === st.selected) {{
        btn.classList.add("selected");
        if (hint) hint.textContent = "Dipilih";
      }} else if (hint) {{
        hint.textContent = "Pilih";
      }}
    }}
  }});

  const submitBtn = document.getElementById("btn-submit-" + qNum);
  const nextBtn = document.getElementById("btn-next-q-" + qNum);
  const explainCard = document.getElementById("inline-explain-" + qNum);
  const verdictEl = document.getElementById("inline-verdict-" + qNum);
  const statusEl = document.getElementById("sel-status-" + qNum);

  if (submitBtn) {{
    submitBtn.style.display = st.submitted ? "none" : "inline-block";
    submitBtn.disabled = !st.selected;
    submitBtn.textContent = st.selected ? ("Jawab (Opsi " + st.selected + ")") : "Jawab";
  }}
  if (nextBtn) {{
    nextBtn.style.display = st.submitted ? "inline-block" : "none";
  }}
  if (explainCard) {{
    explainCard.style.display = st.submitted ? "block" : "none";
  }}
  if (verdictEl && st.submitted) {{
    verdictEl.classList.remove("ok", "no");
    if (st.selected === st.answer) {{
      verdictEl.classList.add("ok");
      verdictEl.textContent = "✓ Benar! Kunci Jawaban: Opsi " + st.answer;
    }} else {{
      verdictEl.classList.add("no");
      verdictEl.textContent = "✗ Kurang Tepat (Pilihan: " + st.selected + " · Jawaban Benar: Opsi " + st.answer + ")";
    }}
  }}
  if (statusEl) {{
    if (st.submitted) {{
      statusEl.innerHTML = 'Pembahasan ditampilkan. Klik tombol <b>Soal Selanjutnya</b> jika sudah siap lanjut.';
    }} else if (st.selected) {{
      statusEl.innerHTML = 'Opsi <b>' + st.selected + '</b> dipilih. Klik tombol <b>Jawab</b> untuk cek benar/salah dan lihat pembahasan.';
    }} else if (st.timedOut) {{
      statusEl.innerHTML = '<b style="color:#0E7490">Waktu habis!</b> Pilih salah satu opsi <b>A–E</b> lalu klik <b>Jawab</b>.';
    }} else {{
      statusEl.innerHTML = 'Pilih salah satu opsi <b>A–E</b>, lalu klik tombol <b>Jawab</b> untuk melihat hasil &amp; pembahasan.';
    }}
  }}
  renderTimerUI(qNum);
}}

function syncAnswerView(qNum) {{
  const st = state[qNum];
  const isRevealed = (!stagedReveal) || st.revealed;
  const resPill = document.getElementById("user-result-" + qNum);
  const elPill = document.getElementById("ans-elapsed-" + qNum);
  const revBtn = document.getElementById("btn-reveal-" + qNum);
  const ansPill = document.getElementById("ans-pill-" + qNum);
  const lockedBox = document.getElementById("profile-locked-" + qNum);
  const unlockedBox = document.getElementById("profile-unlocked-" + qNum);
  const profCard = document.getElementById("profile-card-" + qNum);
  const profKeyLbl = document.getElementById("profile-key-lbl-" + qNum);
  const evalHdrLbl = document.getElementById("eval-hdr-lbl-" + qNum);
  const hintEl = document.getElementById("ans-hint-" + qNum);

  if (elPill) elPill.textContent = "Waktu: " + fmtClock(st.elapsed);
  if (revBtn) revBtn.style.display = isRevealed ? "none" : "inline-block";
  if (ansPill) ansPill.style.display = isRevealed ? "inline-block" : "none";
  if (lockedBox) lockedBox.style.display = isRevealed ? "none" : "block";
  if (unlockedBox) unlockedBox.style.display = isRevealed ? "block" : "none";
  if (profCard) profCard.classList.toggle("is-revealed", isRevealed);
  if (profKeyLbl) profKeyLbl.textContent = isRevealed ? ("Kunci: Opsi " + st.answer) : "Menunggu Reveal";
  if (evalHdrLbl) evalHdrLbl.textContent = isRevealed ? "Pembahasan Lengkap" : "Terkunci sebelum Reveal";
  if (hintEl) {{
    hintEl.innerHTML = isRevealed
      ? "Kunci jawaban sudah dibuka. Tekan <b>&rarr;</b> untuk transisi ke soal berikutnya."
      : "Tekan <b>V</b> atau klik <b>Reveal Kunci Jawaban</b> setelah penjelasan cara mengerjakan dipahami.";
  }}

  ["A","B","C","D","E"].forEach(k => {{
    const row = document.getElementById("eval-row-" + qNum + "-" + k);
    const tag = document.getElementById("picked-tag-" + qNum + "-" + k);
    const evalTag = document.getElementById("eval-tag-" + qNum + "-" + k);
    const whyEl = document.getElementById("eval-why-" + qNum + "-" + k);
    if (!row || !tag) return;

    row.classList.remove("is-correct", "is-user-wrong");
    tag.style.display = "none";

    if (st.selected === k) {{
      tag.style.display = "inline-block";
    }}
    if (isRevealed) {{
      if (k === st.answer) row.classList.add("is-correct");
      else if (st.selected === k) row.classList.add("is-user-wrong");
      if (evalTag) evalTag.classList.remove("hidden");
      if (whyEl) whyEl.classList.remove("hidden");
    }} else {{
      if (evalTag) evalTag.classList.add("hidden");
      if (whyEl) whyEl.classList.add("hidden");
    }}
  }});

  if (!resPill) return;
  resPill.classList.remove("is-ok", "is-no");
  if (!st.selected) {{
    resPill.textContent = "Belum dijawab";
  }} else if (!isRevealed) {{
    resPill.textContent = "Jawaban Siswa: " + st.selected;
  }} else if (st.selected === st.answer) {{
    resPill.textContent = "Jawaban Siswa: " + st.selected + " (Benar)";
    resPill.classList.add("is-ok");
  }} else {{
    resPill.textContent = "Jawaban Siswa: " + st.selected + " (Kurang Tepat)";
    resPill.classList.add("is-no");
  }}
}}

function updateSummary() {{
  let ok = 0, no = 0, un = 0, totalElapsed = 0;
  const tierStats = {{ Easy: {{ ok: 0, tot: 0 }}, Medium: {{ ok: 0, tot: 0 }}, Hard: {{ ok: 0, tot: 0 }} }};
  const grid = document.getElementById("summary-grid");
  const tierBox = document.getElementById("tier-breakdown");
  if (!grid || !tierBox) return;
  grid.innerHTML = "";
  Q_META.forEach(q => {{
    const st = state[q.num];
    totalElapsed += st.elapsed;
    tierStats[q.difficulty].tot += 1;
    let cls = "";
    let lbl = "Kosong";
    if (!st.selected) {{
      un += 1;
    }} else if (st.selected === q.answer) {{
      ok += 1; tierStats[q.difficulty].ok += 1; cls = "ok"; lbl = st.selected + " ✓";
    }} else {{
      no += 1; cls = "no"; lbl = st.selected + " → " + q.answer;
    }}
    if (st.flagged) cls += " flagged";
    const cell = document.createElement("button");
    cell.type = "button";
    cell.className = "sum-cell " + cls;
    cell.innerHTML = "<span><b>#" + String(q.num).padStart(2, "0") + "</b> <small>(" + q.difficulty[0] + ")</small></span><span>" + lbl + "</span>";
    cell.onclick = () => goToSlide(qSlideIdx(q.num));
    grid.appendChild(cell);
  }});

  tierBox.innerHTML = "";
  ["Easy", "Medium", "Hard"].forEach(t => {{
    const ts = tierStats[t];
    const pct = ts.tot ? Math.round((ts.ok / ts.tot) * 100) : 0;
    const card = document.createElement("div");
    card.className = "tier-card";
    card.innerHTML = '<div class="tier-card-top"><span>' + t + '</span><span>' + ts.ok + ' / ' + ts.tot + ' (' + pct + '%)</span></div><div class="tier-bar-bg"><div class="tier-bar-fill" style="width:' + pct + '%"></div></div>';
    tierBox.appendChild(card);
  }});

  const answered = ok + no;
  document.getElementById("sum-correct").textContent = ok;
  document.getElementById("sum-wrong").textContent = no;
  document.getElementById("sum-unanswered").textContent = un;
  document.getElementById("sum-score").textContent = Math.round((ok / Q_META.length) * 100) + "%";
  document.getElementById("sum-time").textContent = fmtClock(totalElapsed);
  document.getElementById("sum-avg").textContent = answered ? Math.round(totalElapsed / answered) + "d" : "0d";
}}

function copyResults() {{
  let ok = 0, totalElapsed = 0;
  const lines = ["Rekap Hasil — {DECK_META['title']} ({DECK_META['code']})", ""];
  Q_META.forEach(q => {{
    const st = state[q.num];
    totalElapsed += st.elapsed;
    if (st.selected === q.answer) ok += 1;
    const status = !st.selected ? "Kosong" : (st.selected === q.answer ? "Benar (" + st.selected + ")" : "Salah (" + st.selected + " -> " + q.answer + ")");
    lines.push("Soal " + String(q.num).padStart(2, "0") + " [" + q.difficulty + "]: " + status + " | " + fmtClock(st.elapsed));
  }});
  lines.splice(1, 0, "Skor: " + ok + "/" + Q_META.length + " (" + Math.round((ok/Q_META.length)*100) + "%) | Total Waktu: " + fmtClock(totalElapsed));
  navigator.clipboard.writeText(lines.join("\\n")).then(() => showToast("Rekap hasil disalin ke clipboard")).catch(() => showToast("Gagal menyalin otomatis"));
}}

function goToSlide(idx, skipHash) {{
  const target = Math.max(0, Math.min(TOTAL_SLIDES - 1, idx));
  stopActiveTimer();
  document.querySelectorAll(".slide-panel").forEach(el => el.classList.remove("active"));
  const panel = document.querySelector('.slide-panel[data-slide-idx="' + target + '"]');
  if (!panel) return;
  panel.classList.add("active");
  currentIdx = target;
  document.getElementById("slide-counter").textContent = (target + 1) + " / " + TOTAL_SLIDES;
  document.getElementById("deck-progress-fill").style.width = ((target / (TOTAL_SLIDES - 1)) * 100) + "%";

  const sType = panel.getAttribute("data-type");
  const qNum = Number(panel.getAttribute("data-q"));
  if (sType === "question") {{
    syncQuestionView(qNum);
    if (autoTimer && !state[qNum].submitted) startTimer(qNum);
  }} else if (sType === "answer") {{
    syncAnswerView(qNum);
  }} else if (sType === "summary") {{
    updateSummary();
  }}
  if (!skipHash) {{
    history.replaceState(null, "", target === 0 ? "#cover" : "#slide=" + target);
  }}
  saveState();
  window.scrollTo({{ top: 0, behavior: "smooth" }});
}}

function nextSlide() {{ goToSlide(currentIdx + 1); }}
function prevSlide() {{ goToSlide(currentIdx - 1); }}
function startQuiz() {{ goToSlide(currentIdx > 0 && currentIdx < TOTAL_SLIDES - 1 ? currentIdx : 1); }}

function resetAllQuiz() {{
  stopActiveTimer();
  initDefaultState();
  Q_META.forEach(q => {{
    syncQuestionView(q.num);
    syncAnswerView(q.num);
  }});
  try {{ localStorage.removeItem(STORAGE_KEY); }} catch (e) {{}}
  showToast("Progres dan timer direset");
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
  const panel = document.querySelector(".slide-panel.active");
  if (panel && panel.getAttribute("data-type") === "question") {{
    const qNum = Number(panel.getAttribute("data-q"));
    if (autoTimer) startTimer(qNum);
    else {{ stopActiveTimer(); renderTimerUI(qNum); }}
  }}
  saveState();
}}

function toggleRevealMode() {{
  stagedReveal = !stagedReveal;
  const btn = document.getElementById("btn-reveal-mode");
  btn.textContent = stagedReveal ? "Reveal: Bertahap" : "Reveal: Langsung";
  btn.classList.toggle("is-active", stagedReveal);
  const panel = document.querySelector(".slide-panel.active");
  if (panel && panel.getAttribute("data-type") === "answer") {{
    syncAnswerView(Number(panel.getAttribute("data-q")));
  }}
  saveState();
}}

function toggleFullscreen() {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(() => {{}});
  else document.exitFullscreen().catch(() => {{}});
}}

function applyTvMode() {{
  document.body.classList.toggle("tv-mode", tvMode);
  const btn = document.getElementById("btn-tv-mode");
  if (btn) {{
    btn.textContent = tvMode ? "Teks: TV Besar" : "Teks: Normal";
    btn.classList.toggle("is-active", tvMode);
  }}
}}

function toggleTvMode() {{
  tvMode = !tvMode;
  applyTvMode();
  saveState();
}}

function setDrawerFilter(val) {{
  drawerFilter = val;
  document.querySelectorAll(".fbtn").forEach(b => b.classList.toggle("active", b.getAttribute("data-filter") === val));
  renderDrawerList();
}}

function toggleDrawer(open) {{
  const bd = document.getElementById("drawer-backdrop");
  if (open) {{
    renderDrawerList();
    bd.classList.add("open");
  }} else {{
    bd.classList.remove("open");
  }}
}}

function renderDrawerList() {{
  const box = document.getElementById("drawer-list");
  box.innerHTML = "";
  let lastDiff = null;
  const counts = {{ Easy: {counts['Easy']}, Medium: {counts['Medium']}, Hard: {counts['Hard']} }};
  Q_META.forEach(q => {{
    const st = state[q.num];
    if (drawerFilter === "Flagged" && !st.flagged) return;
    if (drawerFilter !== "All" && drawerFilter !== "Flagged" && q.difficulty !== drawerFilter) return;

    if (q.difficulty !== lastDiff) {{
      lastDiff = q.difficulty;
      const hdr = document.createElement("div");
      hdr.className = "drawer-group-hdr";
      hdr.textContent = q.difficulty + " (" + counts[q.difficulty] + " Soal)";
      box.appendChild(hdr);
    }}
    let bCls = "";
    let bTxt = Math.floor(q.duration / 60) > 0 ? (q.duration % 60 === 0 ? (q.duration/60) + "m" : Math.floor(q.duration/60) + "m " + (q.duration%60) + "d") : q.duration + "d";
    if (st.selected) {{
      if (!stagedReveal || st.revealed) {{
        if (st.selected === q.answer) {{ bCls = "ok"; bTxt = "Benar (" + st.selected + ")"; }}
        else {{ bCls = "no"; bTxt = "Salah (" + st.selected + ")"; }}
      }} else {{
        bTxt = "Dipilih (" + st.selected + ")";
      }}
    }}
    const flagTxt = st.flagged ? " &#9873;" : "";
    const item = document.createElement("button");
    item.type = "button";
    item.className = "drawer-item";
    item.innerHTML = '<div><div class="drawer-item-title">Soal ' + String(q.num).padStart(2, "0") + ' &middot; ' + q.difficulty + flagTxt + '</div><div class="drawer-item-sub">' + q.category + '</div></div><span class="drawer-badge ' + bCls + '">' + bTxt + '</span>';
    item.onclick = () => {{ toggleDrawer(false); goToSlide(transSlideIdx(q.num)); }};
    box.appendChild(item);
  }});
  if (!box.children.length) {{
    box.innerHTML = '<div style="padding:18px;text-align:center;color:#64748B;font-size:13px">Tidak ada soal pada filter ini.</div>';
  }}
}}

document.addEventListener("keydown", e => {{
  if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") return;
  if (e.key === "Escape") {{ toggleDrawer(false); return; }}
  if (e.key === "ArrowRight") {{ e.preventDefault(); nextSlide(); }}
  else if (e.key === "ArrowLeft") {{ e.preventDefault(); prevSlide(); }}
  else if (e.key === "Enter") {{
    const panel = document.querySelector(".slide-panel.active");
    if (!panel) return;
    const sType = panel.getAttribute("data-type");
    if (sType === "question") {{
      e.preventDefault();
      const qNum = Number(panel.getAttribute("data-q"));
      const st = state[qNum];
      if (!st.submitted && st.selected) submitAnswer(qNum);
      else if (st.submitted) goToSlide(qNum < Q_META.length ? transSlideIdx(qNum + 1) : TOTAL_SLIDES - 1);
    }} else if (sType !== "answer" && sType !== "summary") {{
      e.preventDefault(); nextSlide();
    }}
  }} else if (e.key === " ") {{
    const panel = document.querySelector(".slide-panel.active");
    if (panel && panel.getAttribute("data-type") === "question") {{
      e.preventDefault(); toggleTimer(Number(panel.getAttribute("data-q")));
    }}
  }} else if (e.key.toLowerCase() === "r") {{
    const panel = document.querySelector(".slide-panel.active");
    if (panel && panel.getAttribute("data-type") === "question") resetTimer(Number(panel.getAttribute("data-q")));
  }} else if (e.key.toLowerCase() === "f") {{
    const panel = document.querySelector(".slide-panel.active");
    if (panel && panel.getAttribute("data-type") === "question") toggleFlag(Number(panel.getAttribute("data-q")));
  }} else if (e.key.toLowerCase() === "v") {{
    const panel = document.querySelector(".slide-panel.active");
    if (panel && panel.getAttribute("data-type") === "answer") revealAnswer(Number(panel.getAttribute("data-q")));
  }} else {{
    const map = {{ "1":"A","2":"B","3":"C","4":"D","5":"E","a":"A","b":"B","c":"C","d":"D","e":"E" }};
    const opt = map[e.key.toLowerCase()];
    if (opt) {{
      const panel = document.querySelector(".slide-panel.active");
      if (panel && panel.getAttribute("data-type") === "question") selectOption(Number(panel.getAttribute("data-q")), opt);
    }}
  }}
}});

(function boot() {{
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
  const rBtn = document.getElementById("btn-reveal-mode");
  if (rBtn) {{ rBtn.textContent = stagedReveal ? "Reveal: Bertahap" : "Reveal: Langsung"; rBtn.classList.toggle("is-active", stagedReveal); }}
  applyTvMode();
  const hasProgress = Q_META.some(m => state[m.num].selected !== null || state[m.num].elapsed > 0);
  const startBtn = document.getElementById("btn-start-main");
  if (startBtn && hasProgress && currentIdx > 0 && currentIdx < TOTAL_SLIDES - 1) {{
    startBtn.innerHTML = "Lanjutkan Progres &rarr;";
  }}
  goToSlide(currentIdx, true);
}})();
"""

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Pembahasan Bank Soal UTBK/SNBT Reg 3 Penalaran Umum 2026/2027 (29 Soal Interaktif Easy-Medium-Hard)">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%2300A8B5'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Segoe UI,Arial,sans-serif' font-size='28' font-weight='800' fill='%23ffffff'%3ERG%3C/text%3E%3C/svg%3E">
  <title>{DECK_META["subtitle"]} &middot; {DECK_META["title"]}</title>
  <style>{css}</style>
</head>
<body>
  <div class="app-shell">
    <header class="topbar">
      <div class="topbar-left">
        <a class="nav-btn" href="../../index.html" title="Kembali ke Beranda Semua Materi">&#8962; Beranda</a>
        <img class="topbar-logo" src="{logo_uri}" alt="Ruangguru" onclick="goToSlide(0)" title="Kembali ke Cover">
        <span class="topbar-title">{DECK_META["title"]} &middot; {DECK_META["code"]}</span>
      </div>
      <div class="topbar-right">
        <button type="button" class="nav-btn is-active" id="btn-reveal-mode" onclick="toggleRevealMode()" title="Bertahap: jelaskan cara mengerjakan dulu sebelum reveal kunci jawaban">Reveal: Bertahap</button>
        <button type="button" class="nav-btn is-active" id="btn-autotimer" onclick="toggleAutoTimer()" title="Timer otomatis saat buka soal">Auto-Timer: Nyala</button>
        <button type="button" class="nav-btn is-active" id="btn-sound" onclick="toggleSound()">Suara: Nyala</button>
        <button type="button" class="nav-btn" id="btn-tv-mode" onclick="toggleTvMode()" title="Perbesar ukuran teks untuk layar TV / proyektor">Teks: Normal</button>
        <button type="button" class="nav-btn" onclick="goToSlide(1)" title="Lihat Alur Sesi Pembahasan">Alur Sesi</button>
        <button type="button" class="nav-btn" onclick="toggleFullscreen()" title="Mode Layar Penuh">Layar Penuh</button>
        <button type="button" class="nav-btn" onclick="toggleDrawer(true)">Daftar Soal ({total_q})</button>
        <button type="button" class="nav-btn" onclick="goToSlide({summary_idx})">Skor</button>
        <span class="slide-counter" id="slide-counter">1 / {summary_idx + 1}</span>
        <button type="button" class="nav-btn" aria-label="Slide Sebelumnya" onclick="prevSlide()">&larr;</button>
        <button type="button" class="nav-btn" aria-label="Slide Berikutnya" onclick="nextSlide()">&rarr;</button>
      </div>
    </header>
    <div class="deck-progress-track"><div class="deck-progress-fill" id="deck-progress-fill"></div></div>

    <main class="stage">
      {"".join(slides_html)}
    </main>
  </div>

  <div class="drawer-backdrop" id="drawer-backdrop" onclick="if(event.target===this) toggleDrawer(false)">
    <aside class="drawer" role="dialog" aria-label="Navigasi Soal">
      <div class="drawer-head">
        <h3>Navigasi 29 Soal &amp; Timer</h3>
        <button type="button" class="nav-btn" onclick="toggleDrawer(false)">Tutup</button>
      </div>
      <div class="drawer-filters">
        <button type="button" class="fbtn active" data-filter="All" onclick="setDrawerFilter('All')">Semua ({total_q})</button>
        <button type="button" class="fbtn" data-filter="Easy" onclick="setDrawerFilter('Easy')">Easy ({counts['Easy']})</button>
        <button type="button" class="fbtn" data-filter="Medium" onclick="setDrawerFilter('Medium')">Medium ({counts['Medium']})</button>
        <button type="button" class="fbtn" data-filter="Hard" onclick="setDrawerFilter('Hard')">Hard ({counts['Hard']})</button>
        <button type="button" class="fbtn" data-filter="Flagged" onclick="setDrawerFilter('Flagged')">&#9873; Ragu</button>
      </div>
      <div class="drawer-list" id="drawer-list"></div>
    </aside>
  </div>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script>{js}</script>
</body>
</html>"""


def main():
    html_str = build_interactive_html()
    fname = "Slide Interaktif - Bank Soal UTBK SNBT.html"
    out_dir = ROOT / "Materi" / "04 - Bank Soal UTBK SNBT (29 Soal)"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / fname
    out_path.write_text(html_str, encoding="utf-8")
    print(f"Generated {out_path.relative_to(ROOT)} ({len(html_str):,} bytes) with {len(QUESTIONS)} questions.")


if __name__ == "__main__":
    main()
