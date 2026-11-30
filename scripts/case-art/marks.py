"""Small shared art: decision markers, incident pairs, timeline markers, status glyphs and dividers."""
from kit import *


# ---------- decision markers, 16 x 16 ----------
def marker(fn):
    g = grid(16, 16)
    fn(g)
    return rows(g)


def fork(g):
    vl(g, 7, 9, 15); vl(g, 8, 9, 15)
    line(g, 7, 9, 2, 4, "m"); line(g, 8, 9, 3, 4, "m")
    line(g, 7, 9, 12, 4, "a"); line(g, 8, 9, 13, 4, "a"); line(g, 7, 10, 12, 5, "a")
    box(g, 0, 0, 6, 5, "d"); box(g, 10, 0, 6, 5, "a")


def layers(g):
    for i, c in enumerate("abz"):
        box(g, 1 + i, 1 + i * 5, 14 - i * 2, 5, c) if i else box(g, 1, 1, 14, 5, c)


def loop(g):
    # two arrows chasing each other around a square
    hl(g, 3, 13, 3, "a"); hl(g, 3, 13, 4, "a"); vl(g, 3, 3, 8, "a"); vl(g, 4, 3, 8, "a")
    hl(g, 2, 12, 11, "a"); hl(g, 2, 12, 12, "a"); vl(g, 11, 7, 12, "a"); vl(g, 12, 7, 12, "a")
    for k in range(4):
        vl(g, 12 + k, k, 7 - k, "#")
        vl(g, 3 - k, 8 + k, 15 - k, "#")


def shield(g):
    for y in range(1, 15):
        half = 6 if y < 8 else 6 - (y - 7)
        if half < 0:
            break
        hl(g, 8 - half, 7 + half, y, "a")
        put(g, 8 - half, y, "#"); put(g, 7 + half, y, "#")
    hl(g, 2, 13, 0); hl(g, 7, 8, 14)
    stamp(g, CHECK, 4, 4, {"g": "f"})


def human(g):
    stamp(g, ["..hhhh..", ".hhhhhh.", ".hssssh.", ".skssks.", ".ssssss.", "..ssss..", "aaaaaaaa", "aaaaaaaa", "aaaaaaaa", "aaaaaaaa"], 0, 5)
    soft(g, 8, 0, 8, 8, "f")
    stamp(g, ["....g", "...g.", "g.g..", ".g..."], 10, 2)


def funnel(g):
    for j in range(6):
        hl(g, 1 + j, 14 - j, 4 + j, "a"); put(g, 1 + j, 4 + j, "#"); put(g, 14 - j, 4 + j, "#")
    hl(g, 0, 15, 3); box(g, 6, 9, 4, 7, "a")
    for x, c in ((3, "b"), (7, "g"), (11, "b")):
        rect(g, x, 0, 2, 2, c)


def coins(g):
    for i in range(3):
        box(g, 0, 11 - i * 3, 8, 4, "b")
    box(g, 8, 11, 8, 4, "b")
    hl(g, 0, 15, 15)


def lock(g):
    box(g, 4, 0, 8, 9); rect(g, 5, 1, 6, 7, "."); rect(g, 5, 2, 6, 6, ".")
    box(g, 1, 6, 14, 10, "b"); rect(g, 7, 9, 2, 4, "#")


def nodes(g):
    for x, y in ((2, 2), (13, 2), (2, 13), (13, 13)):
        line(g, x, y, 8, 8, "#")
    for x, y in ((0, 0), (11, 0), (0, 11), (11, 11)):
        box(g, x, y, 5, 5, "f")
    box(g, 5, 5, 6, 6, "a")


def handover(g):
    box(g, 0, 6, 6, 10, "a"); box(g, 10, 6, 6, 10, "g")
    hl(g, 3, 11, 2); line(g, 9, 0, 11, 2); line(g, 9, 4, 11, 2)
    stamp(g, ["bb..", "bbbb", "bb.b"], 6, 9)


def repeat(g):
    for x in (0, 11):
        box(g, x, 2, 5, 12, "f")
        for i, c in enumerate("agb"):
            rect(g, x + 1, 4 + i * 3, 3, 2, c)
    hl(g, 6, 9, 6); hl(g, 6, 9, 9)


def rules(g):
    box(g, 1, 0, 14, 16, "f"); rect(g, 2, 1, 12, 2, "a")
    for y in (5, 8, 11):
        rect(g, 4, y, 2, 2, "b"); hl(g, 8, 12, y)


def label(g):
    for j in range(6):
        hl(g, 5 - j, 15, 2 + j, "b"); hl(g, 5 - j, 15, 13 - j, "b")
        for y in (2 + j, 13 - j):
            put(g, 5 - j, y, "#")
    hl(g, 5, 15, 2); hl(g, 5, 15, 13); vl(g, 15, 2, 13)
    rect(g, 4, 7, 2, 2, "f"); hl(g, 8, 12, 6); hl(g, 8, 12, 9)


def check_mark(g):
    box(g, 0, 0, 16, 16, "f")
    for k in (0, 1):
        stamp(g, ["..........g", ".........g.", "........g..", ".......g...", "g.....g....", ".g...g.....", "..g.g......", "...g......."], 2, 3 + k)
        stamp(g, ["..........g", ".........g.", "........g..", ".......g...", "g.....g....", ".g...g.....", "..g.g......", "...g......."], 3, 3 + k)


MARKERS = {"fork": fork, "layers": layers, "loop": loop, "shield": shield, "person": human, "filter": funnel, "coins": coins, "lock": lock, "nodes": nodes, "handover": handover, "repeat": repeat, "rules": rules, "label": label, "check": check_mark}


