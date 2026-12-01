"""Spot art: small scenes beside one idea in the article. All 64 x 32."""
import math
from kit import *

W, H, B = 64, 32, 29


def new():
    g = grid(W, H)
    hl(g, 0, W - 1, B)
    return g


def bubble(g, x, y, c):
    soft(g, x, y, 9, 8, c)


# ---------- Zuvees ----------
def channels():
    g = grid(W, H)
    # web, two marketplaces, phone, chat
    tops = [2, 15, 28, 41, 54]
    for x in tops:
        vl(g, x + 4, 11, 15, "m")
    hl(g, tops[0] + 4, tops[-1] + 4, 15, "m")
    vl(g, 32, 15, 18, "a")
    box(g, 1, 2, 10, 8, "f"); hl(g, 2, 9, 3, "a"); hl(g, 3, 6, 6, "m")
    for x, c in ((15, "y"), (28, "z")):
        box(g, x, 4, 9, 6, "f")
        for i in range(3):
            rect(g, x + i * 3, 1, 3, 3, c if i % 2 == 0 else "f")
        hl(g, x, x + 8, 1); box(g, x + 3, 6, 3, 4, c)
    box(g, 42, 1, 7, 10, "k"); rect(g, 43, 3, 5, 5, "a"); put(g, 45, 9, "w")
    soft(g, 54, 2, 10, 7, "g"); put(g, 56, 9, "#"); put(g, 57, 9, "#"); put(g, 56, 10, "#")
    for i in range(3):
        put(g, 56 + i * 2, 5, "f")
    # one shelf of shared stock
    box(g, 14, 19, 37, 11, "f")
    for i in range(5):
        stamp(g, ROSE, 17 + i * 7, 20, {"y": "z", "z": "y"} if i % 2 else None)
    hl(g, 12, 52, 30); hl(g, 12, 52, 29, "b"); hl(g, 12, 52, 28)
    return rows(g)


def cart(g, x, c, flip=False):
    art = ["##.........", "..#########", "..#ccccccc#", "...#ccccc#.", "...#######.", "....#...#..", "...###.###.", "....#...#.."]
    stamp(g, art, x, B - 8, {"c": c}, flip)


def reserve():
    g = new()
    bouquet(g, 25, 7, 1)
    rect(g, 22, 18, 19, 11, "z"); box(g, 22, 18, 19, 11, "z")
    stamp(g, LOCK, 28, 20, {"b": "f"})
    cart(g, 4, "g")
    cart(g, 49, "d", True)
    line(g, 13, 17, 20, 10, "g"); line(g, 14, 17, 21, 10, "g")
    stamp(g, CHECK, 5, 9)
    line(g, 43, 10, 50, 17, "m", 2)
    stamp(g, CROSS, 54, 10)
    return rows(g)


def video():
    g = new()
    person(g, 3, B - 1, "v", "t", reach=True, long=True)
    bouquet(g, 13, 10, 1)
    for i in range(4):
        put(g, 29 + i * 2, 15, "a")
    box(g, 39, 1, 19, 28, "k")
    rect(g, 41, 4, 15, 19, "f")
    bouquet(g, 42, 5, 1)
    hl(g, 46, 50, 26, "w")
    soft(g, 52, 16, 11, 10, "f"); stamp(g, CHECK, 54, 18)
    rect(g, 43, 5, 2, 2, "b")
    return rows(g)


def sixty():
    g = new()
    disc(g, 16, 14, 13, "f", "#")
    for dx, dy in ((0, -10), (10, 0), (0, 10), (-10, 0)):
        rect(g, 16 + dx, 14 + dy, 1, 1, "#")
    # the whole hour, shown as a ring
    for k in range(60):
        a = 2 * math.pi * k / 60
        put(g, 16 + round(11 * math.sin(a)), 14 - round(11 * math.cos(a)), "y")
    vl(g, 16, 6, 14); hl(g, 16, 20, 14)
    for i, c in enumerate("gazb"):
        box(g, 34 + i * 7, 19, 8, 10, c)
    stamp(g, ["..f..", ".fff.", "..f.."], 36, 22)
    stamp(g, ["ff", "ff"], 45, 23); stamp(g, ["..f", "f.f", ".f."], 51, 22); hl(g, 57, 59, 23, "f")
    bouquet(g, 42, 8, 1)
    return rows(g)


