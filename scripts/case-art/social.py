"""Builds the 1200 x 630 link previews in public/og/ (one for each case study, and home.png for the
homepage, ecosystem.png for the Ecosystem page) and the 1200 x 400 email header in design/email/.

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
    "university-erp": "One system for a whole university campus.",
    "ai-estimating": "The AI suggests. The contractor decides.",
    "scheme-finder": "From messy public pages to schemes people can use.",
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


def styles(y, z, width=W, height=H, title=76, extra=""):
    """The shared look: light paper, two soft colour glows, Mona Sans and a pixel scene along the bottom."""
    fonts = ROOT / "scripts" / "one-pager"
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family: "Mona Sans"; src: url("{(fonts / 'Mona-Sans.woff2').as_uri()}"); font-weight: 200 900; }}
@font-face {{ font-family: "Fira Code"; src: url("{(fonts / 'fira-500.woff2').as_uri()}"); font-weight: 500; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ position: relative; width: {width}px; height: {height}px; overflow: hidden; color: #111311; font-family: "Mona Sans"; background:
  radial-gradient(760px 380px at 0 0, color-mix(in srgb, {y} 24%, transparent), transparent),
  radial-gradient(760px 380px at 100% 0, color-mix(in srgb, {z} 24%, transparent), transparent), #fafaf7; }}
header {{ display: flex; align-items: center; justify-content: space-between; padding: 36px 56px 0; font-size: 24px; font-weight: 650; }}
header span {{ display: flex; align-items: center; gap: 12px; }}
header img {{ width: 36px; height: 36px; }}
header i {{ font: 500 18px "Fira Code"; letter-spacing: .04em; text-transform: uppercase; }}
h1 {{ padding: 22px 56px 0; font-size: {title}px; font-weight: 680; line-height: 1; letter-spacing: -.045em; }}
h1 b {{ color: {y}; font-weight: inherit; }}
p {{ padding: 16px 56px 0; font-size: 32px; font-weight: 500; line-height: 1.2; letter-spacing: -.02em; }}
svg {{ position: absolute; left: 0; bottom: 0; }}
{extra}</style>"""


def header(label):
    return f'<header><span><img src="{(ROOT / "public" / "newtonschool-studio-logo.png").as_uri()}">NewtonSchool Studio</span><i>{html.escape(label)}</i></header>'


def page(slug, rows, y, z):
    return f"""{styles(y, z)}
{header(field(slug, "industry"))}
<h1>{html.escape(field(slug, "name"))}</h1><p>{html.escape(TAGLINES[slug])}</p>
{scene(rows, {**BASE, "y": y, "z": z})}"""


HOME_SCALE = 7
HOME_COLOURS = ("#0673f9", "#7f77dd")


def journey_rows():
    """The homepage journey banner, read from components/pixel-art-large.ts so the two stay the same."""
    source = (ROOT / "components" / "pixel-art-large.ts").read_text()
    block = re.search(r'"art-journey": \[(.*?)\]', source, re.S).group(1)
    rows = re.findall(r'"([^"]+)"', block)
    # Leave out the green "LIVE" lettering above the server: shared images don't say whether work is live.
    return [row[:140] + row[140:].replace("g", ".") if y < 8 else row for y, row in enumerate(rows)]


