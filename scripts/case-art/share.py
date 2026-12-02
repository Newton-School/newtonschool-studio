"""Builds images for emails and WhatsApp in design/share/, in the same style as the link previews.

Run from the repo root:  python3 -B scripts/case-art/share.py
Needs Google Chrome or Chromium (see social.py). Writes design/share/index.html to review them all.
"""
import html
import re
import tempfile
from pathlib import Path

import covers
from social import BASE, ROOT, TAGLINES, cover_colours, field, find_chrome, journey_rows, pod_members, render, sprite

OUT = ROOT / "design" / "share"
BLUE, VIOLET = "#0673f9", "#7f77dd"
LOGO = (ROOT / "public" / "newtonschool-studio-logo.png").as_uri()
SITE = "newtonschool-studio.newtonschool.co"
GATES = ["Problem contract", "System contract", "Executable acceptance", "Production evidence", "Ownership transfer"]
GATE_ICONS = ["gate-problem", "gate-system", "gate-accept", "gate-evidence", "gate-transfer"]
STAGES = ["Frame", "Architect", "Build", "Prove", "Transfer"]

THEMES = {
    "light": {"bg": "#fafaf7", "text": "#111311", "muted": "#5e625d", "glow": 24, "art": {}},
    # Dark: outlines turn light and fills turn dark, so the pixel art still reads.
    "dark": {"bg": "#0a0e15", "text": "#f4f7fb", "muted": "#99a5b4", "glow": 30, "art": {"#": "#e8ecf2", "f": "#1b2230", "d": "#232b3a", "m": "#5d6675", "k": "#2a3140", "w": "#8f9ab8"}},
}


def large(name):
    source = (ROOT / "components" / "pixel-art-large.ts").read_text()
    block = re.search(rf'"{name}": \[(.*?)\]', source, re.S).group(1)
    return re.findall(r'"([^"]+)"', block)


def svg(rows, colours, scale, cols=None, ground=None):
    """Pixel grid to SVG. With cols, the grid is centred in that many columns and the ground row runs edge to edge."""
    width = len(rows[0])
    pad = (cols - width) // 2 if cols else 0
    total = cols or width
    out = []
    for y, row in enumerate(rows):
        edge = "#" if y == ground else "."
        row = edge * pad + row + edge * (total - pad - width)
        x = 0
        while x < len(row):
            run = x
            while run < len(row) and row[run] == row[x]:
                run += 1
            if row[x] != "." and row[x] in colours:
                out.append(f'<rect x="{x}" y="{y}" width="{run - x}" height="1" fill="{colours[row[x]]}"/>')
            x = run
    return f'<svg viewBox="0 0 {total} {len(rows)}" width="{total * scale}" height="{len(rows) * scale}" shape-rendering="crispEdges">{"".join(out)}</svg>'


def palette(theme, y=BLUE, z=VIOLET, **extra):
    return {**BASE, "a": BLUE, "c": BLUE, "y": y, "z": z, **THEMES[theme]["art"], **extra}


def journey(theme, scale, width):
    rows = journey_rows()
    ground = next(i for i, row in enumerate(rows) if set(row) == {"#"})
    return svg(rows, palette(theme), scale, -(-width // scale), ground)


def pod(theme, scale, gap, labels=True):
    people = []
    for index, (role, name, shirt, hair, skin) in enumerate(pod_members()):
        art = svg(sprite(name), palette(theme, c=shirt, h=hair, s=skin), scale)
        caption = f"<figcaption>{html.escape(role)}</figcaption>" if labels else ""
        people.append(f'<figure class="{"owner" if index == 0 else ""}">{art}{caption}</figure>')
    return f'<div class="pod" style="gap:{gap}px">{"".join(people)}</div>'


def gates(theme, scale, vertical=False):
    items = []
    for index, (name, icon) in enumerate(zip(GATES, GATE_ICONS)):
        items.append(f'<li>{svg(large(icon), palette(theme), scale)}<span><i>0{index + 1} · {STAGES[index]}</i>{name}</span></li>')
    return f'<ol class="gates {"vertical" if vertical else ""}">{"".join(items)}</ol>'


def card(width, height, theme, body, y=BLUE, z=VIOLET, extra=""):
    t = THEMES[theme]
    fonts = ROOT / "scripts" / "one-pager"
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family: "Mona Sans"; src: url("{(fonts / 'Mona-Sans.woff2').as_uri()}"); font-weight: 200 900; }}
@font-face {{ font-family: "Fira Code"; src: url("{(fonts / 'fira-500.woff2').as_uri()}"); font-weight: 500; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ position: relative; width: {width}px; height: {height}px; overflow: hidden; color: {t["text"]}; font-family: "Mona Sans"; background:
  radial-gradient({width * .64}px {height * .6}px at 0 0, color-mix(in srgb, {y} {t["glow"]}%, transparent), transparent),
  radial-gradient({width * .64}px {height * .6}px at 100% 0, color-mix(in srgb, {z} {t["glow"]}%, transparent), transparent), {t["bg"]}; }}
