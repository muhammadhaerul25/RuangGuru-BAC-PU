# -*- coding: utf-8 -*-
"""Unified build & verification runner for RuangGuru-BAC-PU."""
import argparse
import pathlib
import re
import sys
import pymupdf
from pptx import Presentation

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent
ROOT = GEN_DIR.parent
SRC = GEN_DIR / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def build_portal():
    from portal import build_portal as bp

    bp.main()
    idx_html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "Beranda Materi" in idx_html
    assert idx_html.count('class="mat-card') == 5
    print("Verification passed: Beranda Portal index.html (5 paket materi).")


def build_bank_soal(with_slides: bool = True):
    from bank_soal import build_interactive, build_slides, data

    build_interactive.main()
    if with_slides:
        build_slides.main()

    ranks = {"Easy": 0, "Medium": 1, "Hard": 2}
    diffs = [q["difficulty"] for q in data.QUESTIONS]
    assert [q["num"] for q in data.QUESTIONS] == list(range(1, 30))
    assert all(ranks[diffs[i]] <= ranks[diffs[i + 1]] for i in range(len(diffs) - 1))

    mat_dir = ROOT / "Materi" / "04 - Bank Soal UTBK SNBT (29 Soal)"
    out_html = (mat_dir / "Slide Interaktif - Bank Soal UTBK SNBT.html").read_text(encoding="utf-8")
    assert out_html.count('class="slide-panel') == 90
    assert len(re.findall(r'id="btn-submit-\d+"', out_html)) == 29

    pdf_path = mat_dir / "Presentasi - Bank Soal UTBK SNBT.pdf"
    pptx_path = mat_dir / "Presentasi - Bank Soal UTBK SNBT.pptx"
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
    print("Verification passed: Bank Soal (90 HTML panels | 89 PDF pages | 89 PPTX slides).")


def build_penalaran_deduktif():
    from penalaran_deduktif import build_interactive, content_materi, content_soal

    build_interactive.main()
    mini_ids = [qid for s in content_materi.SECTIONS for qid in s["mini_quiz_ids"]]
    bank_ids = content_soal.BANK_KUIS1_IDS + content_soal.BANK_KUIS2_IDS
    assert len(mini_ids) == 14 and len(bank_ids) == 21
    assert set(mini_ids + bank_ids) == set(content_soal.QUESTIONS.keys())
    assert sum(q["stars"] for q in content_soal.QUESTIONS.values()) == 45
    out_html = (
        ROOT / "Materi" / "01 - Penalaran Deduktif (Pertemuan 07)" / "Slide Interaktif - Penalaran Deduktif (P07).html"
    ).read_text(encoding="utf-8")
    assert 'id="slide-quiz-host"' in out_html
    assert out_html.count('class="slide-panel') == 19
    print(f"Verification passed: Penalaran Deduktif HTML ({len(out_html):,} bytes | 53 logical slides | 35 questions | 45 stars).")


def build_penalaran_induktif():
    from penalaran_induktif import build_interactive, content_materi, content_soal

    build_interactive.main()
    mini_ids = [qid for s in content_materi.SECTIONS for qid in s["mini_quiz_ids"]]
    bank_ids = content_soal.BANK_PAKET_A_IDS + content_soal.BANK_PAKET_B_IDS
    assert len(mini_ids) == 13 and len(bank_ids) == 17
    assert set(mini_ids + bank_ids) == set(content_soal.QUESTIONS.keys())
    assert len(mini_ids) + len(bank_ids) == len(content_soal.QUESTIONS)
    assert sum(q["stars"] for q in content_soal.QUESTIONS.values()) == 30
    out_html = (
        ROOT / "Materi" / "02 - Penalaran Induktif (Pertemuan 08)" / "Slide Interaktif - Penalaran Induktif (P08).html"
    ).read_text(encoding="utf-8")
    assert 'id="slide-quiz-host"' in out_html
    assert out_html.count('class="slide-panel') == 14
    print(f"Verification passed: Penalaran Induktif HTML ({len(out_html):,} bytes | 43 logical slides | 30 questions | 30 stars).")


def build_penalaran_kuantitatif():
    from penalaran_kuantitatif import build_interactive, content_materi, content_soal

    build_interactive.main()
    mini_ids = [qid for s in content_materi.SECTIONS for qid in s["mini_quiz_ids"]]
    bank_ids = content_soal.BANK_PAKET_A_IDS + content_soal.BANK_PAKET_B_IDS
    assert len(mini_ids) == 10 and len(bank_ids) == 20
    assert set(mini_ids + bank_ids) == set(content_soal.QUESTIONS.keys())
    assert len(mini_ids) + len(bank_ids) == len(content_soal.QUESTIONS)
    assert sum(q["stars"] for q in content_soal.QUESTIONS.values()) == 30
    out_html = (
        ROOT / "Materi" / "03 - Penalaran Kuantitatif (Pertemuan 09)" / "Slide Interaktif - Penalaran Kuantitatif (P09).html"
    ).read_text(encoding="utf-8")
    assert 'id="slide-quiz-host"' in out_html
    assert out_html.count('class="slide-panel') == 12
    print(f"Verification passed: Penalaran Kuantitatif HTML ({len(out_html):,} bytes | 41 logical slides | 30 questions | 30 stars).")


def build_silogisme():
    sil_dir = SRC / "silogisme"
    if str(sil_dir) not in sys.path:
        sys.path.insert(0, str(sil_dir))
    from silogisme import build_pdf, build_slides

    build_pdf.main()
    build_slides.main()


def main():
    parser = argparse.ArgumentParser(description="Build RuangGuru-BAC-PU materials and verify outputs.")
    parser.add_argument("--all", action="store_true", help="Rebuild all modules including PDF/PPTX slides.")
    parser.add_argument("--html", action="store_true", help="Rebuild all interactive HTML decks + Beranda index.html.")
    parser.add_argument("--portal", action="store_true", help="Rebuild only Beranda index.html.")
    parser.add_argument("--deduktif", action="store_true", help="Rebuild only Penalaran Deduktif (P07).")
    parser.add_argument("--induktif", action="store_true", help="Rebuild only Penalaran Induktif (P08).")
    parser.add_argument("--kuantitatif", action="store_true", help="Rebuild only Penalaran Kuantitatif (P09).")
    args = parser.parse_args()

    if args.portal:
        build_portal()
        return
    if args.deduktif:
        build_penalaran_deduktif()
        build_portal()
        return
    if args.induktif:
        build_penalaran_induktif()
        build_portal()
        return
    if args.kuantitatif:
        build_penalaran_kuantitatif()
        build_portal()
        return
    if args.html:
        build_penalaran_deduktif()
        build_penalaran_induktif()
        build_penalaran_kuantitatif()
        build_bank_soal(with_slides=False)
        build_portal()
        return

    build_bank_soal(with_slides=True)
    if args.all:
        build_penalaran_deduktif()
        build_penalaran_induktif()
        build_penalaran_kuantitatif()
        build_silogisme()
    build_portal()


if __name__ == "__main__":
    main()
