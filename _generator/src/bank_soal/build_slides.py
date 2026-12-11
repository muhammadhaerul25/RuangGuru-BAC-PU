# -*- coding: utf-8 -*-
"""Generator Slide Deck Clean White-Dominated (PDF & PPTX 16:9) + Ekstraksi Markdown:
- output/bank_soal/TS-0X4L6GF1_Bank_Soal_Slides.pdf
- output/bank_soal/TS-0X4L6GF1_Bank_Soal_Slides.pptx
- data/extracted/TS-0X4L6GF1_Bank_Soal_Ekstraksi.md

Struktur 89 Slide:
  Slide 1       : Cover polos white-dominated + logo Ruangguru
  Slide 2       : Alur Sesi Pembahasan (bagaimana sesi berjalan)
  Slide 3, 6... : Slide Transisi kreatif menuju Soal N
  Slide 4, 7... : Tampilan Soal N + opsi A-E
  Slide 5, 8... : Profil Jawaban & Pembahasan Soal N
"""
import pathlib
import subprocess
import sys
import pymupdf

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from bank_soal.data import (
    DECK_META,
    QUESTIONS,
    SESSION_FLOW,
    TRANSITIONS,
    logo_data_uri,
    plain_text,
    render_visual,
)

GEN_DIR = _SRC_DIR.parent
ROOT = GEN_DIR.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

