# -*- coding: utf-8 -*-
"""Generator HTML & PDF utama untuk Materi Ajar Microteaching PU Silogisme."""
import pathlib
import subprocess
import pymupdf

from pages1 import sec, page, cover_page, overview_page, lessonplan_page1, lessonplan_page2, lessonplan_page3
from pages2 import module1, module2, module3, module4, module5
from pages3 import strategy1, strategy2, wb1, wb2, wb3, wb4, bg1, bg2, we1, we2
from pages4 import qbank_pages, answer_key_page, checklist_page, quick_reference_page

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def make_toc_page(toc_entries, total_pages):
    items = ""
    for num, title, subtitle, pg in toc_entries:
        items += (
            f'<li>'
            f'<span class="tn">{int(num):02d}</span>'
            f'<span class="tt">{title}<span class="ts">{subtitle}</span></span>'
            f'<span class="td"></span>'
            f'<span class="tp">hlm. {pg}</span>'
            f'</li>'
        )
    html = sec("01", "Table of Contents", "Daftar Isi & Peta Dokumen",
               f"Arsitektur lengkap materi ajar dan panduan papan tulis ({total_pages} halaman A4)") + f'''
<div class="box plain" style="margin-bottom:3mm">
  <div class="bt">Panduan Penggunaan Dokumen untuk Guru</div>
  <p class="small" style="margin:0">
    Dokumen ini dirancang dengan fungsi ganda: <b>(1) Referensi Akademik &amp; Pedagogis Guru</b> (Bagian 2\u20135 dan 8\u201312)
    serta <b>(2) Cetak Biru Penulisan Papan Tulis Fisik Tiga Kolom</b> (Bagian 6\u20137).
    Guru dapat langsung mengajar sesi microteaching 20 menit tanpa perlu menyusun materi tambahan.
  </p>
</div>

<ul class="toc">
  <li>
    <span class="tn">01</span>
    <span class="tt">Cover Page &amp; Daftar Isi<span class="ts">Identitas dokumen microteaching Brain Academy \u2013 Ruangguru &amp; navigasi halaman</span></span>
    <span class="td"></span>
    <span class="tp">hlm. 1\u20132</span>
  </li>
  {items}
</ul>

<h2>Ringkasan Arsitektur Modul Akademik (Bagian 4 &amp; 5)</h2>
<div class="grid3">
  <div class="card top-navy">
    <div class="ct">Modul 1 \u00b7 Pengantar</div>
    <p class="small" style="margin:0">Definisi silogisme, penalaran deduktif, premis mayor/minor, term tengah, konklusi, dan rumus dasar.</p>
  </div>
  <div class="card top-blue">
    <div class="ct">Modul 2 \u00b7 Kategorik</div>
    <p class="small" style="margin:0">Proposisi A, E, I, O, makna logis kata &ldquo;sebagian&rdquo; (minimal satu), dan aturan pembalikan pernyataan.</p>
  </div>
  <div class="card top-navy">
    <div class="ct">Modul 3 \u00b7 Hubungan</div>
    <p class="small" style="margin:0">Diagram himpunan bersarang (Kucing \u2282 Mamalia \u2282 Hewan) serta penjelasan visual dan verbal.</p>
  </div>
  <div class="card top-red">
    <div class="ct">Modul 4 \u00b7 Valid vs. Invalid</div>
    <p class="small" style="margin:0">Sorotan utama sesi: membandingkan kesimpulan sahih dan cacat logis melalui uji skenario tandingan.</p>
  </div>
  <div class="card top-gold">
    <div class="ct">Modul 5 \u00b7 Kesalahan Umum</div>
    <p class="small" style="margin:0">Membalik pernyataan universal, menyamakan kelompok berbagi kategori, dan menambahkan asumsi luar.</p>
  </div>
  <div class="card top-blue">
    <div class="ct">Modul 6 \u00b7 Strategi 3 Langkah</div>
    <p class="small" style="margin:0">Pendekatan sistematis <b>IDENTIFY \u2013 CONNECT \u2013 VERIFY</b> beserta tabel keputusan cepat &amp; contoh terapan.</p>
  </div>
</div>
'''
    return page("Daftar Isi", html)


def assemble_pages():
    content_pages = [
        overview_page(),
        lessonplan_page1(),
        lessonplan_page2(),
        lessonplan_page3(),
        module1(),
        module2(),
        module3(),
        module4(),
        module5(),
        strategy1(),
        strategy2(),
        wb1(),
        wb2(),
        wb3(),
        wb4(),
        bg1(),
        bg2(),
        we1(),
        we2(),
        *qbank_pages(),
        answer_key_page(),
        checklist_page(),
        quick_reference_page(),
    ]
    total_pages = 2 + len(content_pages)
    toc_entries = []
    for idx, p in enumerate(content_pages):
        pg_num = idx + 3  # page 1 = cover, page 2 = TOC
        if p.get("toc"):
            num, title, sub = p["toc"]
            toc_entries.append((num, title, sub, pg_num))

    all_pages = [cover_page(), make_toc_page(toc_entries, total_pages)] + content_pages
    return all_pages


def build_html(pages):
    css = (ROOT / "src" / "style.css").read_text(encoding="utf-8")
    total = len(pages)
    page_divs = []
    for i, p in enumerate(pages, 1):
        if p.get("cover"):
            page_divs.append(f'<div class="page cover">{p["html"]}</div>')
        else:
            page_divs.append(
                f'<div class="page">'
                f'<div class="rh"><span><b>BRAIN ACADEMY \u2013 RUANGGURU</b> &middot; Microteaching Penalaran Umum (PU): Silogisme</span>'
                f'<span class="sec-r">{p["section"]}</span></div>'
                f'<div class="pc">{p["html"]}</div>'
                f'<div class="rf"><span>SILOGISME: Strategi Menarik Kesimpulan secara Logis dan Sistematis (Durasi: 20 Menit)</span>'
                f'<span class="pg">Halaman {i} dari {total}</span></div>'
                f'</div>'
            )
    return (
        '<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">'
        '<title>Teaching_Material_Microteaching_PU_Silogisme_Brain_Academy</title>'
        f'<style>{css}</style></head><body>'
        + "".join(page_divs)
        + '</body></html>'
    )


def main():
    pages = assemble_pages()
    html = build_html(pages)
    html_path = ROOT / "build_check" / "document.html"
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(html, encoding="utf-8")

    pdf_name = "Teaching_Material_Microteaching_PU_Silogisme_Brain_Academy.pdf"
    pdf_temp = ROOT / "build_check" / "temp_master.pdf"
    pdf_root = ROOT / pdf_name
    pdf_out = ROOT / "output" / pdf_name
    pdf_out.parent.mkdir(parents=True, exist_ok=True)

    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_temp}",
        html_path.resolve().as_uri()
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)

    data = pdf_temp.read_bytes()
    pdf_out.write_bytes(data)
    try:
        pdf_root.write_bytes(data)
    except PermissionError:
        print("Note: root PDF is locked by viewer; updated output/ copy.")

    doc = pymupdf.open(pdf_temp)
    print(f"Expected pages: {len(pages)} | Actual PDF pages: {len(doc)}")
    pages_dir = ROOT / "build_check" / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    for i in (20, 21, 22):
        if i <= len(doc):
            pix = doc[i - 1].get_pixmap(dpi=130)
            pix.save(pages_dir / f"page_{i:02d}.png")
    doc.close()


if __name__ == "__main__":
    main()