# ---------- incident pairs, 33 x 12 ----------
def incident(state):
    g = grid(33, 12)
    box(g, 0, 0, 12, 12, "f"); rect(g, 1, 1, 10, 2, "b")
    for a, b in (((6, 3), (4, 5)), ((4, 5), (8, 7)), ((8, 7), (5, 10))):
        line(g, *a, *b)
    stamp(g, ARROW, 13, 4, {"#": "m"})
    c = "g" if state in ("fixed", "improved") else "b"
    box(g, 21, 0, 12, 12, "f"); rect(g, 22, 1, 10, 2, c)
    if state == "fixed":
        stamp(g, CHECK, 23, 4)
    elif state == "improved":
        stamp(g, ["..gg..", ".gggg.", "gg..gg", "......", ".gggg.", ".gggg."], 24, 4)
    elif state == "partial":
        box(g, 24, 4, 6, 6, None, "b"); rect(g, 24, 7, 6, 3, "b")
    else:
        rect(g, 26, 4, 2, 4, "b"); rect(g, 26, 9, 2, 1, "b")
    return rows(g)


# ---------- timeline markers, 12 x 12 ----------
def start(g):
    vl(g, 2, 0, 11); rect(g, 3, 1, 8, 5, "a"); hl(g, 3, 10, 0); hl(g, 3, 10, 6); vl(g, 10, 0, 6)


def build_step(g):
    box(g, 3, 0, 6, 6, "b"); box(g, 0, 5, 6, 7, "a"); box(g, 6, 5, 6, 7, "g")


def launch(g):
    stamp(g, ["....##....", "...#gg#...", "...#gg#...", "..#gffg#..", "..#gffg#..", "..#gggg#..", ".##gggg##.", "#.######.#", "....bb....", "...b..b..."], 1, 1)


def plan_step(g):
    for k in range(0, 12, 2):
        put(g, k, 0, "a"); put(g, k, 11, "a"); put(g, 0, k, "a"); put(g, 11, k, "a")
    hl(g, 3, 8, 4, "a"); hl(g, 3, 6, 7, "a")


def before(g):
    disc(g, 5, 5, 5, "f", "m"); vl(g, 5, 2, 5, "m"); hl(g, 5, 7, 5, "m")


TIMELINE = {"start": start, "build": build_step, "launch": launch, "plan": plan_step, "before": before}


def small(fn):
    g = grid(12, 12)
    fn(g)
    return rows(g)


# ---------- status glyphs, 8 x 8 ----------
STATUS = {
    "live": ["..gggg..", ".gggggg.", "gggggggg", "gggggggg", "gggggggg", "gggggggg", ".gggggg.", "..gggg.."],
    "built": ["########", "#aaaaaa#", "#aaaaaa#", "#aaaaaa#", "#aaaaaa#", "#aaaaaa#", "#aaaaaa#", "########"],
    "designed": ["aa.aa.aa", "a......a", "........", "a......a", "a......a", "........", "a......a", "aa.aa.aa"],
    "proposed": ["a.a.a.a.", ".......a", "a.......", ".......a", "a.......", ".......a", "a.......", ".a.a.a.a"],
    "partial": ["bbbbbbbb", "b......b", "b......b", "b......b", "bbbbbbbb", "bbbbbbbb", "bbbbbbbb", "bbbbbbbb"],
    "open": ["...bb...", "...bb...", "...bb...", "...bb...", "...bb...", "........", "...bb...", "...bb..."],
    "handed-over": ["...gg...", "...gg...", ".gggggg.", "..gggg..", "#..gg..#", "#......#", "#......#", "########"],
    "not-yet": ["mmmmmmmm", "m......m", "m......m", "m......m", "m......m", "m......m", "m......m", "mmmmmmmm"],
}


# ---------- section dividers, 96 x 9 ----------
MOTIFS = {
    "zuvees": [[".yyy.", "yzyyy", "yyzyy", ".yyy.", "..g..", ".gg..", "..gg.", "..g.."], ["..y..", ".yyy.", "..y.."]],
    "rishiverse": [["yyy........", "yyy........", "yyybbffbbff", "yyy........", "yyy........", "yyy........", "yyy........"], ["zz", "zz"]],
    "maverick-fieldvue": [["yyyyyyyyy", "yyyyyyyyyyy", ".yyyyyyyyy.", "yyyyyyyyy"], ["zz.", "zzz", ".z."]],
    "iitr-collaboration": [["#####..", "#fff##.", "#fyy#f#", "#fffff#", "#fyyyf#", "#fffff#", "#######"], ["zz", "zz"]],
    "system-design-simulator": [["######", "#gggg#", "#gggg#", "#gggg#", "######"], ["y.y.y"]],
}


def divider(slug):
    big, dot = MOTIFS[slug]
    g = grid(96, 9)
    width = lambda art: max(len(row) for row in art)
    for i in range(7):
        art = dot if i % 2 == 0 else big
        stamp(g, art, 6 + i * 14 - width(art) // 2, (9 - len(art)) // 2)
    return rows(g)


def build():
    return {
        "markers": {name: marker(fn) for name, fn in MARKERS.items()},
        "incidents": {state: incident(state) for state in ("fixed", "improved", "partial", "open")},
        "timeline": {name: small(fn) for name, fn in TIMELINE.items()},
        "status": STATUS,
        "dividers": {slug: divider(slug) for slug in MOTIFS},
    }