SLIDE_CSS = """
@page { size: 297mm 167.0625mm; margin: 0; }
:root {
  --bg: #FFFFFF;
  --surface: #F8FAFC;
  --ink: #0F172A;
  --ink-2: #334155;
  --muted: #64748B;
  --line: #E2E8F0;
  --line-soft: #F1F5F9;
  --teal: #00A8B5;
  --teal-soft: #F0FDFA;
  --teal-border: #99F6E4;
  --green: #059669;
  --green-soft: #ECFDF5;
  --green-border: #A7F3D0;
  --amber-soft: #FFFBEB;
  --amber-border: #FDE68A;
  --amber-ink: #92400E;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  color: var(--ink);
  font-family: "Segoe UI", "Inter", Arial, sans-serif;
  font-size: 10.2pt;
  line-height: 1.42;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
.slide {
  width: 297mm;
  height: 167.0625mm;
  position: relative;
  overflow: hidden;
  break-after: page;
  page-break-after: always;
  background: #FFFFFF;
}
.slide:last-child {
  break-after: auto;
  page-break-after: auto;
}

/* --- COVER SLIDE (PLAIN WHITE DOMINATED) --- */
.slide.cover {
  background: #FFFFFF;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 18mm 28mm;
}
.cover-card {
  width: 100%;
  max-width: 215mm;
  background: #FFFFFF;
  border: 0.35mm solid var(--line);
  border-radius: 5mm;
  padding: 15mm 18mm;
  text-align: center;
  box-shadow: 0 2mm 8mm rgba(15, 23, 42, 0.04);
}
.cover-logo {
  height: 20mm;
  width: auto;
  display: block;
  margin: 0 auto 6.5mm;
}
.cover-code {
  display: inline-block;
  padding: 1mm 3.8mm;
  border-radius: 999px;
  background: var(--surface);
  border: 0.3mm solid var(--line);
  color: var(--muted);
  font-size: 8.5pt;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 4.5mm;
}
.cover-h1 {
  margin: 0 0 2.5mm;
  font-size: 27pt;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: var(--ink);
  line-height: 1.15;
}
.cover-sub {
  margin: 0 0 5.5mm;
  font-size: 14.5pt;
  font-weight: 600;
  color: var(--teal);
}
.cover-divider {
  width: 24mm;
  height: 0.8mm;
  background: var(--teal);
  border-radius: 2mm;
  margin: 0 auto 5mm;
  opacity: 0.75;
}
.cover-desc {
  margin: 0 0 4.5mm;
  font-size: 10.5pt;
  color: var(--muted);
  font-weight: 500;
}
.cover-tiers {
  display: inline-flex;
  gap: 2.5mm;
  align-items: center;
  justify-content: center;
}
.tier-pill {
  font-size: 8.4pt;
  font-weight: 700;
  padding: 1mm 3.4mm;
  border-radius: 999px;
  border: 0.3mm solid var(--line);
}
.tier-easy { background: #F0FDF4; color: #15803D; border-color: #BBF7D0; }
.tier-medium { background: #F0F9FF; color: #0369A1; border-color: #BAE6FD; }
.tier-hard { background: #FFFBEB; color: #B45309; border-color: #FDE68A; }

/* --- INNER SLIDES HEADER & FOOTER (CLEAN WHITE) --- */
.shdr {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 14.5mm;
  background: #FFFFFF;
  border-bottom: 0.35mm solid var(--line);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 11mm;
}
.shdr-left {
  display: flex;
  align-items: center;
  gap: 2.5mm;
}
.badge {
  display: inline-flex;
  align-items: center;
  padding: 1mm 3.2mm;
  border-radius: 999px;
  font-size: 8.2pt;
  font-weight: 800;
  letter-spacing: 0.05em;
  text-transform: uppercase;
}
.badge-q {
  background: var(--teal-soft);
  color: #0E7490;
  border: 0.3mm solid var(--teal-border);
}
.badge-a {
  background: var(--green-soft);
  color: #047857;
  border: 0.3mm solid var(--green-border);
}
.badge-diff {
  border: 0.3mm solid var(--line);
  background: var(--surface);
  color: var(--ink-2);
}
.badge-diff.diff-easy { background: #F0FDF4; color: #15803D; border-color: #BBF7D0; }
.badge-diff.diff-medium { background: #F0F9FF; color: #0369A1; border-color: #BAE6FD; }
.badge-diff.diff-hard { background: #FFFBEB; color: #B45309; border-color: #FDE68A; }
.cat-label {
  font-size: 9pt;
  font-weight: 600;
  color: var(--muted);
}
.shdr-right {
  display: flex;
  align-items: center;
  gap: 3.5mm;
}
.ans-pill {
  background: var(--green);
  color: #FFFFFF;
  font-size: 8.5pt;
  font-weight: 800;
  padding: 0.9mm 3.4mm;
  border-radius: 999px;
  letter-spacing: 0.03em;
}
.hdr-code {
  font-size: 8.2pt;
  font-weight: 700;
  color: var(--muted);
  letter-spacing: 0.06em;
}
.hdr-logo {
  height: 6.2mm;
  width: auto;
  display: block;
}

.sbody {
  position: absolute;
  top: 17.5mm;
  left: 11mm;
  right: 11mm;
  bottom: 10.5mm;
  display: flex;
  flex-direction: column;
}

.sftr {
  position: absolute;
  bottom: 0; left: 0; right: 0;
  height: 8mm;
  background: #FFFFFF;
  border-top: 0.25mm solid var(--line-soft);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 11mm;
  font-size: 7.8pt;
  color: var(--muted);
}
.sftr b { color: var(--ink-2); font-weight: 700; }

/* --- SESSION FLOW SLIDE --- */
.flow-wrap {
  display: flex;
  flex-direction: column;
  height: 100%;
  justify-content: center;
  gap: 5mm;
}
.flow-hero {
  text-align: center;
}
.flow-hero h2 {
  margin: 0 0 1.8mm;
  font-size: 20pt;
  font-weight: 800;
  color: var(--ink);
}
.flow-hero p {
  margin: 0;
  font-size: 10.5pt;
  color: var(--muted);
}
.flow-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 4mm;
}
.flow-card {
  background: #FFFFFF;
  border: 0.35mm solid var(--line);
  border-top: 1.2mm solid var(--teal);
  border-radius: 3mm;
  padding: 4.5mm 4.2mm;
  display: flex;
  flex-direction: column;
  gap: 2.2mm;
}
.flow-card.acc-blue { border-top-color: #0284C7; }
.flow-card.acc-amber { border-top-color: #D97706; }
.flow-card.acc-green { border-top-color: #059669; }
.flow-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 8mm;
  height: 8mm;
  border-radius: 2mm;
  background: var(--surface);
  border: 0.3mm solid var(--line);
  font-size: 9.5pt;
  font-weight: 800;
  color: var(--ink);
}
.flow-title {
  font-size: 10.6pt;
  font-weight: 800;
  color: var(--ink);
  line-height: 1.28;
}
.flow-desc {
  font-size: 9pt;
  line-height: 1.42;
  color: var(--ink-2);
}
.flow-note {
  background: var(--surface);
  border: 0.3mm solid var(--line);
  border-radius: 2.6mm;
  padding: 3mm 4.5mm;
  text-align: center;
  font-size: 9.3pt;
  color: var(--ink-2);
}

/* --- TRANSITION SLIDE --- */
.trans-wrap {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}
.trans-card {
  width: 100%;
  max-width: 205mm;
  background: #FFFFFF;
  border: 0.35mm solid var(--line);
  border-top: 1.3mm solid var(--teal);
  border-radius: 4.5mm;
  padding: 13mm 16mm;
  text-align: center;
  box-shadow: 0 2mm 7mm rgba(15, 23, 42, 0.03);
}
.trans-card.diff-medium { border-top-color: #0284C7; }
.trans-card.diff-hard { border-top-color: #D97706; }
.trans-pills {
  display: inline-flex;
  gap: 2.5mm;
  align-items: center;
  margin-bottom: 5mm;
}
.trans-h1 {
  margin: 0 0 3.5mm;
  font-size: 24pt;
  font-weight: 800;
  color: var(--ink);
  line-height: 1.2;
}
.trans-sub {
  margin: 0 auto 6mm;
  max-width: 165mm;
  font-size: 12pt;
  color: var(--ink-2);
  line-height: 1.45;
}
.trans-meta {
  display: inline-flex;
  gap: 4mm;
  background: var(--surface);
  border: 0.3mm solid var(--line);
  border-radius: 999px;
  padding: 1.8mm 5mm;
  font-size: 9.4pt;
  color: var(--muted);
  font-weight: 600;
}
.trans-meta b { color: var(--ink); }

/* --- QUESTION SLIDE --- */
.q-layout {
  display: flex;
  flex-direction: column;
  gap: 3.5mm;
  height: 100%;
  justify-content: flex-start;
}
.q-layout.with-visual {
  display: grid;
  grid-template-columns: 1.05fr 0.95fr;
  gap: 5mm;
  align-items: start;
  height: 100%;
}
.q-stem-card {
  background: #FFFFFF;
  border: 0.35mm solid var(--line);
  border-left: 1.2mm solid var(--teal);
  border-radius: 2.8mm;
  padding: 4mm 5mm;
}
.q-stem { font-size: 10.6pt; line-height: 1.48; color: var(--ink); }
.q-stem.long { font-size: 9.7pt; line-height: 1.42; }
.q-prompt { margin-top: 2.6mm; font-size: 10.8pt; font-weight: 700; color: var(--ink); line-height: 1.4; }
.q-stem.long + .q-prompt { font-size: 10pt; }
.q-visual-wrap { margin-top: 3mm; background: #FFFFFF; }
.q-ol { margin: 2mm 0 0; padding-left: 5.5mm; }
.q-ol li { margin-bottom: 1mm; }

.eq-box {
  margin: 4mm auto 1mm;
  display: block;
  width: fit-content;
  padding: 2.5mm 6mm;
  background: var(--surface);
  border: 0.35mm solid var(--line);
  border-radius: 2.2mm;
  font-size: 13pt;
  font-weight: 700;
  color: var(--ink);
}

.q-tbl { width: 100%; border-collapse: collapse; font-size: 9.8pt; margin-top: 2mm; }
.q-tbl th {
  background: var(--surface); color: var(--ink); font-weight: 700;
  padding: 2mm 3mm; border: 0.3mm solid var(--line); text-align: center;
}
.q-tbl td { padding: 1.8mm 3mm; border: 0.3mm solid var(--line); text-align: center; background: #FFFFFF; }

.opts-list { display: flex; flex-direction: column; gap: 2.2mm; }
.opt-row {
  display: flex; align-items: center; gap: 3.2mm;
  background: #FFFFFF; border: 0.35mm solid var(--line); border-radius: 2.4mm; padding: 2.4mm 3.8mm;
}
.opt-row.compact { padding: 1.9mm 3.4mm; }
.opt-key {
  flex: 0 0 6.8mm; height: 6.8mm; border-radius: 50%;
  background: var(--surface); border: 0.35mm solid #CBD5E1; color: var(--ink-2);
  font-weight: 800; font-size: 9.2pt; display: flex; align-items: center; justify-content: center;
}
.opt-txt { font-size: 10.1pt; line-height: 1.38; color: var(--ink); }
.opt-row.compact .opt-txt { font-size: 9.4pt; line-height: 1.34; }

/* --- ANSWER PROFILE & EXPLANATION SLIDE --- */
.a-grid { display: grid; grid-template-columns: 0.94fr 1.06fr; gap: 4.5mm; height: 100%; align-items: stretch; }
.a-col { display: flex; flex-direction: column; gap: 3mm; min-height: 0; }
.card { background: #FFFFFF; border: 0.35mm solid var(--line); border-radius: 2.8mm; padding: 3.2mm 4mm; }
.card.profile { background: #FFFFFF; border-top: 1.1mm solid var(--green); }
.card-title {
  font-size: 8.2pt; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--muted); margin: 0 0 2mm; display: flex; justify-content: space-between; align-items: center;
}
.profile-head { display: flex; align-items: flex-start; gap: 3mm; margin-bottom: 2mm; }
.ans-big {
  flex: 0 0 9.5mm; height: 9.5mm; border-radius: 2.2mm; background: var(--green); color: #FFFFFF;
  font-size: 13pt; font-weight: 800; display: flex; align-items: center; justify-content: center;
}
.ans-opt-text { font-size: 9.6pt; font-weight: 700; color: var(--ink); line-height: 1.34; }
.concept-box {
  background: var(--surface); border-left: 0.9mm solid var(--teal); border-radius: 1.6mm;
  padding: 1.8mm 2.8mm; font-size: 8.7pt; line-height: 1.35; color: var(--ink-2);
}
.note-box {
  margin-top: 1.8mm; background: var(--amber-soft); border: 0.3mm solid var(--amber-border);
  border-radius: 1.6mm; padding: 1.5mm 2.5mm; font-size: 8pt; line-height: 1.32; color: var(--amber-ink);
}
.steps-card { flex: 1; display: flex; flex-direction: column; gap: 2.2mm; }
.step-item { background: var(--surface); border: 0.25mm solid var(--line-soft); border-radius: 2mm; padding: 2.2mm 3mm; }
.step-lbl { font-size: 8.4pt; font-weight: 800; color: #0E7490; margin-bottom: 0.7mm; }
.step-body { font-size: 8.7pt; line-height: 1.38; color: var(--ink-2); }
.mut-note { display: inline-block; margin-top: 0.8mm; color: var(--muted); font-size: 8pt; }

.eval-card { height: 100%; display: flex; flex-direction: column; }
.eval-list { display: flex; flex-direction: column; gap: 2mm; flex: 1; justify-content: space-between; }
.eval-row {
  display: flex; align-items: flex-start; gap: 2.6mm; padding: 2mm 2.8mm;
  border-radius: 2.2mm; border: 0.3mm solid var(--line); background: #FFFFFF;
}
.eval-row.is-correct { background: var(--green-soft); border-color: var(--green-border); }
.eval-key {
  flex: 0 0 6mm; height: 6mm; border-radius: 50%; background: var(--surface);
  border: 0.3mm solid #CBD5E1; color: var(--ink-2); font-weight: 800; font-size: 8.4pt;
  display: flex; align-items: center; justify-content: center; margin-top: 0.3mm;
}
.eval-row.is-correct .eval-key { background: var(--green); border-color: var(--green); color: #FFFFFF; }
.eval-content { flex: 1; min-width: 0; }
.eval-top { display: flex; align-items: center; justify-content: space-between; gap: 2mm; margin-bottom: 0.5mm; }
.eval-opt-short { font-size: 8.3pt; font-weight: 700; color: var(--ink); line-height: 1.28; }
.eval-tag {
  flex-shrink: 0; font-size: 7pt; font-weight: 800; padding: 0.3mm 1.8mm;
  border-radius: 999px; text-transform: uppercase; letter-spacing: 0.04em;
}
.eval-tag.ok { background: var(--green); color: #FFFFFF; }
.eval-tag.no { background: var(--surface); color: var(--muted); border: 0.25mm solid var(--line); }
.eval-why { font-size: 8.3pt; line-height: 1.32; color: var(--ink-2); }

/* Inline stacked fractions */
.frac {
  display: inline-flex; flex-direction: column; align-items: center;
  vertical-align: middle; margin: 0 0.8mm; line-height: 1.05; font-size: 0.88em;
}
.frac .fn { border-bottom: 0.28mm solid currentColor; padding: 0 0.8mm 0.2mm; }
.frac .fd { padding: 0.2mm 0.8mm 0; }
"""


