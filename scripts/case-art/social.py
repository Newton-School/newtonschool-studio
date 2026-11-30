"""Builds the 1200 x 630 link preview for each case study in public/og/.

Run from the repo root:  python3 -B scripts/case-art/social.py
Needs Google Chrome or Chromium. Set CHROME_BIN if it is not found.
The name and industry come from each study. The taglines are below.
"""
import html
import os
import re
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path

import covers

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public" / "og"
W, H, SCALE = 1200, 630, 6

TAGLINES = {
    "zuvees": "Stock worked out from stems, not finished bouquets.",
    "rishiverse": "One system for a whole university campus.",
    "maverick-fieldvue": "The AI suggests. The contractor decides.",
    "iitr-collaboration": "From messy public pages to schemes people can use.",
    "system-design-simulator": "Run a system design and see where it breaks.",
}
BASE = {"#": "#111311", "a": "#0673f9", "b": "#f0a020", "g": "#18b875", "v": "#7f77dd", "w": "#c9cfd8", "k": "#1b1d22", "p": "#2c3e5c", "s": "#e0a878", "t": "#a86f4c", "h": "#3b2a20", "f": "#ffffff", "d": "#e3e4df", "m": "#a3a69f"}


def find_chrome():
    options = [os.environ.get("CHROME_BIN"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    options += [shutil.which(name) for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")]
    for option in options:
        if option and os.access(option, os.X_OK):
            return option
    raise SystemExit("Chrome or Chromium not found. Install it, or set CHROME_BIN to its path.")


def cover_colours():
    source = (ROOT / "lib" / "case-cover.ts").read_text()
    return {slug: pair for slug, *pair in re.findall(r'"?([\w-]+)"?: \["(#\w{6})", "(#\w{6})"\]', source)}


def field(slug, name):
    text = (ROOT / "content" / "case-studies" / f"{slug}.md").read_text()
    return re.search(rf"^{name}: (.+)$", text, re.M).group(1).strip()


def scene(rows, colours):
    pad = (W // SCALE - len(rows[0])) // 2
    out = []
    for y, row in enumerate(rows):
        # carry the ground line to both edges
        edge = "#" * pad if y == covers.B else "." * pad
        row = edge + row + edge
        x = 0
        while x < len(row):
            run = x
            while run < len(row) and row[run] == row[x]:
                run += 1
            if row[x] != ".":
                out.append(f'<rect x="{x}" y="{y}" width="{run - x}" height="1" fill="{colours[row[x]]}"/>')
            x = run
    return f'<svg viewBox="0 0 {W // SCALE} {len(rows)}" width="{W}" height="{len(rows) * SCALE}" shape-rendering="crispEdges">{"".join(out)}</svg>'


def page(slug, rows, y, z):
    fonts = ROOT / "scripts" / "one-pager"
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family: "Mona Sans"; src: url("{(fonts / 'Mona-Sans.woff2').as_uri()}"); font-weight: 200 900; }}
@font-face {{ font-family: "Fira Code"; src: url("{(fonts / 'fira-500.woff2').as_uri()}"); font-weight: 500; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; color: #111311; font-family: "Mona Sans"; background:
  radial-gradient(760px 380px at 0 0, color-mix(in srgb, {y} 24%, transparent), transparent),
  radial-gradient(760px 380px at 100% 0, color-mix(in srgb, {z} 24%, transparent), transparent), #fafaf7; }}
header {{ display: flex; align-items: center; justify-content: space-between; padding: 36px 56px 0; font-size: 24px; font-weight: 650; }}
header span {{ display: flex; align-items: center; gap: 12px; }}
header img {{ width: 36px; height: 36px; }}
header i {{ font: 500 18px "Fira Code"; letter-spacing: .04em; text-transform: uppercase; }}
h1 {{ padding: 22px 56px 0; font-size: 76px; font-weight: 680; line-height: 1; letter-spacing: -.045em; }}
p {{ padding: 16px 56px 0; font-size: 32px; font-weight: 500; line-height: 1.2; letter-spacing: -.02em; }}
svg {{ position: absolute; left: 0; bottom: 0; }}
</style>
<header><span><img src="{(ROOT / 'public' / 'newtonschool-studio-logo.png').as_uri()}">NewtonSchool Studio</span><i>{html.escape(field(slug, "industry"))}</i></header>
<h1>{html.escape(field(slug, "name"))}</h1><p>{html.escape(TAGLINES[slug])}</p>
{scene(rows, {**BASE, "y": y, "z": z})}"""


def main():
    chrome, colours = find_chrome(), cover_colours()
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for slug, pair in covers.build().items():
            source, target = Path(tmp) / f"{slug}.html", OUT / f"{slug}.png"
            source.write_text(page(slug, pair["wide"], *colours[slug]))
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--user-data-dir={tmp}/profile", "--virtual-time-budget=3000", f"--window-size={W},{H}", f"--screenshot={target}", source.as_uri()], check=True, capture_output=True, timeout=60)
            size = struct.unpack(">II", target.read_bytes()[16:24])
            if size != (W, H):
                raise SystemExit(f"{target.name} is {size[0]} x {size[1]}, expected {W} x {H}")
            print(f"Wrote public/og/{target.name} ({target.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
