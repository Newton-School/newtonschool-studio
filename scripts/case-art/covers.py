"""Cover scenes: a wide grid for desktop and a separately composed grid for phones."""
from kit import *

W, H, B = 192, 54, 47  # width, height, ground row
PW = 80


# ---------- Zuvees ----------
def skyline(g, spans):
    for x, w, top in spans:
        rect(g, x, top, w, B - top, "d")


def flower_shop(g, x):
    box(g, x, 12, 74, B - 12, "f")
    for i in range(0, 78, 6):
        rect(g, x - 2 + i, 9, 6, 6, "y" if (i // 6) % 2 else "f")
        hl(g, x - 1 + i, x + 2 + i, 15, "y" if (i // 6) % 2 else "f")
    hl(g, x - 2, x + 75, 8)
    vl(g, x - 2, 8, 15)
    vl(g, x + 75, 8, 15)
    for i in range(0, 78, 6):
        hl(g, x - 2 + i, x + 3 + i, 16 if (i // 6) % 2 else 15)
    # shelves with boxes and ribbon
    hl(g, x + 4, x + 30, 27)
    for i, c in enumerate("zab"):
        box(g, x + 5 + i * 9, 21, 7, 6, c)
        vl(g, x + 8 + i * 9, 22, 25, "f")
    # stem buckets
    for i in range(3):
        bx = x + 4 + i * 11
        for k, (dx, dy) in enumerate(((-1, 1), (4, 0))):
            vl(g, bx + dx + 2, 32 + dy, 40, "g")
            stamp(g, ROSE[:4], bx + dx, 30 + dy, {"y": "z", "z": "y"} if i == 1 else None)
        box(g, bx, 39, 9, 8, "w")
        hl(g, bx + 1, bx + 7, 41, "a")
    # florist behind the bench
    person(g, x + 41, 43, "v", "t", long=True)
    box(g, x + 38, 38, 33, 9, "b")
    hl(g, x + 39, x + 69, 41)
    box(g, x + 37, 37, 35, 3, "b")
    bouquet(g, x + 55, 26, 1)
    # ribbon reel
    disc(g, x + 41, 34, 2, "z", "#")


def rider(g, x):
    # scooter facing right
    disc(g, x + 6, B - 4, 4, "k", "#")
    disc(g, x + 31, B - 4, 4, "k", "#")
    put(g, x + 6, B - 4, "w")
    put(g, x + 31, B - 4, "w")
    rect(g, x + 5, B - 12, 12, 5, "y")
    rect(g, x + 14, B - 8, 13, 3, "y")
    line(g, x + 26, B - 6, x + 29, B - 18)
    line(g, x + 27, B - 6, x + 30, B - 18, "y")
    hl(g, x + 26, x + 30, B - 19)
    hl(g, x + 6, x + 16, B - 13)
    # delivery box with a flower on it
    box(g, x - 1, B - 26, 14, 13, "z")
    stamp(g, ROSE[:4], x + 3, B - 22)
    # body
    rect(g, x + 14, B - 22, 7, 9, "a")
    line(g, x + 20, B - 20, x + 26, B - 18, "a")
    line(g, x + 20, B - 19, x + 26, B - 17, "a")
    rect(g, x + 16, B - 13, 8, 3, "p")
    rect(g, x + 22, B - 11, 3, 5, "p")
    # helmet
    soft(g, x + 14, B - 31, 10, 9, "b")
    rect(g, x + 19, B - 28, 4, 4, "s")
    put(g, x + 22, B - 27, "k")
    for dy, n in ((-22, 7), (-16, 10), (-9, 5)):
        hl(g, x - 6 - n, x - 6, B + dy, "m")


def doorway(g, x):
    box(g, x, 14, 27, B - 14, "d")
    hl(g, x - 2, x + 28, 13)
    hl(g, x - 2, x + 28, 12, "z")
    hl(g, x - 2, x + 28, 11)
    box(g, x + 4, 19, 8, 8, "a")
    box(g, x + 15, 19, 8, 8, "a")
    for wx in (x + 4, x + 15):
        vl(g, wx + 4, 20, 25)
    box(g, x + 9, 31, 11, 16, "z")
    put(g, x + 17, 39, "#")


def zuvees(phone=False):
    g = grid(PW if phone else W, H)
    if phone:
        skyline(g, [(2, 10, 20), (14, 7, 12), (23, 12, 26), (60, 9, 17), (70, 8, 25)])
        person(g, 2, B - 1, "v", "t", long=True, reach=True)
        bouquet(g, 14, 30, 1)
        box(g, 11, 41, 17, 6, "b")
        rider(g, 42)
    else:
        skyline(g, [(88, 10, 25), (99, 6, 15), (107, 12, 30), (120, 8, 9), (124, 2, 3), (130, 14, 22), (146, 9, 29)])
        cloud(g, 100, 6)
        cloud(g, 144, 11)
        flower_shop(g, 5)
        rider(g, 112)
        doorway(g, 161)
    ground(g, B)
    return rows(g)


# ---------- University ERP ----------
def windows(g, x, y, cols, n_rows, c="b", gx=8, gy=8):
    for r in range(n_rows):
        for i in range(cols):
            box(g, x + i * gx, y + r * gy, 5, 5, c)


def classroom(g, x):
    box(g, x, 15, 34, B - 15, "f")
    for j in range(5):
        hl(g, x + 2 + j * 3, x + 31 - j * 3, 14 - j, "y")
    line(g, x, 15, x + 14, 10)
    line(g, x + 33, 15, x + 19, 10)
    hl(g, x + 14, x + 19, 9)
    box(g, x + 4, 20, 26, 12, "k")
    hl(g, x + 7, x + 15, 23, "w")
    hl(g, x + 7, x + 20, 26, "w")
    hl(g, x + 7, x + 12, 29, "a")
    for i in range(3):
        box(g, x + 4 + i * 9, 40, 7, 3, "b")
        vl(g, x + 5 + i * 9, 43, 46)
        vl(g, x + 9 + i * 9, 43, 46)


def hostel(g, x):
    box(g, x, 5, 30, B - 5, "z")
    hl(g, x - 1, x + 30, 4)
    for r in range(4):
        for i in range(3):
            box(g, x + 3 + i * 9, 9 + r * 8, 6, 5, "b" if (r + i) % 3 else "k")
    box(g, x + 11, 40, 8, 7, "k")


def mess(g, x):
    box(g, x, 22, 34, B - 22, "f")
    for i in range(0, 34, 6):
        rect(g, x + i, 19, 6 if i < 30 else 4, 4, "g" if (i // 6) % 2 else "f")
    box(g, x, 18, 34, 5)
    box(g, x + 25, 9, 6, 10, "y")
    for px, py in ((27, 6), (28, 5), (27, 3), (26, 2)):
        put(g, x + px, py, "m")
    # bowl
    hl(g, x + 10, x + 22, 30)
    hl(g, x + 11, x + 21, 31, "b")
    hl(g, x + 12, x + 20, 32, "b")
    hl(g, x + 13, x + 19, 33)
    for px in (13, 16, 19):
        vl(g, x + px, 26, 28, "m")
    box(g, x + 4, 39, 26, 3, "b")
    vl(g, x + 6, 42, 46)
    vl(g, x + 27, 42, 46)


def fee_office(g, x):
    box(g, x, 17, 30, B - 17, "f")
    box(g, x - 1, 13, 32, 5, "a")
    disc(g, x + 15, 15, 5, "b", "#")
    vl(g, x + 15, 13, 17)
    box(g, x + 4, 24, 22, 12, "d")
    person(g, x + 10, 42, "v", "s", long=True)
    box(g, x + 2, 36, 26, 11, "y")
    hl(g, x + 5, x + 10, 40, "f")
    hl(g, x + 5, x + 13, 42, "f")


def campus_gate(g, x):
    box(g, x, 23, 8, B - 23, "y")
    box(g, x - 1, 20, 10, 4, "w")
    box(g, x + 2, 28, 4, 5, "g")
    for i in range(22):
        rect(g, x + 8 + i, 34, 1, 3, "b" if (i // 4) % 2 else "f")
    hl(g, x + 8, x + 29, 33)
    hl(g, x + 8, x + 29, 37)


def university(phone=False):
    g = grid(PW if phone else W, H)
    if phone:
        classroom(g, 2)
        hostel(g, 42)
        person(g, 70, B - 1, "a", "t")
        cable = [19, 57]
    else:
        cloud(g, 84, 8)
        cloud(g, 160, 9)
        classroom(g, 2)
        hostel(g, 41)
        mess(g, 77)
        fee_office(g, 117)
        campus_gate(g, 153)
        person(g, 179, B - 1, "a", "t", flip=True)
        cable = [19, 56, 94, 132, 157]
    ground(g, B)
    # one system under the whole street
    rect(g, 0, B + 1, len(g[0]), H - B - 1, ".")
    hl(g, cable[0], cable[-1], B + 4, "a")
    for x in cable:
        vl(g, x, B + 1, B + 3, "a")
        rect(g, x - 1, B + 3, 3, 3, "a")
    return rows(g)


# ---------- AI estimating ----------
def big_house(g, x, painted):
    w = 70
    # roof
    for j in range(15):
        hl(g, x + 3 + j * 2, x + w - 4 - j * 2, 19 - j, "m")
        put(g, x + 2 + j * 2, 19 - j, "#")
        put(g, x + w - 3 - j * 2, 19 - j, "#")
    hl(g, x + 31, x + w - 32, 4)
    hl(g, x, x + w - 1, 20)
    # siding: unpainted on the left, painted on the right
    rect(g, x + 2, 21, w - 4, 22, "w")
    rect(g, x + painted, 21, w - 2 - painted, 22, "y")
    for i, yy in enumerate(range(23, 43, 4)):
        hl(g, x + 2, x + painted - 1, yy, "m")
        hl(g, x + painted - (i % 3), x + w - 3, yy, "#")
        rect(g, x + painted - (i * 5) % 4, yy + 1, 4, 2, "y")
    vl(g, x + 2, 21, 46)
    vl(g, x + w - 3, 21, 46)
    # foundation
    rect(g, x + 3, 43, w - 6, 4, "m")
    for i in range(5, w - 6, 8):
        vl(g, x + i, 44, 46)
    hl(g, x + 3, x + w - 4, 42)
    for wx in (x + 9, x + 50):
        box(g, wx, 25, 11, 12, "a")
        vl(g, wx + 5, 26, 35, "f")
        hl(g, wx + 1, wx + 9, 30, "f")
    box(g, x + 30, 27, 11, 20, "b")
    put(g, x + 38, 37, "#")


def ladder(g, x, top, lean=8):
    for off in (0, 6):
        line(g, x + off, B - 1, x + off + lean, top, "#")
        line(g, x + off + 1, B - 1, x + off + lean + 1, top, "b")
    for k, yy in enumerate(range(top + 2, B - 2, 4)):
        sx = x + round((B - 1 - yy) / (B - 1 - top) * lean)
        hl(g, sx + 1, sx + 6, yy, "#")


def contractor(g, x):
    person(g, x, B - 1, "z", "s", reach=True, flip=True)
    # cap
    hl(g, x + 2, x + 7, B - 16, "b")
    hl(g, x + 1, x + 7, B - 15, "b")
    # phone held towards the house
    box(g, x - 5, B - 13, 5, 8, "a")


def paint_can(g, x, c="y"):
    box(g, x, B - 7, 8, 7, "w")
    hl(g, x, x + 7, B - 7, c)
    rect(g, x + 1, B - 5, 2, 3, c)
    hl(g, x + 1, x + 6, B - 9)
    put(g, x, B - 8, "#")
    put(g, x + 7, B - 8, "#")


def van(g, x):
    rect(g, x, B - 22, 34, 18, "f")
    box(g, x, B - 22, 34, 18)
    rect(g, x + 34, B - 16, 10, 12, "f")
    line(g, x + 33, B - 22, x + 43, B - 14)
    vl(g, x + 43, B - 14, B - 5)
    hl(g, x + 33, x + 43, B - 5)
    for j in range(5):
        hl(g, x + 35, x + 36 + j, B - 18 + j, "a")
    hl(g, x + 34, x + 42, B - 13)
    rect(g, x + 1, B - 11, 42, 3, "z")
    vl(g, x + 33, B - 21, B - 5)
    for wx in (x + 8, x + 35):
        disc(g, wx, B - 4, 4, "k", "#")
        put(g, wx, B - 4, "w")
    hl(g, x + 2, x + 30, B - 25, "b")
    hl(g, x + 2, x + 30, B - 27, "b")
    for i in range(4, 30, 5):
        vl(g, x + i, B - 27, B - 25, "#")
    vl(g, x + 5, B - 24, B - 23)
    vl(g, x + 27, B - 24, B - 23)


def estimating(phone=False):
    g = grid(PW if phone else W, H)
    if phone:
        big_house(g, 0, 36)
        contractor(g, 70)
    else:
        cloud(g, 10, 8)
        cloud(g, 142, 6)
        tree(g, 56, B - 1, 2)
        van(g, 4)
        big_house(g, 68, 33)
        ladder(g, 88, 14, 3)
        person(g, 88, B - 11, "a", "t", reach=True)
        rect(g, 98, B - 20, 3, 4, "y")
        paint_can(g, 140)
        paint_can(g, 149, "z")
        contractor(g, 164)
        tree(g, 184, B - 1, 1)
    ground(g, B)
    return rows(g)


# ---------- Scheme finder ----------
def notice(g, x, y, w, h, style=0):
    box(g, x, y, w, h, "f")
    if style == 0:
        hl(g, x + 2, x + w - 4, y + 3, "z")
        for yy in range(y + 5, y + h - 2, 2):
            hl(g, x + 2, x + w - 3 - (yy % 3), yy, "m")
    elif style == 1:
        rect(g, x + 1, y + 1, w - 2, 3, "y")
        for yy in range(y + 6, y + h - 2, 3):
            hl(g, x + 2, x + w - 3, yy, "m")
            vl(g, x + w // 2, yy - 1, yy + 1, "m")
    else:
        rect(g, x + 2, y + 2, 4, 4, "b")
        for yy in range(y + 3, y + h - 2, 3):
            hl(g, x + (8 if yy < y + 7 else 2), x + w - 3, yy, "m")
    put(g, x + w // 2, y, "b")


def clear_board(g, x, w=58, n=3):
    h = 9 + n * 8
    box(g, x, 5, w, h, "f")
    rect(g, x + 1, 6, w - 2, 5, "y")
    for i in range(3):
        put(g, x + 4 + i * 3, 8, "f")
    for i, c in enumerate("zab"[:n]):
        yy = 14 + i * 8
        box(g, x + 4, yy, 6, 6, c)
        hl(g, x + 13, x + w - 18, yy + 1)
        hl(g, x + 13, x + w - 23, yy + 4, "m")
        stamp(g, CHECK, x + w - 11, yy)
    vl(g, x + 7, 5 + h, 46)
    vl(g, x + w - 8, 5 + h, 46)


def schemes(phone=False):
    g = grid(PW if phone else W, H)
    if phone:
        notice(g, 1, 5, 13, 13, 0)
        notice(g, 9, 22, 12, 14, 1)
        stamp(g, ARROW, 24, 20)
        clear_board(g, 33, 46, 2)
        person(g, 45, B - 1, "y", "t", long=True)
        person(g, 59, B - 1, "v", "s")
    else:
        for x, y, w, h, s in ((2, 8, 16, 15, 0), (21, 3, 13, 18, 2), (14, 26, 15, 17, 1), (37, 10, 18, 14, 1), (33, 27, 14, 16, 0), (52, 29, 17, 13, 2), (59, 6, 13, 18, 0), (1, 27, 10, 14, 2)):
            notice(g, x, y, w, h, s)
        # scattered pages converge on one route
        for y0 in (12, 24, 36):
            line(g, 76, y0, 98, 18, "m", 2)
        line(g, 99, 18, 109, 18, "a")
        line(g, 99, 19, 109, 19, "a")
        stamp(g, ["a....", "aa...", "aaa..", "aaaa.", "aaaa.", "aaa..", "aa...", "a...."], 110, 15)
        clear_board(g, 124)
        person(g, 113, B - 1, "y", "t", long=True)
        person(g, 182, B - 1, "v", "s")
    ground(g, B)
    return rows(g)


# ---------- System Design Simulator ----------
def topology(g, x, y, live):
    """The same five-part design, as a sketch or as a running system."""
    nodes = [(0, 10), (18, 10), (38, 1), (38, 19), (56, 10)]
    links = [((10, 14), (17, 14)), ((28, 14), (33, 14)), ((33, 5), (33, 23)), ((33, 5), (37, 5)), ((33, 23), (37, 23)), ((48, 5), (52, 5)), ((48, 23), (52, 23)), ((52, 5), (52, 23)), ((52, 14), (55, 14))]
    for (x0, y0), (x1, y1) in links:
        line(g, x + x0, y + y0, x + x1, y + y1, "a" if live else "m", 0 if live else 1)
    for i, (nx, ny) in enumerate(nodes):
        if live:
            box(g, x + nx, y + ny, 10, 9, "k")
            hl(g, x + nx + 2, x + nx + 5, y + ny + 3, "w")
            hl(g, x + nx + 2, x + nx + 5, y + ny + 5, "w")
            rect(g, x + nx + 7, y + ny + 3, 1, 3, "b" if i == 3 else "g")
        else:
            for k in range(0, 10, 2):
                put(g, x + nx + k, y + ny, "#")
                put(g, x + nx + k, y + ny + 8, "#")
            for k in range(0, 9, 2):
                put(g, x + nx, y + ny + k, "#")
                put(g, x + nx + 9, y + ny + k, "#")
            hl(g, x + nx + 3, x + nx + 6, y + ny + 4, "m")
    if live:
        for px, py in ((13, 14), (30, 14), (33, 9), (35, 5), (52, 18), (54, 14)):
            rect(g, x + px, y + py - 1, 2, 2, "g")


def simulator(phone=False):
    g = grid(PW if phone else W, H)
    if phone:
        box(g, 1, 2, 78, 35, "f")
        topology(g, 7, 5, True)
        person(g, 12, B - 1, "a", "t")
        person(g, 58, B - 1, "g", "s", long=True)
        box(g, 28, 39, 24, 8, "d")
        hl(g, 26, 53, 46)
        vl(g, 30, 41, 44, "g")
        vl(g, 34, 43, 44, "g")
        vl(g, 38, 40, 44, "a")
    else:
        # whiteboard
        box(g, 3, 3, 76, 36, "f")
        hl(g, 3, 78, 2)
        topology(g, 8, 6, False)
        hl(g, 20, 34, 39, "b")
        vl(g, 10, 40, 46)
        vl(g, 71, 40, 46)
        person(g, 79, B - 1, "a", "t", reach=True, flip=True)
        put(g, 78, B - 8, "y")
        put(g, 77, B - 9, "y")
        # the moment it starts running
        soft(g, 93, 15, 14, 14, "g")
        for j in range(4):
            vl(g, 98 + j, 18 + j, 25 - j, "f")
        put(g, 102, 22, "f")
        hl(g, 108, 112, 22, "m", 2)
        # running system
        box(g, 114, 3, 76, 36, "f")
        rect(g, 115, 4, 74, 2, "a")
        topology(g, 119, 7, True)
        rect(g, 147, 39, 10, 5, "w")
        hl(g, 140, 164, 44)
        hl(g, 140, 164, 45, "w")
        hl(g, 140, 164, 46)
        person(g, 168, B - 1, "g", "s", long=True)
    ground(g, B)
    return rows(g)


COVERS = {
    "zuvees": zuvees,
    "university-erp": university,
    "ai-estimating": estimating,
    "scheme-finder": schemes,
    "system-design-simulator": simulator,
}


def build():
    return {slug: {"wide": fn(), "phone": fn(True)} for slug, fn in COVERS.items()}