.brand {{ display: flex; align-items: center; gap: 12px; font-size: 24px; font-weight: 650; }}
.brand img {{ width: 36px; height: 36px; }}
.label {{ font: 500 18px "Fira Code"; letter-spacing: .04em; text-transform: uppercase; color: {t["muted"]}; }}
.top {{ display: flex; align-items: center; justify-content: space-between; }}
h1 {{ font-weight: 680; line-height: 1; letter-spacing: -.045em; }}
h1 b {{ color: {y}; font-weight: inherit; }}
p {{ font-weight: 500; line-height: 1.25; letter-spacing: -.02em; }}
.muted {{ color: {t["muted"]}; }}
.url {{ font: 500 20px "Fira Code"; color: {t["muted"]}; }}
.scene {{ position: absolute; left: 0; bottom: 0; line-height: 0; }}
.pod {{ display: flex; justify-content: center; align-items: flex-end; }}
.pod figure {{ display: flex; flex-direction: column; align-items: center; gap: 18px; }}
.pod figcaption {{ font: 500 16px "Fira Code"; letter-spacing: .04em; text-transform: uppercase; white-space: nowrap; color: {t["muted"]}; }}
.pod figure.owner figcaption {{ color: {BLUE}; }}
.gates {{ display: flex; justify-content: space-between; list-style: none; }}
.gates li {{ display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center; font-size: 20px; font-weight: 600; line-height: 1.2; }}
.gates li span {{ display: grid; gap: 6px; }}
.gates i {{ font: 500 14px "Fira Code"; font-style: normal; letter-spacing: .04em; text-transform: uppercase; color: {BLUE}; }}
.gates.vertical {{ flex-direction: column; gap: 30px; }}
.gates.vertical li {{ flex-direction: row; text-align: left; gap: 32px; font-size: 40px; }}
.gates.vertical i {{ font-size: 18px; }}
.gates svg {{ color: {t["text"]}; }}
{extra}</style>{body}"""


def brand():
    return f'<div class="brand"><img src="{LOGO}">NewtonSchool Studio</div>'


# ---------- Email: 1200 x 400 headers, shown at 600 x 200 ----------

def email_journey(theme):
    return card(1200, 400, theme, f"""<div style="padding:36px 56px 0"><div class="top">{brand()}<span class="label">Problem-to-production engineering</span></div>
<h1 style="font-size:50px;padding-top:26px">Hard problems. <b>Software in production.</b></h1></div>
<div class="scene">{journey(theme, 5, 1200)}</div>""")


def email_pod(theme):
    return card(1200, 400, theme, f"""<div style="padding:36px 56px 0"><div class="top">{brand()}<span class="label">The Studio model</span></div>
<h1 style="font-size:41px;padding-top:28px">One named technical owner. <b>A focused engineering pod.</b></h1></div>
<div class="scene" style="right:0;bottom:26px">{pod(theme, 6, 70)}</div>""", extra=f".scene::before {{ content: ''; position: absolute; left: 0; right: 0; bottom: 34px; height: 5px; background: {THEMES[theme]['text']}; }}")


def email_gates(theme):
    return card(1200, 400, theme, f"""<div style="padding:36px 56px 0"><div class="top">{brand()}<span class="label">How we work</span></div>
