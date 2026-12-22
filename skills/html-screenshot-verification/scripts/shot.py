"""Screenshot a local HTML file or URL with an installed Chromium-based browser."""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

NAMES = ("google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge")
PATHS = (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
)


def find_browser():
    found = os.environ.get("BROWSER_BIN") or next(filter(None, map(shutil.which, NAMES)), None)
    found = found or next((p for p in PATHS if Path(p).is_file()), None)
    if not found:
        sys.exit("No Chromium-based browser found. Set BROWSER_BIN.")
    return found


def parse_size(text):
    width, height = text.lower().split("x")
    return int(width), int(height)


def to_url(page):
    return page if "://" in page else Path(page).resolve().as_uri()


def capture(url, out, size, browser=None, budget_ms=5000):
    out = Path(out).resolve()
    out.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run(
            [browser or find_browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
             "--default-background-color=FFFFFFFF", f"--user-data-dir={profile}", f"--screenshot={out}",
             f"--window-size={size[0]},{size[1]}", f"--virtual-time-budget={budget_ms}", url],
            capture_output=True, timeout=60)
    if not out.is_file():
        sys.exit(f"No screenshot written for {url}")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("page", help="HTML file or URL")
    ap.add_argument("out", help="PNG to write; replaced if it exists")
    ap.add_argument("--size", type=parse_size, default=(1440, 1100), help="WIDTHxHEIGHT")
    args = ap.parse_args()
    print(capture(to_url(args.page), args.out, args.size))