def _fmt_dur(sec):
    m, s = divmod(sec, 60)
    if m and s:
        return f"{m} menit {s} detik"
    if m:
        return f"{m} menit"
    return f"{s} detik"


def _build_cover(logo_uri):
    counts = {d: sum(1 for q in QUESTIONS if q.get("difficulty") == d) for d in ("Easy", "Medium", "Hard")}
    return f"""<div class="slide cover">
  <div class="cover-card">
    <img class="cover-logo" src="{logo_uri}" alt="Ruangguru">
    <div class="cover-code">{DECK_META["code"]}</div>
    <h1 class="cover-h1">{DECK_META["subtitle"]}</h1>
    <div class="cover-sub">{DECK_META["title"]}</div>
    <div class="cover-divider"></div>
    <p class="cover-desc">{DECK_META["description"]}</p>
    <div class="cover-tiers">
      <span class="tier-pill tier-easy">{counts["Easy"]} Easy</span>
      <span class="tier-pill tier-medium">{counts["Medium"]} Medium</span>
      <span class="tier-pill tier-hard">{counts["Hard"]} Hard</span>
    </div>
  </div>
</div>"""


def _build_flow_slide(slide_num, total_slides, logo_uri):
    cards = "".join(
        f'''<div class="flow-card acc-{item["accent"]}">
          <div class="flow-num">{item["step"]}</div>
          <div class="flow-title">{item["title"]}</div>
          <div class="flow-desc">{item["desc"]}</div>
        </div>'''
        for item in SESSION_FLOW
    )
    return f'''<div class="slide">
  <div class="shdr">
    <div class="shdr-left">
      <span class="badge badge-q">Panduan Sesi</span>
      <span class="cat-label">Bagaimana Sesi Ini Berjalan</span>
    </div>
    <div class="shdr-right">
      <span class="hdr-code">{DECK_META["code"]}</span>
      <img class="hdr-logo" src="{logo_uri}" alt="Ruangguru">
    </div>
  </div>
  <div class="sbody">
    <div class="flow-wrap">
      <div class="flow-hero">
        <h2>Alur Pembahasan Bank Soal Bersama Mentor</h2>
        <p>Kita akan membahas seluruh 29 soal secara bertahap dari <b>Easy &rarr; Medium &rarr; Hard</b>.</p>
      </div>
      <div class="flow-grid">{cards}</div>
      <div class="flow-note">
        <b>Prinsip Sesi:</b> Jangan ragu berusaha menjawab meski belum yakin &mdash; salah atau benar tidak berpengaruh, karena tujuan kita adalah memahami cara berpikir yang tepat.
      </div>
    </div>
  </div>
  <div class="sftr">
    <span><b>{DECK_META["title"]}</b> &middot; Panduan Sesi</span>
    <span><b>Slide {slide_num} / {total_slides}</b></span>
  </div>
</div>'''