<h1 style="font-size:40px;padding-top:22px">Five gates between a hard problem and <b>software in production.</b></h1>
<div style="padding-top:30px">{gates(theme, 4)}</div></div>""")


# ---------- Email: 1200 x 560 case study banners, shown at 600 x 280 ----------

def email_case(slug, y, z, rows):
    return card(1200, 560, "light", f"""<div style="padding:36px 56px 0"><div class="top">{brand()}<span class="label">{html.escape(field(slug, "industry"))}</span></div>
<h1 style="font-size:58px;padding-top:22px">{html.escape(field(slug, "name"))}</h1><p style="font-size:26px;padding-top:12px">{html.escape(TAGLINES[slug])}</p></div>
<div class="scene">{svg(rows, palette("light", y, z), 6, 200, covers.B)}</div>""", y, z)


# ---------- Email: 1200 x 240 signature banner, shown at 600 x 120 ----------

def signature(theme="light"):
    ink = THEMES[theme]["text"]
    return card(1200, 240, theme, f"""<div style="padding:44px 56px 0;max-width:720px">{brand()}
<p style="font-size:30px;padding-top:20px">Hard problems. <b style="color:{BLUE}">Software in production.</b></p><p class="url" style="padding-top:12px">{SITE}</p></div>
<div class="scene" style="left:auto;right:48px;bottom:30px">{pod(theme, 4, 22, labels=False)}</div>""", extra=f".scene::after {{ content: ''; position: absolute; left: -48px; right: -48px; bottom: -6px; height: 4px; background: {ink}; }}")


def signature_slim():
    """A single-line signature: 1200 x 120, shown at 600 x 60."""
    return card(1200, 120, "light", f"""<div style="display:flex;align-items:center;gap:28px;height:120px;padding:0 48px">{brand()}
<span style="width:2px;height:40px;background:#c9cfd8"></span>
<p style="font-size:26px">Hard problems. <b style="color:{BLUE}">Software in production.</b></p></div>
<div class="scene" style="left:auto;right:40px;bottom:22px">{pod("light", 3, 14, labels=False)}</div>""", extra=".scene::after { content: ''; position: absolute; left: -40px; right: -40px; bottom: -4px; height: 3px; background: #111311; }")


# ---------- WhatsApp: 1080 x 1080 squares ----------

def square_hero(theme):
    return card(1080, 1080, theme, f"""<div style="padding:64px 64px 0"><div class="top">{brand()}</div>
<span class="label" style="display:block;padding-top:120px">Problem-to-production engineering</span>
<h1 style="font-size:112px;padding-top:24px">Hard problems.<br><b>Software in production.</b></h1>
<p style="font-size:34px;padding-top:30px" class="muted">One accountable team, from architecture to release and handover.</p></div>
<div class="scene">{journey(theme, 6, 1080)}</div>""")


def square_pod(theme):
    return card(1080, 1080, theme, f"""<div style="padding:64px 64px 0"><div class="top">{brand()}<span class="label">The Studio model</span></div>
<h1 style="font-size:92px;padding-top:110px">One named technical owner.<br><b>A focused engineering pod.</b></h1>
<p style="font-size:32px;padding-top:30px" class="muted">Full-time student engineers from Newton School of Technology, accountable as one delivery team.</p></div>
<div class="scene" style="right:0;bottom:56px">{pod(theme, 9, 36)}</div>""", extra=f".scene::before {{ content: ''; position: absolute; left: 0; right: 0; bottom: 38px; height: 6px; background: {THEMES[theme]['text']}; }}")


def square_gates(theme):
    return card(1080, 1080, theme, f"""<div style="padding:64px"><div class="top">{brand()}<span class="label">How we work</span></div>
<h1 style="font-size:76px;padding:70px 0 56px">Five gates to <b>software in production.</b></h1>
{gates(theme, 6, vertical=True)}</div><p class="url" style="position:absolute;left:64px;bottom:56px">{SITE}</p>""")


def square_case(slug, y, z, rows):
    return card(1080, 1080, "light", f"""<div style="padding:64px 64px 0"><div class="top">{brand()}<span class="label">Case study</span></div>
