# -*- coding: utf-8 -*-
"""Unified build & verification runner for RuangGuru-BAC-PU."""
import argparse
import pathlib
import re
import sys
import pymupdf
from pptx import Presentation

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def build_bank_soal():
    from bank_soal import build_interactive, build_slides, data

    build_interactive.main()
    build_slides.main()

    # Verify ordering Easy -> Medium -> Hard
    ranks = {"Easy": 0, "Medium": 1, "Hard": 2}
    diffs = [q["difficulty"] for q in data.QUESTIONS]
    assert [q["num"] for q in data.QUESTIONS] == list(range(1, 30))
    assert all(ranks[diffs[i]] <= ranks[diffs[i + 1]] for i in range(len(diffs) - 1))

    # Verify HTML & index.html parity
    idx_html = (ROOT / "index.html").read_text(encoding="utf-8")
    out_html = (ROOT / "output" / "bank_soal" / "TS-0X4L6GF1_Bank_Soal_Interactive.html").read_text(encoding="utf-8")
    assert idx_html == out_html
    assert idx_html.count('class="slide-panel') == 90
    assert len(re.findall(r'id="btn-submit-\d+"', idx_html)) == 29

    # Verify PDF & PPTX
    pdf_path = ROOT / "output" / "bank_soal" / "TS-0X4L6GF1_Bank_Soal_Slides.pdf"
    pptx_path = ROOT / "output" / "bank_soal" / "TS-0X4L6GF1_Bank_Soal_Slides.pptx"
    doc = pymupdf.open(pdf_path)
    issues = []
    for i, pg in enumerate(doc, 1):
        H = pg.rect.height
        body_blocks = [b for b in pg.get_text("blocks") if b[1] < H - 25]
        max_y = max((b[3] for b in body_blocks), default=0)
        if max_y > H - 30:
            issues.append((i, round(max_y, 1)))
        if i > 1 and f"Slide {i} / 89" not in pg.get_text("text"):
            issues.append((i, "MISSING_FOOTER"))
    assert len(doc) == 89 and not issues, f"PDF issues: {issues}"
    doc.close()

    prs = Presentation(pptx_path)
    assert len(prs.slides) == 89
    print("Verification passed: 90 HTML panels | 89 PDF pages (0 issues) | 89 PPTX slides.")


def build_penalaran_deduktif():
    from penalaran_deduktif import build_interactive, content_materi, content_soal

    build_interactive.main()
    mini_ids = [qid for s in content_materi.SECTIONS for qid in s["mini_quiz_ids"]]
    bank_ids = content_soal.BANK_KUIS1_IDS + content_soal.BANK_KUIS2_IDS
    assert len(mini_ids) == 14 and len(bank_ids) == 21
    assert set(mini_ids + bank_ids) == set(content_soal.QUESTIONS.keys())
    assert sum(q["stars"] for q in content_soal.QUESTIONS.values()) == 45
    out_html = (ROOT / "output" / "penalaran_deduktif" / "PU_P07_Penalaran_Deduktif_Interactive.html").read_text(encoding="utf-8")
    assert 'id="slide-quiz-host"' in out_html
    assert out_html.count('class="slide-panel') == 19  # 18 static + 1 reusable quiz host
    print(f"Verification passed: Penalaran Deduktif HTML ({len(out_html):,} bytes | 53 logical slides | 35 unique questions | 45 stars).")


def build_silogisme():
    sil_dir = SRC / "silogisme"
    if str(sil_dir) not in sys.path:
        sys.path.insert(0, str(sil_dir))
    from silogisme import build_pdf, build_slides

    build_pdf.main()
    build_slides.main()


def main():
    parser = argparse.ArgumentParser(description="Build RuangGuru-BAC-PU decks and verify outputs.")
    parser.add_argument("--all", action="store_true", help="Rebuild all modules (bank_soal, penalaran_deduktif, silogisme).")
    parser.add_argument("--deduktif", action="store_true", help="Rebuild only penalaran_deduktif interactive deck.")
    args = parser.parse_args()

    if args.deduktif:
        build_penalaran_deduktif()
        return

    build_bank_soal()
    if args.all:
        build_penalaran_deduktif()
        build_silogisme()


if __name__ == "__main__":
    main()
