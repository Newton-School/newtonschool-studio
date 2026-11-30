# Pixel assets

Every pixel asset used on the NewtonSchool Studio site, exported for design, decks, social posts and docs. Open `preview.html` in a browser to see them all.

The source of truth is `components/pixel-icon.tsx`, with the large scenes and gates in `components/pixel-art-large.ts`. Each asset is a character grid, and the site renders it as crisp SVG. The files in this folder are exports, so update the grid first, then re-export.

## Folders

| Folder | Contents |
| --- | --- |
| `svg/ui` | 6 interface glyphs on 8×8 or 9×9 grids: arrows, calendar, sun, moon, quote |
| `svg/icons` | 37 icons on a 12×12 grid: services, trust, packages, fit, production reality, stack, case study emblems and "At a glance" icons |
| `svg/scenes` | 9 scenes: the five "How we work" steps, booking call, FAQ, launch, and the 404 broken pipe |
| `svg/large` | 6 large scenes: the problem-to-production journey (168×34), demo and production (56×36 each), and the startup, operations and institution scenes (32×24 each) |
| `svg/gates` | 5 evidence gate emblems on a 16×16 grid: problem, system, acceptance, evidence, transfer |
| `png/light` | 8× PNGs with dark ink, for light backgrounds |
| `png/dark` | 8× PNGs with light ink, for dark backgrounds |
| `sprites` | The five pod members in their site colours, each with a second animation frame (typing, or the owner's thumbs-up), as SVG and 8× PNG |
| `brand` | Pixel favicon (512), home-screen icon (180) and social preview (1200×630) |

## Palette

| Role | Grid character | Light | Dark |
| --- | --- | --- | --- |
| Ink | `#` | `#111311` | `#f6f7f8` |
| Accent | `a` | `#0673f9` | `#2989ff` |
| Amber | `b` | `#f0a020` | `#f0a020` |
| Green | `g` | `#18b875` | `#18b875` |
| Violet | `v` | `#7f77dd` | `#7f77dd` |
| Light grey | `w` | `#c9cfd8` | `#c9cfd8` |
| Near-black | `k` | `#1b1d22` | `#1b1d22` |
| Navy | `p` | `#2c3e5c` | `#2c3e5c` |
| Skin, hair, shirt | `s`, `h`, `c` | Set per sprite | Set per sprite |

## Rules

- Scale only by whole numbers (2×, 3×, 4×, 8×). Fractional sizes blur the pixels.
- Keep `image-rendering: pixelated` when you resize the PNGs.
- Use pixel art around evidence, never on it. Screenshots, metrics and quotes stay real.