<span class="label" style="display:block;padding-top:64px">{html.escape(field(slug, "industry"))}</span>
<h1 style="font-size:80px;padding-top:18px">{html.escape(field(slug, "name"))}</h1><p style="font-size:34px;padding-top:20px">{html.escape(TAGLINES[slug])}</p></div>
<div class="scene">{svg(rows, palette("light", y, z), 12, 90, covers.B)}</div>""", y, z)


# ---------- WhatsApp Status: 1080 x 1920 ----------

def status_hero():
    return card(1080, 1920, "light", f"""<div style="padding:120px 72px 0"><div class="top">{brand()}</div>
<span class="label" style="display:block;padding-top:200px">Problem-to-production engineering</span>
<h1 style="font-size:124px;padding-top:28px">Hard problems.<br><b>Software in production.</b></h1>
<p style="font-size:40px;padding-top:40px" class="muted">One accountable team, from architecture to release and handover.</p></div>
<div style="position:absolute;left:0;right:0;top:1040px">{pod("light", 10, 26)}</div>
<div class="scene" style="top:1330px;bottom:auto">{journey("light", 6, 1080)}</div>
<p class="url" style="position:absolute;left:72px;top:1600px;font-size:28px">{SITE}</p>""")


def jobs():
    colours = cover_colours()
    scenes = covers.build()
    items = [
        ("email", "01-email-header-journey.png", 1200, 400, email_journey("light"), "Email header · journey"),
        ("email", "02-email-header-journey-dark.png", 1200, 400, email_journey("dark"), "Email header · journey, dark"),
        ("email", "03-email-header-pod.png", 1200, 400, email_pod("light"), "Email header · pod"),
        ("email", "04-email-header-pod-dark.png", 1200, 400, email_pod("dark"), "Email header · pod, dark"),
        ("email", "05-email-header-gates.png", 1200, 400, email_gates("light"), "Email header · five gates"),
        ("email", "06-email-signature.png", 1200, 240, signature(), "Email signature"),
        ("email", "06b-email-signature-dark.png", 1200, 240, signature("dark"), "Email signature, dark"),
        ("email", "06c-email-signature-slim.png", 1200, 120, signature_slim(), "Email signature, slim"),
    ]
    for index, slug in enumerate(scenes):
        items.append(("email", f"{7 + index:02d}-email-case-{slug}.png", 1200, 560, email_case(slug, *colours[slug], scenes[slug]["wide"]), f"Email banner · {field(slug, 'name')}"))
    items += [
        ("whatsapp", "12-square-hero.png", 1080, 1080, square_hero("light"), "Square · hero"),
        ("whatsapp", "13-square-hero-dark.png", 1080, 1080, square_hero("dark"), "Square · hero, dark"),
        ("whatsapp", "14-square-pod.png", 1080, 1080, square_pod("light"), "Square · pod"),
        ("whatsapp", "15-square-gates.png", 1080, 1080, square_gates("light"), "Square · five gates"),
        ("whatsapp", "16-square-gates-dark.png", 1080, 1080, square_gates("dark"), "Square · five gates, dark"),
    ]
    for index, slug in enumerate(scenes):
        items.append(("whatsapp", f"{17 + index:02d}-square-case-{slug}.png", 1080, 1080, square_case(slug, *colours[slug], scenes[slug]["phone"]), f"Square · {field(slug, 'name')}"))
    items.append(("whatsapp", "22-status-hero.png", 1080, 1920, status_hero(), "WhatsApp Status · hero"))
    return items


def main():
    chrome = find_chrome()
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for group, name, width, height, markup, title in jobs():
            folder = OUT / group
            folder.mkdir(parents=True, exist_ok=True)
            render(chrome, tmp, folder / name, markup, width, height)
            rows.append(f'<figure><img src="{group}/{name}" style="max-width:{min(width, 600)}px"><figcaption><b>{html.escape(title)}</b> · {width} × {height} · {group}/{name}</figcaption></figure>')
    (OUT / "index.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>Share images</title><style>
body {{ margin: 0; padding: 40px; background: #e9eae5; font: 15px system-ui; }} h1 {{ margin: 0 0 24px; }}
figure {{ display: inline-block; vertical-align: top; margin: 0 24px 32px 0; }} img {{ display: block; width: 100%; box-shadow: 0 1px 4px #0003; }}
figcaption {{ margin-top: 8px; color: #444; }}</style><h1>Share images</h1>{"".join(rows)}""")
    print(f"Review sheet: {(OUT / 'index.html').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
