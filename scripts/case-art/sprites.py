"""Pieces used by the interactive explainers."""
from kit import *

B = 47


def crop(fn, w, h):
    g = grid(w, h)
    fn(g)
    out = rows(g)
    while out and not out[-1].strip("."):
        out.pop()
    while out and not out[0].strip("."):
        out.pop(0)
    return out


# ---------- University ERP: three 40-column blocks on one street ----------
def block_classroom():
    g = grid(40, 54)
    box(g, 2, 15, 35, B - 15, "f")
    for j in range(5):
        hl(g, 4 + j * 3, 34 - j * 3, 14 - j, "y")
    hl(g, 1, 37, 15)
    hl(g, 16, 22, 9)
    box(g, 6, 19, 27, 13, "k")
    for y, w in ((22, 9), (25, 14), (28, 11)):
        hl(g, 9, 9 + w, y, "l")
        rect(g, 27, y - 1, 2, 2, "l")
    for i in range(3):
        box(g, 6 + i * 10, 39, 8, 3, "b")
        vl(g, 7 + i * 10, 42, 46)
        vl(g, 12 + i * 10, 42, 46)
    hl(g, 0, 39, B)
    return rows(g)


def block_hostel():
    g = grid(40, 54)
    box(g, 1, 7, 22, B - 7, "f")
    hl(g, 0, 23, 6, "#")
    hl(g, 0, 23, 5, "z")
    for r in range(4):
        for c in range(2):
            box(g, 4 + c * 9, 10 + r * 7, 7, 5, "l" if (r + c) % 2 == 0 else "k")
    box(g, 9, 38, 6, 9, "k")
    # gate with barrier, and a student arriving
    box(g, 25, 24, 5, B - 24, "f")
    box(g, 24, 21, 7, 4, "z")
    rect(g, 26, 28, 3, 3, "l")
    person(g, 30, B - 1, "a", "t")
    hl(g, 0, 39, B)
    return rows(g)


def block_fees():
    g = grid(40, 54)
    box(g, 3, 17, 34, B - 17, "f")
    box(g, 2, 13, 36, 5, "y")
    disc(g, 20, 14, 6, "l", "#")
    vl(g, 20, 11, 17)
    vl(g, 19, 11, 17)
    box(g, 7, 24, 12, 12, "l")
    vl(g, 13, 25, 34)
    box(g, 22, 24, 11, 14, "w")
    rect(g, 24, 26, 7, 3, "k")
    for r in range(2):
        for c in range(3):
            rect(g, 24 + c * 3, 31 + r * 3, 1, 1, "#")
    box(g, 5, 38, 30, 9, "z")
    hl(g, 0, 39, B)
    return rows(g)


def moon():
    return ["...www..", ".wwww...", ".www....", "wwww....", "wwww....", ".www....", ".wwww...", "...www.."]


def sun():
    g = grid(11, 11)
    disc(g, 5, 5, 4, "b")
    return rows(g)


# ---------- AI estimating ----------
def house():
    """72 x 48. Detection boxes in the component use these coordinates."""
    g = grid(72, 48)
    for j in range(11):
        hl(g, 5 + j * 2, 50 - j * 2, 13 - j, "m")
        put(g, 4 + j * 2, 13 - j, "#")
        put(g, 51 - j * 2, 13 - j, "#")
    hl(g, 26, 29, 2)
    box(g, 4, 14, 48, 22, "y")
    for y in range(17, 35, 3):
        hl(g, 5, 50, y, "#", 4)
    hl(g, 2, 53, 13)
    for x in (8, 37):
        box(g, x, 18, 10, 11, "a")
        vl(g, x + 5, 19, 27, "f")
        hl(g, x + 1, x + 8, 23, "f")
    box(g, 22, 19, 11, 17, "b")
    put(g, 30, 28, "#")
    rect(g, 4, 36, 48, 6, "m")
    box(g, 4, 35, 48, 8)
    for x in range(10, 50, 7):
        vl(g, x, 37, 41, "#")
    # porch with a railing
    hl(g, 51, 71, 14)
    hl(g, 52, 70, 15, "z")
    hl(g, 51, 71, 16)
    vl(g, 53, 17, 36, "w")
    vl(g, 69, 17, 36, "w")
    hl(g, 53, 69, 27)
    for x in range(55, 69, 3):
        vl(g, x, 28, 35)
    box(g, 52, 35, 19, 3, "w")
    vl(g, 55, 38, 42)
    vl(g, 67, 38, 42)
    # a bush hides part of the foundation, and a planter hides part of the door
    for x, r in ((9, 3), (15, 2), (4, 2)):
        disc(g, x, 40, r, "g")
    stamp(g, ["..g.g.", ".ggggg", "..gg..", "#zzzz#", ".#zz#."], 28, 31)
    hl(g, 0, 71, 43)
    hl(g, 3, 71, 45, "m", 6)
    return rows(g)