# ---------- University ERP ----------
def monolith():
    g = new()
    box(g, 8, 4, 48, 25, "f")
    rect(g, 7, 1, 50, 4, "y"); box(g, 7, 1, 50, 4, "y")
    for x in (24, 40):
        vl(g, x, 5, 28)
    hl(g, 8, 55, 16)
    rect(g, 11, 8, 10, 5, "k"); hl(g, 13, 17, 10, "w")                      # academics
    box(g, 27, 9, 11, 4, "a"); vl(g, 29, 13, 15); vl(g, 35, 13, 15)          # hostel bed
    put(g, 28, 8, "f"); rect(g, 28, 10, 2, 2, "f")
    disc(g, 48, 11, 3, "b", "#"); vl(g, 48, 10, 12)                          # fees
    box(g, 12, 19, 9, 9, "z"); put(g, 18, 24, "b")                           # gate
    hl(g, 27, 37, 21); hl(g, 28, 36, 22, "b"); hl(g, 29, 35, 23, "b"); hl(g, 30, 34, 24)  # mess
    stamp(g, ["#####", "#fff#", "#mmf#", "#fff#", "#mff#", "#####"], 46, 20)  # documents
    return rows(g)


def expiring():
    g = new()
    stamp(g, DOC, 3, 13)
    for i in range(4):
        x = 17 + i * 6
        soft(g, x, 17, 7, 5, None, "a" if i < 2 else "m")
    put(g, 36, 15, "b"); put(g, 38, 13, "b"); put(g, 38, 24, "b"); put(g, 36, 25, "b")
    stamp(g, CROSS, 43, 17)
    hg = ["#########", ".#fffff#.", ".#fbbbf#.", "..#fbf#..", "...#b#...", "...#b#...", "..#fbf#..", ".#fbbbf#.", ".#bbbbb#.", "#########"]
    stamp(g, hg, 52, 18)
    return rows(g)


def bluegreen():
    g = new()
    server(g, 46, 1, 15, 12, "a")
    server(g, 46, 16, 15, 12, "g")
    rect(g, 47, 2, 13, 1, "a"); rect(g, 47, 17, 13, 1, "g")
    # three steps of traffic to the green server: 1, 5 and 10 parts in 10
    for i, n in enumerate((1, 5, 10)):
        x = 3 + i * 13
        for k in range(10):
            rect(g, x, 25 - k * 2, 8, 1, "g" if k < n else "a")
        box(g, x - 1, 5, 10, 23, None)
        if i < 2:
            put(g, x + 10, 15, "#"); put(g, x + 11, 16, "#"); put(g, x + 10, 17, "#")
    hl(g, 39, 44, 7, "m", 2); hl(g, 39, 44, 22, "g")
    return rows(g)


def callbacks():
    g = new()

    def env(x, y, c):
        box(g, x, y, 10, 7, "f")
        line(g, x + 1, y + 1, x + 4, y + 4, c)
        line(g, x + 8, y + 1, x + 5, y + 4, c)

    for x, y, c in ((1, 2, "b"), (6, 10, "a"), (1, 19, "b")):
        env(x, y, c)
    hl(g, 13, 18, 5, "m", 2); hl(g, 18, 20, 13, "m", 2); hl(g, 13, 18, 22, "m", 2)
    for j in range(7):
        hl(g, 21 + j, 39 - j, 6 + j, "z")
        put(g, 21 + j, 6 + j, "#"); put(g, 39 - j, 6 + j, "#")
    hl(g, 20, 40, 5); rect(g, 28, 13, 5, 7, "z"); vl(g, 27, 13, 20); vl(g, 33, 13, 20)
    box(g, 25, 21, 11, 8, "k"); hl(g, 27, 31, 24, "w"); put(g, 33, 24, "g")
    stamp(g, ARROW, 38, 23)
    env(47, 21, "a")
    stamp(g, CHECK, 49, 12)
    return rows(g)