def _build_transition_slide(q, slide_num, total_slides, logo_uri):
    n = q["num"]
    total_q = DECK_META["total_questions"]
    diff = q.get("difficulty", "Medium")
    diff_cls = f"diff-{diff.lower()}"
    headline, subline = TRANSITIONS.get(n, (f"Bersiap untuk Soal {n:02d}", "Baca stimulus dengan teliti dan kelola waktumu."))
    dur_txt = _fmt_dur(q["duration_sec"])

    return f'''<div class="slide">
  <div class="shdr">
    <div class="shdr-left">
      <span class="badge badge-q">Transisi &middot; Soal {n:02d} / {total_q}</span>
      <span class="badge badge-diff {diff_cls}">{diff}</span>
    </div>
    <div class="shdr-right">
      <span class="hdr-code">{DECK_META["code"]}</span>
      <img class="hdr-logo" src="{logo_uri}" alt="Ruangguru">
    </div>
  </div>
  <div class="sbody">
    <div class="trans-wrap">
      <div class="trans-card {diff_cls}">
        <div class="trans-pills">
          <span class="badge badge-q">Menuju Soal {n:02d} / {total_q}</span>
          <span class="badge badge-diff {diff_cls}">Level {diff}</span>
        </div>
        <h2 class="trans-h1">{headline}</h2>
        <p class="trans-sub">{subline}</p>
        <div class="trans-meta">
          <span>Topik: <b>{q["category"]}</b></span>
          <span>&middot;</span>
          <span>Waktu Pengerjaan: <b>{dur_txt}</b></span>
        </div>
      </div>
    </div>
  </div>
  <div class="sftr">
    <span><b>{DECK_META["title"]}</b> &middot; Transisi ke Soal {n:02d}</span>
    <span><b>Slide {slide_num} / {total_slides}</b></span>
  </div>
</div>'''


