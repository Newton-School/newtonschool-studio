"""Drawing kit for the case study pixel art. Grids are lists of rows; see README in compose.py."""


def grid(w, h):
    return [["."] * w for _ in range(h)]


def put(g, x, y, c):
    if 0 <= y < len(g) and 0 <= x < len(g[0]):
        g[y][x] = c


def rect(g, x, y, w, h, c):
    for j in range(h):
        for i in range(w):
            put(g, x + i, y + j, c)


def box(g, x, y, w, h, fill=None, edge="#"):
    if fill:
        rect(g, x, y, w, h, fill)
    for i in range(w):
        put(g, x + i, y, edge)
        put(g, x + i, y + h - 1, edge)
    for j in range(h):
        put(g, x, y + j, edge)
        put(g, x + w - 1, y + j, edge)


def soft(g, x, y, w, h, fill, edge="#"):
    """A box with its four corner pixels cut, for a softer object."""
    keep = [(cx, cy, g[cy][cx]) for cx in (x, x + w - 1) for cy in (y, y + h - 1) if 0 <= cy < len(g) and 0 <= cx < len(g[0])]
    box(g, x, y, w, h, fill, edge)
    for cx, cy, c in keep:
        g[cy][cx] = c


def hl(g, x1, x2, y, c="#", step=1):
    for x in range(x1, x2 + 1, step):
        put(g, x, y, c)


def vl(g, x, y1, y2, c="#", step=1):
    for y in range(y1, y2 + 1, step):
        put(g, x, y, c)


def line(g, x0, y0, x1, y1, c="#", dash=0):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err, n = dx + dy, 0
    while True:
        if not dash or (n // dash) % 2 == 0:
            put(g, x0, y0, c)
        if (x0, y0) == (x1, y1):
            return
        n += 1
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def disc(g, cx, cy, r, fill, edge=None):
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            d = x * x + y * y
            if d <= r * r + r * 0.6:
                put(g, cx + x, cy + y, edge if edge and d > (r - 1) * (r - 1) + (r - 1) * 0.6 else fill)


def stamp(g, rows, x, y, remap=None, flip=False):
    remap = remap or {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(reversed(row) if flip else row):
            if ch != ".":
                put(g, x + i, y + j, remap.get(ch, ch))


def rows(g):
    return ["".join(r) for r in g]


# ---- reusable sprites ----
PERSON = [
    "...hhhh...",
    "..hhhhhh..",
    "..hssssh..",
    "..skssks..",
    "..ssssss..",
    "...ssss...",
    "..cccccc..",
    ".cccccccc.",
    ".cccccccc.",
    ".cccccccc.",
    ".sccccccs.",
    "..cccccc..",
    "..pppppp..",
    "..pp..pp..",
    "..pp..pp..",
    "..mm..mm..",
]
PERSON_REACH = PERSON[:6] + [
    "..cccccc..",
    ".ccccccccc",
    ".cccccccss",
    ".cccccc...",
    ".scccccc..",
    "..cccccc..",
] + PERSON[12:]


def person(g, x, base, shirt="a", skin="s", reach=False, flip=False, long=False):
    """Stands with feet on row `base`."""
    art = PERSON_REACH if reach else PERSON
    stamp(g, art, x, base - len(art) + 1, {"c": shirt, "s": skin}, flip)
    if long:
        for yy in range(base - 13, base - 8):
            put(g, x + 2, yy, "h")
            put(g, x + 7, yy, "h")


CHECK = ["......g", ".....gg", "g...gg.", "gg.gg..", ".ggg...", "..g...."]
CROSS = ["b...b", ".b.b.", "..b..", ".b.b.", "b...b"]
ARROW = ["...#..", "....#.", "######", "....#.", "...#.."]
LOCK = [".####.", "#....#", "#....#", "######", "#bbbb#", "#b##b#", "#bbbb#", "######"]
KEY = [".bb......", "b..bbbbbb", "b..b..b.b", ".bb......"]
ROSE = [".yyy.", "yzyyy", "yyzyy", ".yyy.", "..g..", ".gg..", "..gg.", "..g.."]
DOC = ["#######..", "#fffff##.", "#fffff###", "#fmmmff.#", "#fffffff#", "#fmmmmmf#", "#fffffff#", "#fmmmmff#", "#fffffff#", "#########"]
PHONE = ["########", "#kkkkkk#", "#ffffff#", "#ffffff#", "#ffffff#", "#ffffff#", "#ffffff#", "#ffffff#", "#ffffff#", "#kkmmkk#", "########"]


def bouquet(g, x, y, size=1, wrap="w", mixed=True):
    """Sizes 1, 2 and 3 hold 2, 5 and 10 roses, as in the Zuvees example. Returns the width."""
    layouts = {
        1: (13, [(1, 1), (7, 1)]),
        2: (19, [(1, 4), (7, 5), (13, 4), (4, 1), (10, 1)]),
        3: (25, [(1, 6), (7, 7), (13, 7), (19, 6), (2, 2), (8, 3), (14, 2), (19, 2), (5, 0), (11, 0)]),
    }
    w, heads = layouts[size]
    top = max(hy for _, hy in heads) + 3
    depth = 5 + size * 2
    mid = w // 2
    for j in range(depth):
        half = max(1, round((mid - 1) * (1 - j / depth)))
        hl(g, x + mid - half, x + mid + half, y + top + j, wrap)
        put(g, x + mid - half, y + top + j, "#")
        put(g, x + mid + half, y + top + j, "#")
    for k, (hx, hy) in enumerate(heads):
        put(g, x + hx - 1, y + hy + 3, "g")
        put(g, x + hx + 5, y + hy + 3, "g")
        stamp(g, ROSE[:4], x + hx, y + hy, {"y": "z", "z": "y"} if mixed and k % 3 == 2 else None)
    tie = y + top + depth - 3
    hl(g, x + mid - 2, x + mid + 2, tie, "a")
    put(g, x + mid - 3, tie - 1, "a")
    put(g, x + mid + 3, tie - 1, "a")
    return w


def server(g, x, y, w=10, h=16, light="g"):
    box(g, x, y, w, h, "k")
    for r in range(y + 2, y + h - 2, 3):
        hl(g, x + 2, x + w - 5, r, "w")
        put(g, x + w - 3, r, light)


def tree(g, x, base, size=1):
    r = 4 + size
    vl(g, x, base - r, base, "#")
    vl(g, x + 1, base - r, base, "#")
    disc(g, x, base - 2 * r, r, "g", "#")
    for dx, dy in ((-2, -1), (1, -2), (0, 1), (2, 1)):
        put(g, x + dx, base - 2 * r + dy, "#")


def cloud(g, x, y):
    stamp(g, ["...dddd.....", ".ddddddddd..", "dddddddddddd"], x, y)


def ground(g, y, c="#"):
    w = len(g[0])
    hl(g, 0, w - 1, y, c)
    hl(g, 2, w - 1, y + 2, "m", 5)
    hl(g, 4, w - 1, y + 4, "d", 7)