# ---------- Scheme finder: six 16-column machines, then a 24-column exit ----------
MACHINE_ICONS = [
    ["..#####..", "..#fff#..", "..#mmf#..", "..#####..", "....a....", "..a.a.a..", "...aaa...", "....a...."],
    ["......##.", ".....##..", "....##...", "..bbb....", ".bbbb....", "bbbb...g.", "b.b...ggg", ".......g."],
    ["####.....", "#ff#####.", "#ff#fff#.", "####fff#.", "...#fff#.", "...#####.", ".....g...", "....ggg.."],
    ["yyyyyyyyy", ".........", "yyyyyyyyy", "...aaa...", "...aaa...", "...aaa...", "....a....", "....a...."],
    [".#####...", ".#fff#...", ".#mmf####", ".#fff#bb#", ".#mmf#bb#", ".#######.", "....#####", "........."],
    ["..#####..", ".#fffff#.", "#fff#fff#", "#fff#fff#", "#fff##ff#", "#fffffff#", ".#fffff#.", "..#####.."],
]


def line_art():
    g = grid(120, 44)
    for i in range(6):
        x = i * 16
        box(g, x + 1, 1, 14, 13, "d")
        rect(g, x + 2, 2, 12, 1, "y" if i % 2 == 0 else "z")
        stamp(g, MACHINE_ICONS[i], x + 4, 4)
        hl(g, x + 4, x + 11, 14, "#")
        vl(g, x + 1, 14, 22)
        vl(g, x + 14, 14, 22)
    box(g, 0, 23, 97, 4, "w")
    for x in range(3, 95, 5):
        rect(g, x, 24, 2, 2, "#")
    for x in (6, 38, 70, 92):
        vl(g, x, 27, 40)
        vl(g, x + 1, 27, 40, "m")
    # the public portal
    box(g, 99, 1, 20, 22, "f")
    rect(g, 100, 2, 18, 3, "y")
    hl(g, 102, 115, 20, "m")
    vl(g, 108, 23, 25)
    # a person reviewing what the system is unsure about
    line(g, 97, 24, 102, 29, "b", 1)
    box(g, 98, 36, 12, 3, "b")
    vl(g, 99, 39, 40)
    vl(g, 108, 39, 40)
    person(g, 110, 40, "v", "t", long=True)
    hl(g, 0, 119, 41)
    return rows(g)


ITEM_RAW = ["#####..", "#bmf##.", "#mfbf##", "#fmm.f#", "#b.ffm#", "#mfbmf#", "#ffm.b#", "#######"]
ITEM_CLEAN = ["#######", "#yyyyy#", "#fffff#", "#zfmmm#", "#fffff#", "#zfmmm#", "#fffff#", "#######"]


def build():
    out = {
        "rose": ROSE,
        "bouquet-1": crop(lambda g: bouquet(g, 1, 1, 1, mixed=False), 15, 30),
        "bouquet-2": crop(lambda g: bouquet(g, 1, 1, 2, mixed=False), 21, 30),
        "bouquet-3": crop(lambda g: bouquet(g, 1, 1, 3, mixed=False), 27, 34),
        "block-classroom": block_classroom(),
        "block-hostel": block_hostel(),
        "block-fees": block_fees(),
        "moon": moon(),
        "sun": sun(),
        "house": house(),
        "lock": LOCK,
        "line": line_art(),
        "item-raw": ITEM_RAW,
        "item-clean": ITEM_CLEAN,
    }
    g = grid(10, 13)
    server(g, 0, 0, 10, 13, "l")
    out["server"] = rows(g)
    return out