def _build_question_slide(q, slide_num, total_slides, logo_uri):
    n = q["num"]
    total_q = DECK_META["total_questions"]
    diff = q.get("difficulty", "Medium")
    diff_cls = f"diff-{diff.lower()}"
    visual_key = q.get("visual")
    stem_plain = plain_text(q["stem"])
    is_long = len(stem_plain) > 360 or sum(len(plain_text(v)) for v in q["options"].values()) > 420
    stem_cls = "q-stem long" if is_long else "q-stem"
    opt_cls = "opt-row compact" if is_long or visual_key else "opt-row"

    prompt_html = f'<div class="q-prompt">{q["prompt"]}</div>' if q["prompt"] else ""
    visual_html = f'<div class="q-visual-wrap">{render_visual(visual_key)}</div>' if visual_key else ""

    opts_html = "".join(
        f'''<div class="{opt_cls}">
          <div class="opt-key">{k}</div>
          <div class="opt-txt">{v}</div>
        </div>'''
        for k, v in q["options"].items()
    )

    if visual_key:
        body = f'''<div class="q-layout with-visual">
  <div class="q-stem-card">
    <div class="{stem_cls}">{q["stem"]}</div>
    {visual_html}
    {prompt_html}
  </div>
  <div class="opts-list">{opts_html}</div>
</div>'''
    else:
        body = f'''<div class="q-layout">
  <div class="q-stem-card">
    <div class="{stem_cls}">{q["stem"]}</div>
    {prompt_html}
  </div>
  <div class="opts-list">{opts_html}</div>
</div>'''

    return f'''<div class="slide">
  <div class="shdr">
    <div class="shdr-left">
      <span class="badge badge-q">Soal {n:02d} / {total_q}</span>
      <span class="badge badge-diff {diff_cls}">{diff}</span>
      <span class="cat-label">{q["category"]}</span>
    </div>
    <div class="shdr-right">
      <span class="hdr-code">{DECK_META["code"]}</span>
      <img class="hdr-logo" src="{logo_uri}" alt="Ruangguru">
    </div>
  </div>
  <div class="sbody">{body}</div>
  <div class="sftr">
    <span><b>{DECK_META["title"]}</b> &middot; Tampilan Soal ({diff} &middot; {_fmt_dur(q["duration_sec"])})</span>
    <span><b>Slide {slide_num} / {total_slides}</b></span>
  </div>
</div>'''