def home_scene(rows, width=W, scale=HOME_SCALE):
    cols = -(-width // scale)
    pad = (cols - len(rows[0])) // 2
    ground = next(y for y, row in enumerate(rows) if set(row) == {"#"})
    colours = {**BASE, "c": "#0673f9"}
    out = []
    for y, row in enumerate(rows):
        fill = "#" if y == ground else "."
        row = fill * pad + row + fill * (cols - pad - len(row))
        x = 0
        while x < len(row):
            run = x
            while run < len(row) and row[run] == row[x]:
                run += 1
            if row[x] != ".":
                out.append(f'<rect x="{x}" y="{y}" width="{run - x}" height="1" fill="{colours[row[x]]}"/>')
            x = run
    return f'<svg viewBox="0 0 {cols} {len(rows)}" width="{cols * scale}" height="{len(rows) * scale}" shape-rendering="crispEdges">{"".join(out)}</svg>'


def home_page():
    return f"""{styles(*HOME_COLOURS, title=72)}
{header("Problem-to-production engineering")}
<h1>Hard problems.<br><b>Software in production.</b></h1><p>One accountable team, from architecture to release and handover.</p>
{home_scene(journey_rows())}"""


def sprite(name):
    source = (ROOT / "components" / "pixel-icon.tsx").read_text()
    block = re.search(rf'"{name}": \[(.*?)\]', source, re.S).group(1)
    return re.findall(r'"([^"]+)"', block)


def pod_members():
    """The delivery pod from components/pixel-pod.tsx: role, sprite and colours, so the card matches the site."""
    source = (ROOT / "components" / "pixel-pod.tsx").read_text()
    pattern = r'role: "([^"]+)", sprite: "([^"]+)", shirt: "(#\w+)", hair: "(#\w+)", skin: "(#\w+)"'
    return re.findall(pattern, source)


def pixel_svg(rows, colours, scale):
    out = []
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            run = x
            while run < len(row) and row[run] == row[x]:
                run += 1
            if row[x] != ".":
                out.append(f'<rect x="{x}" y="{y}" width="{run - x}" height="1" fill="{colours[row[x]]}"/>')
            x = run
    return f'<svg viewBox="0 0 {len(rows[0])} {len(rows)}" width="{len(rows[0]) * scale}" height="{len(rows) * scale}" shape-rendering="crispEdges">{"".join(out)}</svg>'


def ecosystem_page():
    members = []
    for index, (role, name, shirt, hair, skin) in enumerate(pod_members()):
        art = pixel_svg(sprite(name), {**BASE, "a": "#0673f9", "c": shirt, "h": hair, "s": skin}, 10)
        members.append(f'<figure class="{"owner" if index == 0 else ""}">{art}<figcaption>{html.escape(role)}</figcaption></figure>')
    pod = """.pod { position: absolute; left: 0; right: 0; bottom: 0; display: flex; justify-content: center; align-items: flex-end; gap: 44px; padding-bottom: 30px; border-bottom: 0; }
.pod::before { content: ""; position: absolute; left: 0; right: 0; bottom: 74px; height: 6px; background: #111311; }
.pod figure { display: flex; flex-direction: column; align-items: center; gap: 30px; width: 150px; }
.pod svg { position: static; }
.pod figure.owner { margin-right: 36px; }
.pod figcaption { font: 500 17px "Fira Code"; letter-spacing: .04em; text-transform: uppercase; white-space: nowrap; color: #5e625d; }
.pod figure.owner figcaption { color: #0673f9; }"""
    return f"""{styles(*HOME_COLOURS, title=72, extra=pod)}
{header("The Studio model")}
<h1>Engineering ecosystem</h1><p>One named technical owner. A focused engineering pod.</p>
<div class="pod">{"".join(members)}</div>"""


# Email header: 1200 x 400, shown at 600 x 200 in email so it stays sharp on high-density screens.
EMAIL_W, EMAIL_H = 1200, 400
EMAIL_OUT = ROOT / "design" / "email"


def email_page():
    return f"""{styles(*HOME_COLOURS, EMAIL_W, EMAIL_H, title=50, extra="h1 {{ padding-top: 26px; }}")}
{header("Problem-to-production engineering")}
<h1>Hard problems. <b>Software in production.</b></h1>
{home_scene(journey_rows(), EMAIL_W, 5)}"""


def render(chrome, tmp, target, markup, width=W, height=H):
    source = Path(tmp) / f"{target.stem}.html"
    source.write_text(markup)
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--user-data-dir={tmp}/profile", "--virtual-time-budget=3000", f"--window-size={width},{height}", f"--screenshot={target}", source.as_uri()], check=True, capture_output=True, timeout=60)
    size = struct.unpack(">II", target.read_bytes()[16:24])
    if size != (width, height):
        raise SystemExit(f"{target.name} is {size[0]} x {size[1]}, expected {width} x {height}")
    print(f"Wrote {target.relative_to(ROOT)} ({target.stat().st_size // 1024} KB)")


def main():
    chrome, colours = find_chrome(), cover_colours()
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for slug, pair in covers.build().items():
            render(chrome, tmp, OUT / f"{slug}.png", page(slug, pair["wide"], *colours[slug]))
        render(chrome, tmp, OUT / "home.png", home_page())
        render(chrome, tmp, OUT / "ecosystem.png", ecosystem_page())
        EMAIL_OUT.mkdir(parents=True, exist_ok=True)
        render(chrome, tmp, EMAIL_OUT / "newtonschool-studio-email-header.png", email_page(), EMAIL_W, EMAIL_H)


if __name__ == "__main__":
    main()