def alarm():
    g = new()
    box(g, 2, 5, 24, 24, "f"); rect(g, 3, 6, 22, 4, "y")
    vl(g, 8, 3, 6); vl(g, 19, 3, 6)
    for r in range(3):
        for c in range(4):
            x, y = 5 + c * 5, 13 + r * 5
            rect(g, x, y, 3, 3, "b" if (r, c) == (1, 2) else "g")
    hl(g, 28, 33, 19, "b", 2)
    bell = ["......#......", ".....#b#.....", "....#bbb#....", "...#bbbbb#...", "...#bfbbb#...", "...#bfbbb#...", "..#bbfbbbb#..", "..#bbbbbbb#..", ".#bbbbbbbbb#.", "#############", ".....###....."]
    stamp(g, bell, 40, 12)
    for x, y in ((37, 11), (36, 13), (36, 15), (55, 11), (56, 13), (56, 15)):
        put(g, x, y, "y"); put(g, x, y + 1, "y")
    hl(g, 44, 48, 25); vl(g, 46, 23, 28)
    return rows(g)


# ---------- AI estimating ----------
def tokens():
    g = new()

    def photo(x, y, w, h):
        box(g, x, y, w, h, "a")
        for j in range(max(1, h // 3)):
            hl(g, x + w // 2 - j, x + w // 2 + j, y + h // 3 + j, "y")
        rect(g, x + w // 2 - h // 6, y + 2 * h // 3, max(2, h // 3), h - 2 * h // 3 - 1, "f")

    photo(2, 22, 8, 7)
    photo(16, 17, 14, 12)
    photo(37, 10, 21, 19)
    # tokens grow 1, 4, 16
    rect(g, 4, 19, 3, 2, "b")
    for k in range(4):
        rect(g, 17 + (k % 4) * 3, 14, 2, 2, "b")
    for k in range(16):
        rect(g, 36 + (k % 8) * 3, 4 + (k // 8) * 3, 2, 2, "b")
    return rows(g)


def small_house(g, x, w=27):
    for j in range(5):
        hl(g, x + 2 + j * 2, x + w - 3 - j * 2, 8 - j, "m")
    hl(g, x - 1, x + w, 9)
    box(g, x, 9, w, 20, "y")


def miss():
    g = new()
    # a miss: the second window has no detection, so the contractor adds it
    small_house(g, 2)
    for x in (6, 18):
        box(g, x, 16, 7, 7, "a")
    box(g, 4, 14, 11, 11, None, "g")
    stamp(g, ["..g..", "..g..", "ggggg", "..g..", "..g.."], 25, 1)
    # a false positive: a detection on an empty wall
    small_house(g, 35)
    box(g, 39, 16, 7, 7, "a")
    box(g, 37, 14, 11, 11, None, "g")
    box(g, 50, 14, 10, 11, "f", "b")
    stamp(g, CROSS, 53, 17)
    return rows(g)


def tiers():
    g = new()
    box(g, 4, 22, 34, 7, "w")
    for i, (x, w, c) in enumerate(((7, 28, "z"), (10, 22, "y"), (13, 16, "b"))):
        box(g, x, 17 - i * 5, w, 6, c)
        stamp(g, ["f.f", ".f.", "f.f"], x + w // 2 - 1, 18 - i * 5 + (0))
    stamp(g, ARROW, 40, 15)
    box(g, 48, 5, 15, 24, "f"); rect(g, 49, 6, 13, 4, "y")
    for y in (13, 16, 19):
        hl(g, 51, 59, y, "m")
    rect(g, 51, 23, 9, 3, "g")
    return rows(g)


def blueprint():
    """Designed, not built: outline only, no filled or lit objects."""
    g = grid(W, H)
    for y in range(1, H, 5):
        hl(g, 1, W - 1, y, "d", 5)

    def dashed(x, y, w, h):
        for k in range(w):
            if k % 3 != 2:
                put(g, x + k, y, "a"); put(g, x + k, y + h - 1, "a")
        for k in range(h):
            if k % 3 != 2:
                put(g, x, y + k, "a"); put(g, x + w - 1, y + k, "a")

    dashed(25, 10, 14, 13)
    for y in (13, 16, 19):
        hl(g, 28, 35, y, "a")
    for x, y in ((3, 2), (3, 20), (50, 2), (50, 20)):
        dashed(x, y, 11, 10)
    for x0, y0, x1, y1 in ((14, 7, 24, 14), (14, 25, 24, 18), (39, 14, 49, 7), (39, 18, 49, 25)):
        line(g, x0, y0, x1, y1, "a", 1)
    return rows(g)


# ---------- Scheme finder ----------
def profile():
    g = new()
    box(g, 1, 7, 19, 22, "f")
    disc(g, 10, 13, 3, "y"); rect(g, 6, 18, 9, 3, "y")
    hl(g, 4, 16, 23, "m"); hl(g, 4, 13, 25, "m")
    for j in range(6):
        hl(g, 25 + j, 37 - j, 9 + j, "z"); put(g, 25 + j, 9 + j, "#"); put(g, 37 - j, 9 + j, "#")
    hl(g, 24, 38, 8); box(g, 29, 15, 5, 8, "z")
    for i, (x, y) in enumerate(((25, 1), (31, 3), (36, 0))):
        rect(g, x, y, 3, 4, "m" if i != 1 else "y")
    stamp(g, ARROW, 38, 18)
    for i in range(2):
        box(g, 47, 7 + i * 11, 16, 10, "f")
        hl(g, 49, 54, 10 + i * 11, "y"); hl(g, 49, 52, 13 + i * 11, "m")
        stamp(g, CHECK, 55, 9 + i * 11)
    return rows(g)


def schema():
    g = new()
    box(g, 1, 1, 17, 8, "f"); rect(g, 2, 2, 15, 2, "y"); hl(g, 3, 13, 6, "m")
    box(g, 4, 11, 9, 9, "f"); rect(g, 6, 13, 3, 3, "b"); hl(g, 6, 10, 17, "m")
    box(g, 1, 22, 14, 7, "f"); hl(g, 3, 11, 24, "z"); hl(g, 3, 8, 26, "m")
    for y in (5, 15, 25):
        line(g, 20, y, 28, 15, "m", 2)
    stamp(g, ARROW, 29, 13)
    box(g, 38, 2, 25, 27, "f"); rect(g, 39, 3, 23, 4, "z")
    for i, c in enumerate("yyyy"):
        y = 9 + i * 5
        rect(g, 41, y, 3, 3, c); hl(g, 46, 59, y + 1)
    for y in (13, 18, 23):
        hl(g, 39, 61, y, "d")
    return rows(g)


def keys():
    g = new()
    person(g, 1, B - 1, "a", "t", reach=True)
    stamp(g, KEY, 13, 18)
    stamp(g, ARROW, 25, 18, {"#": "m"})
    person(g, 32, B - 1, "y", "s", reach=True, flip=True, long=True)
    server(g, 46, 5, 16, 24)
    return rows(g)


# ---------- System Design Simulator ----------
def same_seed():
    g = new()
    pattern = [3, 7, 5, 10, 8, 12, 6, 9]
    for x in (1, 41):
        box(g, x, 8, 22, 21, "f"); rect(g, x + 1, 9, 20, 2, "a")
        for i, v in enumerate(pattern):
            rect(g, x + 3 + i * 2, 27 - v, 1, v, "g" if v < 10 else "b")
    for y in (17, 20):
        hl(g, 28, 35, y)
    # the seed
    soft(g, 28, 1, 8, 8, "b"); rect(g, 30, 3, 1, 1, "#"); rect(g, 33, 6, 1, 1, "#"); rect(g, 33, 3, 1, 1, "#"); rect(g, 30, 6, 1, 1, "#")
    line(g, 26, 5, 14, 5, "m", 1); vl(g, 12, 5, 7, "m"); line(g, 38, 5, 50, 5, "m", 1); vl(g, 52, 5, 7, "m")
    return rows(g)


def one_engine():
    g = grid(W, H)
    for (x0, y0, x1, y1) in ((14, 6, 25, 12), (14, 25, 25, 19), (49, 6, 38, 12), (49, 25, 38, 19)):
        line(g, x0, y0, x1, y1, "a")
    box(g, 24, 8, 16, 16, "k"); disc(g, 32, 16, 5, "a"); disc(g, 32, 16, 2, "f")
    for dx, dy in ((0, -6), (0, 6), (-6, 0), (6, 0)):
        rect(g, 31 + dx, 15 + dy, 2, 2, "a")
    box(g, 1, 1, 14, 11, "f"); rect(g, 3, 4, 3, 3, "a"); rect(g, 10, 4, 3, 3, "g"); hl(g, 6, 9, 5)       # canvas
    box(g, 1, 20, 14, 11, "k"); put(g, 3, 23, "g"); put(g, 4, 24, "g"); put(g, 3, 25, "g"); hl(g, 6, 9, 26, "w")  # command line
    box(g, 49, 1, 14, 11, "f"); stamp(g, CHECK, 52, 3)                                                   # grader
    box(g, 49, 20, 14, 11, "f"); hl(g, 51, 58, 23, "z"); hl(g, 51, 60, 26, "m"); hl(g, 51, 56, 28, "m")   # question studio
    return rows(g)


def hockey():
    """Mean wait in an M/M/1 queue grows as load / (1 - load)."""
    g = grid(W, H)
    vl(g, 5, 1, 28); hl(g, 5, 61, 28)
    for y in (8, 15, 22):
        hl(g, 8, 60, y, "d", 3)
    prev = None
    for i in range(0, 55):
        load = i / 56
        y = 27 - round(load / (1 - load) * 1.0)
        if y < 1:
            break
        if prev:
            c = "g" if load < 0.7 else "b" if load < 0.9 else "y"
            line(g, prev[0], prev[1], 6 + i, y, c); line(g, prev[0], prev[1] - 1, 6 + i, y - 1, c)
        prev = (6 + i, y)
    vl(g, 62, 1, 28, "m", 2)
    return rows(g)


def gamed():
    g = new()

    def design(x, good):
        box(g, x, 4, 28, 25, "f")
        box(g, x + 3, 12, 6, 6, "k"); box(g, x + 19, 12, 6, 6, "k")
        hl(g, x + 9, x + 18, 15, "a")
        if good:
            box(g, x + 11, 12, 6, 6, "a")
        else:
            box(g, x + 11, 20, 6, 6, "d")
        return x

    design(1, True); design(35, False)
    rect(g, 11, 0, 9, 9, "."); soft(g, 10, 0, 11, 9, "f"); stamp(g, CHECK, 12, 1)
    soft(g, 44, 0, 11, 9, "f"); stamp(g, CROSS, 47, 2)
    return rows(g)


def broken_cache():
    """One block is 664 requests: 4 blocks (2,656) reach the cache, 8 blocks (5,312) reach the database."""
    g = new()
    box(g, 12, 11, 14, 18, "f"); rect(g, 13, 12, 12, 3, "a")
    line(g, 19, 16, 16, 20); line(g, 16, 20, 21, 23); line(g, 21, 23, 18, 27)
    for k in range(4):
        rect(g, 13 + (k % 4) * 3, 6, 2, 3, "g")
    hl(g, 28, 34, 20); stamp(g, ARROW, 30, 18)
    hl(g, 42, 57, 11); rect(g, 41, 12, 18, 16, "z"); vl(g, 40, 12, 27); vl(g, 59, 12, 27)
    hl(g, 41, 58, 16); hl(g, 41, 58, 22)
    for k in range(8):
        rect(g, 39 + k * 3, 6, 2, 3, "b")
    return rows(g)


SPOTS = {
    "zuvees": {"channels": channels, "reserve": reserve, "video-approval": video, "sixty-minutes": sixty},
    "university-erp": {"monolith": monolith, "expiring-link": expiring, "blue-green": bluegreen, "callbacks": callbacks, "job-alarm": alarm},
    "ai-estimating": {"image-tokens": tokens, "miss-or-false-positive": miss, "pricing-tiers": tiers, "quote-blueprint": blueprint},
    "scheme-finder": {"profile-match": profile, "one-schema": schema, "handover-keys": keys},
    "system-design-simulator": {"same-seed": same_seed, "one-engine": one_engine, "hockey-stick": hockey, "gamed-design": gamed, "broken-cache": broken_cache},
}


def build():
    return {name: {"slug": slug, "rows": fn()} for slug, group in SPOTS.items() for name, fn in group.items()}