def _build_answer_slide(q, slide_num, total_slides, logo_uri):
    n = q["num"]
    total_q = DECK_META["total_questions"]
    diff = q.get("difficulty", "Medium")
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
        row_cls = "eval-row is-correct" if is_ok else "eval-row"
        tag_cls = "eval-tag ok" if is_ok else "eval-tag no"
        tag_lbl = "Tepat" if is_ok else "Tidak Tepat"
        short_txt = opt_txt if len(plain_text(opt_txt)) <= 105 else opt_txt[:102].rstrip() + "..."
        eval_rows.append(f'''<div class="{row_cls}">
  <div class="eval-key">{k}</div>
  <div class="eval-content">
    <div class="eval-top">
      <span class="eval-opt-short">{short_txt}</span>
      <span class="{tag_cls}">{tag_lbl}</span>
    </div>
    <div class="eval-why">{reason}</div>
  </div>
</div>''')

    body = f'''<div class="a-grid">
  <div class="a-col">
    <div class="card profile">
      <div class="card-title"><span>Profil Jawaban</span><span>Kunci: Opsi {ans}</span></div>
      <div class="profile-head">
        <div class="ans-big">{ans}</div>
        <div class="ans-opt-text">{ans_opt_text}</div>
      </div>
      <div class="concept-box"><b>Inti Pembahasan:</b> {q["key_concept"]}</div>
      {note_html}
    </div>
    <div class="card steps-card">
      <div class="card-title"><span>Langkah Penyelesaian</span><span>{orig_lbl}</span></div>
      {steps_html}
    </div>
  </div>
  <div class="a-col">
    <div class="card eval-card">
      <div class="card-title"><span>Analisis Opsi (A – E)</span><span>Pembahasan</span></div>
      <div class="eval-list">{"".join(eval_rows)}</div>
    </div>
  </div>
</div>'''

    return f'''<div class="slide">
  <div class="shdr">
    <div class="shdr-left">
      <span class="badge badge-a">Profil Jawaban &middot; Soal {n:02d} / {total_q}</span>
      <span class="badge badge-diff {diff_cls}">{diff}</span>
      <span class="cat-label">{q["category"]}</span>
    </div>
    <div class="shdr-right">
      <span class="ans-pill">Jawaban: {ans}</span>
      <img class="hdr-logo" src="{logo_uri}" alt="Ruangguru">
    </div>
  </div>
  <div class="sbody">{body}</div>
  <div class="sftr">
    <span><b>{DECK_META["title"]}</b> &middot; Profil Jawaban &amp; Pembahasan ({diff})</span>
    <span><b>Slide {slide_num} / {total_slides}</b></span>
  </div>
</div>'''


