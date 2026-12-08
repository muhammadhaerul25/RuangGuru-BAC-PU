import subprocess, sys, pathlib
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def shot(src, out, w, h, scale=1):
    url = pathlib.Path(src).resolve().as_uri()
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                    f"--screenshot={pathlib.Path(out).resolve()}", url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)


if __name__ == "__main__":
    a = sys.argv
    shot(a[1], a[2], int(a[3]), int(a[4]), float(a[5]) if len(a) > 5 else 1)
