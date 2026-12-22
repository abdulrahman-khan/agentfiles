"""Wrap a content fragment (stdin) in the visual-brief template and open it in the default browser."""
import argparse
import datetime
import re
import sys
import webbrowser
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("title")
ap.add_argument("--sub", default="")
ap.add_argument("--dir", help="output folder; default docs/visuals if docs/ exists, else Desktop")
ap.add_argument("--no-open", action="store_true")
args = ap.parse_args()

if args.dir:
    out_dir = Path(args.dir)
elif Path("docs").is_dir():
    out_dir = Path("docs/visuals")
else:
    out_dir = Path.home() / "Desktop"
out_dir.mkdir(parents=True, exist_ok=True)

slug = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")[:50]
out = out_dir / f"{datetime.date.today()}-{slug}.html"
sub = args.sub or f"{datetime.date.today()}"
html = (Path(__file__).with_name("template.html").read_text(encoding="utf-8")
        .replace("{{TITLE}}", args.title).replace("{{SUBTITLE}}", sub)
        .replace("{{CONTENT}}", sys.stdin.read()))
out.write_text(html, encoding="utf-8")
print(out.resolve())

if not args.no_open:
    webbrowser.open(out.resolve().as_uri())