def build_all_slides():
    logo_uri = logo_data_uri()
    total_slides = 2 + len(QUESTIONS) * 3
    slides = [
        _build_cover(logo_uri),
        _build_flow_slide(2, total_slides, logo_uri),
    ]
    s_num = 3
    for q in QUESTIONS:
        slides.append(_build_transition_slide(q, s_num, total_slides, logo_uri))
        s_num += 1
        slides.append(_build_question_slide(q, s_num, total_slides, logo_uri))
        s_num += 1
        slides.append(_build_answer_slide(q, s_num, total_slides, logo_uri))
        s_num += 1

    html = (
        '<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">'
        '<title>Pembahasan Bank Soal UTBK/SNBT Reg 3 Penalaran Umum 2026/2027</title>'
        f'<style>{SLIDE_CSS}</style></head><body>'
        + "".join(slides)
        + "</body></html>"
    )
    return html, total_slides


def export_extracted_markdown(md_path):
    counts = {d: sum(1 for q in QUESTIONS if q.get("difficulty") == d) for d in ("Easy", "Medium", "Hard")}
    lines = [
        f"# {DECK_META['subtitle']} — {DECK_META['title']} ({DECK_META['code']})",
        "",
        f"Hasil ekstraksi dan analisis lengkap **{DECK_META['total_questions']} soal** dari `download.pdf`, terurut **Easy ({counts['Easy']}) → Medium ({counts['Medium']}) → Hard ({counts['Hard']})**.",
        "",
        "| No. Urut | Level | Timer | Asal PDF | Kategori | Kunci |",
        "| :---: | :---: | :---: | :---: | :--- | :---: |",
    ]
    for q in QUESTIONS:
        lines.append(
            f"| {q['num']:02d} | {q.get('difficulty', 'Medium')} | {q['duration_sec']} dtk | #{q.get('orig_num', q['num'])} | {q['category']} | **{q['answer']}** |"
        )
    lines.extend(["", "---", ""])

    for q in QUESTIONS:
        orig = f" · Asal PDF #{q['orig_num']}" if q.get("orig_num") else ""
        lines.append(f"## Soal {q['num']:02d} [{q.get('difficulty', 'Medium')} · {q['duration_sec']} dtk] ({q['category']}{orig})")
        lines.append("")
        lines.append(plain_text(q["stem"]))
        if q["prompt"]:
            lines.append("")
            lines.append(f"**{plain_text(q['prompt'])}**")
        lines.append("")
        for k, v in q["options"].items():
            lines.append(f"- **{k}.** {plain_text(v)}")
        lines.append("")
        lines.append(f"**Kunci Jawaban:** **{q['answer']}**")
        if q.get("answer_note"):
            lines.append(f"> {q['answer_note']}")
        lines.append("")
        lines.append(f"**Inti Pembahasan:** {q['key_concept']}")
        lines.append("")
        for title, desc in q["steps"]:
            lines.append(f"- **{title}:** {plain_text(desc)}")
        lines.append("")
        lines.append("**Analisis Opsi:**")
        for k in q["options"]:
            status, reason = q["option_analysis"][k]
            label = "TEPAT" if status == "benar" else "TIDAK TEPAT"
            lines.append(f"- **Opsi {k} ({label}):** {plain_text(reason)}")
        lines.append("")
        lines.append("---")
        lines.append("")
    md_path.write_text("\n".join(lines), encoding="utf-8")


