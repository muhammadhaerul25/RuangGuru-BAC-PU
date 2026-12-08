# -*- coding: utf-8 -*-
"""Memeriksa apakah ada halaman yang kontennya (.pc) meluap melewati batas bawah."""
import pathlib
import subprocess
import re

GEN_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
CACHE_DIR = GEN_DIR / ".cache" / "silogisme"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def check():
    html = (CACHE_DIR / "document.html").read_text(encoding="utf-8")
    script = """
    <script>
    window.addEventListener('load', function() {
      var res = [];
      var pages = document.querySelectorAll('.page');
      pages.forEach(function(p, idx) {
        var pc = p.querySelector('.pc');
        var rf = p.querySelector('.rf');
        if (!pc) return;
        var pcRect = pc.getBoundingClientRect();
        var rfRect = rf ? rf.getBoundingClientRect() : {top: p.getBoundingClientRect().bottom};
        var maxBottom = 0;
        Array.from(pc.children).forEach(function(ch) {
          var r = ch.getBoundingClientRect();
          if (r.bottom > maxBottom) maxBottom = r.bottom;
        });
        var avail = rfRect.top - pcRect.top - 4;
        var used = Math.max(pc.scrollHeight, maxBottom - pcRect.top);
        var diff = Math.round(used - avail);
        res.push('P' + (idx+1) + ':' + Math.round(used) + '/' + Math.round(avail) + (diff > 0 ? ' OVER(+' + diff + 'px)' : ' ok(' + diff + 'px)'));
      });
      document.title = res.join(' | ');
    });
    </script>
    """
    chk_path = CACHE_DIR / "check_fit.html"
    chk_path.write_text(html.replace("</body>", script + "</body>"), encoding="utf-8")
    proc = subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--dump-dom", chk_path.resolve().as_uri()],
        capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=60
    )
    m = re.search(r"<title>(.*?)</title>", proc.stdout, re.S)
    if m:
        for item in m.group(1).split(" | "):
            print(item)
    else:
        print("Failed to read title")


if __name__ == "__main__":
    check()