def build_pptx_from_pdf(pdf_path, pptx_path):
    from pptx import Presentation
    from pptx.util import Inches

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    doc = pymupdf.open(pdf_path)
    tmp_dir = GEN_DIR / ".cache" / "bank_soal_imgs"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for old_png in tmp_dir.glob("slide_*.png"):
        old_png.unlink()
    for i, pg in enumerate(doc, 1):
        pix = pg.get_pixmap(dpi=200)
        img_p = tmp_dir / f"slide_{i:02d}.png"
        pix.save(img_p)
        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(str(img_p), 0, 0, width=prs.slide_width, height=prs.slide_height)
    doc.close()
    prs.save(pptx_path)


def main():
    out_dir = ROOT / "Materi" / "04 - Bank Soal UTBK SNBT (29 Soal)"
    out_dir.mkdir(parents=True, exist_ok=True)
    ref_dir = out_dir / "Bahan Referensi"
    ref_dir.mkdir(parents=True, exist_ok=True)
    cache_dir = GEN_DIR / ".cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    md_out = ref_dir / "Ekstraksi Teks Bank Soal.md"
    export_extracted_markdown(md_out)

    html, total = build_all_slides()
    html_path = cache_dir / "_bank_soal_slides.html"
    html_path.write_text(html, encoding="utf-8")

    pdf_out = out_dir / "Presentasi - Bank Soal UTBK SNBT.pdf"
    pptx_out = out_dir / "Presentasi - Bank Soal UTBK SNBT.pptx"

    subprocess.run([
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_out}",
        html_path.resolve().as_uri(),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)

    html_path.unlink(missing_ok=True)
    build_pptx_from_pdf(pdf_out, pptx_out)

    doc = pymupdf.open(pdf_out)
    print(f"Expected slides: {total} | Actual PDF slides: {len(doc)}")
    doc.close()


if __name__ == "__main__":
    main()
