#!/usr/bin/env python3
"""Generate the dithered pixel-art SVG assets used by README.md.

Usage:  python assets/generate.py
Outputs: header-dither.svg, about.svg, divider.svg, stack.svg, experience.svg,
         credentials.svg, sec-*.svg, btn-*.svg
(contributions.svg is generated separately by assets/update_contributions.py)
"""
from __future__ import annotations

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent

# ── monochrome palette ─────────────────────────────────────────────────────
BG = "#0B0B0B"
PANEL = "#121212"
BORDER = "#2A2A2A"
WHITE = "#F2F2F2"
LIGHT = "#CFCFCF"
MID = "#9A9A9A"
MUTED = "#6E6E6E"
DIM = "#444444"

# ── 5x7 pixel font ─────────────────────────────────────────────────────────
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    ",": [".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    "_": [".....", ".....", ".....", ".....", ".....", ".....", "#####"],
    "/": ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    ">": ["#....", ".#...", "..#..", "...#.", "..#..", ".#...", "#...."],
    "<": ["....#", "...#.", "..#..", ".#...", "..#..", "...#.", "....#"],
    "[": [".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."],
    "]": [".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."],
    "(": ["..#..", ".#...", "#....", "#....", "#....", ".#...", "..#.."],
    ")": ["..#..", "...#.", "....#", "....#", "....#", "...#.", "..#.."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "?": [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    "'": ["..#..", "..#..", ".....", ".....", ".....", ".....", "....."],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."],
    "#": [".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."],
    "&": [".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "*": [".....", "#.#.#", ".###.", "#####", ".###.", "#.#.#", "....."],
    "=": [".....", ".....", "#####", ".....", "#####", ".....", "....."],
    "·": [".....", ".....", ".....", ".##..", ".##..", ".....", "....."],
}

BAYER = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
]


# ── helpers ────────────────────────────────────────────────────────────────
def text_width(text: str, scale: int, tracking: int = 1) -> int:
    if not text:
        return 0
    return (len(text) * (5 + tracking) - tracking) * scale


def text_path(text: str, x: float, y: float, scale: int, tracking: int = 1) -> str:
    """SVG path data for pixel text; horizontal runs are merged."""
    parts: list[str] = []
    cx = x
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[" "])
        for r, row in enumerate(glyph):
            c = 0
            while c < 5:
                if row[c] == "#":
                    start = c
                    while c < 5 and row[c] == "#":
                        c += 1
                    rx = cx + start * scale
                    ry = y + r * scale
                    rw = (c - start) * scale
                    parts.append(f"M{rx:g} {ry:g}h{rw}v{scale}h-{rw}z")
                else:
                    c += 1
        cx += (5 + tracking) * scale
    return "".join(parts)


def segments(parts: list[tuple[str, str]], x: float, y: float, scale: int, tracking: int = 1):
    """Draw colored text segments one after another. Returns ([(d, color)], end_x)."""
    out: list[tuple[str, str]] = []
    cx = x
    for text, color in parts:
        d = text_path(text, cx, y, scale, tracking)
        if d:
            out.append((d, color))
        cx += text_width(text, scale, tracking) + tracking * scale
    return out, cx


def runs_path(cells, cell: int = 4, ox: int = 0, oy: int = 0) -> str:
    """Merge grid cells {(col,row)} into horizontal runs and return SVG path data."""
    rows: dict[int, list[int]] = {}
    for c, r in cells:
        rows.setdefault(r, []).append(c)
    d: list[str] = []
    for r in sorted(rows):
        cols = sorted(rows[r])
        s = e = cols[0]
        for c in cols[1:]:
            if c == e + 1:
                e = c
            else:
                d.append(f"M{ox + s * cell} {oy + r * cell}h{(e - s + 1) * cell}v{cell}h-{(e - s + 1) * cell}z")
                s = e = c
        d.append(f"M{ox + s * cell} {oy + r * cell}h{(e - s + 1) * cell}v{cell}h-{(e - s + 1) * cell}z")
    return "".join(d)


def ramp_pick(v: float, palette: list[str], t: int) -> str:
    """Ordered-dither pick between adjacent palette colors (t = Bayer threshold 0..15)."""
    v = 0.0 if v < 0 else 1.0 if v > 1 else v
    q = v * (len(palette) - 1)
    base = int(q)
    frac = q - base
    if base >= len(palette) - 1:
        return palette[-1]
    return palette[base + 1] if frac * 16 > t else palette[base]


def grid_paths(grid: dict[tuple[int, int], str], cell: int = 4) -> str:
    by_color: dict[str, set[tuple[int, int]]] = {}
    for pos, color in grid.items():
        by_color.setdefault(color, set()).add(pos)
    out = []
    for color, cells in by_color.items():
        out.append(f'<path d="{runs_path(cells, cell)}" fill="{color}"/>')
    return "\n  ".join(out)


# ── 12x12 pixel icons for the stack panel ──────────────────────────────────
# '#' = light pixel, 'o' = mid-gray pixel, '.' = empty
ICONS: dict[str, object] = {
    "laravel": [
        "............",
        "..####......",
        "..####......",
        "..####......",
        "..####......",
        "..####......",
        "..####......",
        "..####......",
        "..#######...",
        "..########..",
        "............",
        "............",
    ],
    "php": [
        "............",
        "..########..",
        ".#........#.",
        "#...####...#",
        "#...#..#...#",
        "#...#..#...#",
        "#...####...#",
        "#...#......#",
        "#...#......#",
        ".#........#.",
        "..########..",
        "............",
    ],
    "react": [
        "............",
        "...##..##...",
        ".....##.....",
        ".....##.....",
        "..###..###..",
        "##.#.oo.#.##",
        "##.#.oo.#.##",
        "..###..###..",
        ".....##.....",
        ".....##.....",
        "...##..##...",
        "............",
    ],
    "tailwind": [
        "............",
        "..###....##.",
        ".#...#..#..#",
        "#....##.#...",
        "............",
        "..###....##.",
        ".#...#..#..#",
        "#....##.#...",
        "............",
        "............",
        "............",
        "............",
    ],
    "javascript": [
        "............",
        "..###..####.",
        "....#.#.....",
        "....#.#.....",
        "....#..###..",
        "....#.....#.",
        "....#.....#.",
        "#...#.....#.",
        "#...#.#...#.",
        ".###...###..",
        "............",
        "............",
    ],
    "html": [
        "............",
        "............",
        "..#.....##..",
        ".#.....#..#.",
        "#.....#....#",
        ".#...#....#.",
        "..#.#....#..",
        "...#........",
        "............",
        "............",
        "............",
        "............",
    ],
    "flutter": [
        "..........##",
        ".........##.",
        "........##..",
        ".......##...",
        "......##....",
        ".....##.....",
        "....####....",
        "...##..##...",
        "..##....##..",
        ".##......##.",
        "##........##",
        "............",
    ],
    "dart": [
        ".........###",
        "........####",
        ".......####.",
        "......####..",
        ".....####...",
        "....####....",
        "...####.....",
        "..###.......",
        ".##.........",
        "#...........",
        "............",
        "............",
    ],
    "python": [
        "............",
        ".#########..",
        ".#.#######..",
        ".####...##..",
        ".####...##..",
        ".....#####..",
        "..ooooo.....",
        ".oo...oooo..",
        ".oo...oooo..",
        ".ooooooo.o..",
        ".ooooooooo..",
        "............",
    ],
    "pytorch": [
        ".....###....",
        "....#####...",
        "...###.###..",
        "...##...##..",
        "..###...##..",
        "..##....###.",
        "..##.##.##..",
        "..###.##.##.",
        "...##...#...",
        "....#####...",
        "............",
        "............",
    ],
    "yolo": [
        "###......###",
        "#..........#",
        "#..........#",
        "............",
        "....####....",
        "...#....#...",
        "...#.##.#...",
        "...#....#...",
        "....####....",
        "............",
        "#..........#",
        "###......###",
    ],
    "jupyter": [
        "....####....",
        "...#....#...",
        "..#..o...#..",
        ".#......o.#.",
        ".#........#.",
        "#....o.....#",
        "#..........#",
        ".#........#.",
        ".#..o.....#.",
        "..#......#..",
        "...#....#...",
        "....####....",
    ],
    "mysql": [
        "..########..",
        ".#........#.",
        "#..######..#",
        "#..#....#..#",
        "#..######..#",
        "#..........#",
        "#..######..#",
        "#..#....#..#",
        "#..######..#",
        ".#........#.",
        "..########..",
        "............",
    ],
    "postgresql": [
        "............",
        "..#......#..",
        ".##......##.",
        "############",
        "###..##..###",
        "###..##..###",
        "############",
        ".##########.",
        "..###..###..",
        "...######...",
        "....####....",
        "............",
    ],
    "firebase": [
        ".....oo.....",
        "....o##o....",
        "....####....",
        "...##.##o...",
        "...##..##...",
        "..##...###..",
        "..##....##..",
        "..###...##..",
        "...##..###..",
        "...######...",
        "....####....",
        "............",
    ],
    "git": [
        ".....###....",
        ".....#o#....",
        ".....###....",
        "......#.....",
        "......#.....",
        "..###.#.....",
        "..#o#.#.....",
        "..###.#.....",
        "......#.....",
        "......###...",
        "......#o#...",
        "......###...",
    ],
    "actions": [
        "..########..",
        ".#........#.",
        "#...##.....#",
        "#...###....#",
        "#...####...#",
        "#...#####..#",
        "#...####...#",
        "#...###....#",
        "#...##.....#",
        ".#........#.",
        "..########..",
        "............",
    ],
    "linux": [
        "............",
        "............",
        ".##.......##",
        "..##......##",
        "...##.....##",
        "..##......##",
        ".##.......##",
        "..........##",
        "..........##",
        "............",
        "............",
        "............",
    ],
    "vite": [
        ".....#####..",
        "....#####...",
        "....####....",
        "...#####....",
        "..#####.....",
        "..####......",
        ".#####......",
        ".####.......",
        "..##........",
        ".##.........",
        "##..........",
        "#...........",
    ],
    "figma": [
        "............",
        "..###...ooo.",
        ".#...#.o...o",
        "..###...ooo.",
        "............",
        "..###...ooo.",
        ".#...#.o...o",
        "..###...ooo.",
        "............",
        "..###.......",
        ".#...#......",
        "..###.......",
    ],
    "java": [
        "............",
        "..o..o..o...",
        "...o..o..o..",
        "............",
        ".########...",
        ".#......###.",
        ".#......#.#.",
        ".#......###.",
        "..######....",
        "...####.....",
        "............",
        "............",
    ],
    "security": [
        "............",
        "..########..",
        ".##########.",
        ".####..####.",
        ".####..####.",
        ".####..####.",
        ".#####.####.",
        "..###..###..",
        "..########..",
        "...######...",
        "....####....",
        "............",
    ],
}

CREDENTIAL_CHIPS = [
    ("JAVA", "java"),
    ("DATABASES", "mysql"),
    ("NETWORK SECURITY", "security"),
]

STACK_CATEGORIES = [
    ("WEB", [("LARAVEL", "laravel"), ("PHP", "php"), ("REACT", "react"), ("TAILWIND", "tailwind"), ("JAVASCRIPT", "javascript"), ("HTML/CSS", "html")]),
    ("MOBILE", [("FLUTTER", "flutter"), ("DART", "dart")]),
    ("AI / VISION", [("PYTHON", "python"), ("PYTORCH", "pytorch"), ("YOLO", "yolo"), ("JUPYTER", "jupyter")]),
    ("DATA", [("MYSQL", "mysql"), ("POSTGRESQL", "postgresql"), ("FIREBASE", "firebase")]),
    ("TOOLS", [("GIT", "git"), ("GH ACTIONS", "actions"), ("LINUX", "linux"), ("VITE", "vite"), ("FIGMA", "figma")]),
]


# ── header banner ──────────────────────────────────────────────────────────
def build_header() -> str:
    W, H, CELL = 850, 220, 4
    COLS, ROWS = W // CELL, H // CELL
    grid: dict[tuple[int, int], str] = {}

    # 1) diagonal ordered-dither ramp (dark -> indigo)
    ax, ay, bx, by = 110.0, -40.0, 880.0, 270.0
    dx, dy = bx - ax, by - ay
    den = dx * dx + dy * dy
    ramp_pal = [BG, "#101010", "#151515", "#1B1B1B", "#242424", "#303030", "#3C3C3C", "#484848"]
    for r in range(ROWS):
        py = r * CELL + CELL / 2
        for c in range(COLS):
            px = c * CELL + CELL / 2
            t = ((px - ax) * dx + (py - ay) * dy) / den
            if t <= 0:
                continue
            T = BAYER[r % 4][c % 4]
            color = ramp_pick(t, ramp_pal, T)
            if color != BG:
                grid[(c, r)] = color

    # 2) radial dithered glow behind the planet
    hcx, hcy = 712.0, 110.0
    r_in, r_out = 64.0, 186.0
    halo_pal = ["#2E2E2E", "#3A3A3A", "#484848", "#5A5A5A", "#6E6E6E", "#848484", "#9C9C9C", "#B4B4B4"]
    for r in range(ROWS):
        py = r * CELL + CELL / 2
        for c in range(COLS):
            px = c * CELL + CELL / 2
            d = math.hypot(px - hcx, py - hcy)
            if d >= r_out:
                continue
            hv = 1.0 if d <= r_in else (r_out - d) / (r_out - r_in)
            hv = hv ** 1.35
            T = BAYER[r % 4][c % 4]
            if hv * 16 > T + 0.5:
                T2 = BAYER[(r + 1) % 4][(c + 2) % 4]
                grid[(c, r)] = ramp_pick(hv, halo_pal, T2)

    # 3) dithered planet
    ocx, ocy, orad = 712.0, 110.0, 58.0
    orb_pal = ["#141414", "#222222", "#363636", "#525252", "#767676", "#A0A0A0", "#CCCCCC", WHITE]
    lx, ly, lz = -0.48, -0.60, 0.64
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln
    for r in range(ROWS):
        py = r * CELL + CELL / 2
        for c in range(COLS):
            px = c * CELL + CELL / 2
            nx = (px - ocx) / orad
            ny = (py - ocy) / orad
            d2 = nx * nx + ny * ny
            if d2 > 1.0:
                continue
            nz = math.sqrt(1.0 - d2)
            lam = max(0.0, nx * lx + ny * ly + nz * lz)
            b = 0.06 + 0.94 * (lam ** 1.2)
            T = BAYER[r % 4][c % 4]
            grid[(c, r)] = ramp_pick(b, orb_pal, T)

    # 4) pixel stars (avoid text area and the planet)
    rng = random.Random(90377)
    star_colors = [MUTED, "#A8A8A8", "#BDBDBD", LIGHT, WHITE]
    twinkles = []
    placed = 0
    attempts = 0
    while placed < 26 and attempts < 800:
        attempts += 1
        c = rng.randrange(2, COLS - 2)
        r = rng.randrange(2, ROWS - 2)
        px, py = c * CELL + 2, r * CELL + 2
        if 30 < px < 645 and 40 < py < 200:
            continue
        if math.hypot(px - ocx, py - ocy) < orad + 14:
            continue
        if any((c + dc, r + dr) in grid and grid.get((c + dc, r + dr)) in star_colors
               for dc in (-1, 0, 1) for dr in (-1, 0, 1)):
            continue
        color = star_colors[rng.randrange(len(star_colors))]
        big = placed % 6 == 0
        cells = [(c, r)]
        if big:
            cells = [(c, r), (c - 1, r), (c + 1, r), (c, r - 1), (c, r + 1)]
        for cc, rr in cells:
            grid[(cc, rr)] = color
        if placed % 5 == 0:
            twinkles.append((cells, color, 2.4 + rng.random() * 2.2, rng.random() * 2.5))
        placed += 1

    twinkle_keys = {pos for cells, _, _, _ in twinkles for pos in cells}
    static_grid = {pos: col for pos, col in grid.items() if pos not in twinkle_keys}

    body: list[str] = []
    body.append(f'<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>')
    body.append(f'<g clip-path="url(#card)">')
    body.append(grid_paths(static_grid, CELL))
    for cells, color, dur, begin in twinkles:
        body.append(
            f'<path d="{runs_path(set(cells), CELL)}" fill="{color}">'
            f'<animate attributeName="opacity" values="1;0.2;1" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
            f'</path>'
        )

    # pixel text block
    tx = 44
    name = "LEAN ADRIAN MURILLO"
    text_els: list[str] = []

    # name with checker-dither drop shadow
    text_els.append(
        f'<path d="{text_path(name, tx + 5, 61, 5)}" fill="url(#dsh)" opacity="0.8"/>'
    )
    text_els.append(f'<path d="{text_path(name, tx, 56, 5)}" fill="{WHITE}"/>')

    # role line
    text_els.append(
        f'<path d="{text_path("FULL-STACK DEV / CV RESEARCHER", tx, 120, 2)}" fill="{LIGHT}"/>'
    )

    # top-left tag
    text_els.append(f'<path d="{text_path("90377.SEDNA", tx, 20, 2)}" fill="{MUTED}"/>')

    # line 3 segments
    segs, end_x = segments(
        [
            (">", LIGHT),
            (" LOC: ", MUTED),
            ("DAVAO CITY, PH", LIGHT),
        ],
        tx,
        150,
        2,
    )
    for d, color in segs:
        text_els.append(f'<path d="{d}" fill="{color}"/>')

    body.append('<g shape-rendering="crispEdges">')
    body.extend(text_els)
    body.append('</g>')

    # blinking cursor after line 3
    body.append(
        f'<rect x="{end_x + 4}" y="150" width="10" height="14" fill="{WHITE}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>'
        f'</rect>'
    )

    # dithered accent bar under the name
    bar_cells: dict[str, set[tuple[int, int]]] = {}
    bar_pal = [MUTED, "#B0B0B0", WHITE]
    bar_row = 25  # y = 100
    for i in range(72):
        col = 11 + i  # x = 44
        d = min(1.0, (i + 1) / 12.0)
        T = BAYER[bar_row % 4][col % 4]
        if d * 16 > T + 0.5:
            T2 = BAYER[(bar_row + 1) % 4][(col + 2) % 4]
            color = ramp_pick(i / 71.0, bar_pal, T2)
            bar_cells.setdefault(color, set()).add((col, bar_row))
    for color, cells in bar_cells.items():
        body.append(f'<path d="{runs_path(cells, CELL)}" fill="{color}"/>')

    # corner pixel brackets
    body.append(f'<path d="M12 12h20v4h-20zM12 12h4v20h-4z" fill="{LIGHT}"/>')
    body.append(f'<path d="M834 204h-20v-4h20zM834 204h-4v-20h4z" fill="{MID}"/>')

    body.append("</g>")

    # frame
    body.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="11" fill="none" stroke="{BORDER}" stroke-width="1.5"/>')

    defs = (
        f'<defs>'
        f'<clipPath id="card"><rect width="{W}" height="{H}" rx="12"/></clipPath>'
        f'<pattern id="dsh" width="8" height="8" patternUnits="userSpaceOnUse">'
        f'<rect width="4" height="4" fill="#666666"/><rect x="4" y="4" width="4" height="4" fill="#666666"/>'
        f'</pattern>'
        f'</defs>'
    )

    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Lean Adrian Murillo">\n'
        f"  {defs}\n  "
        + "\n  ".join(body)
        + "\n</svg>\n"
    )


# ── divider ────────────────────────────────────────────────────────────────
def build_divider() -> str:
    W, H, CELL = 850, 12, 4
    COLS = W // CELL
    pal = [MUTED, "#B0B0B0", WHITE]
    grid: dict[tuple[int, int], str] = {}
    for r in range(2):
        for c in range(COLS):
            d = min(1.0, (c + 1) / 18.0, (COLS - c) / 18.0)
            T = BAYER[(r + 2) % 4][c % 4]
            if d * 16 > T + 0.5:
                T2 = BAYER[(r + 1) % 4][(c + 2) % 4]
                grid[(c, r)] = ramp_pick(c / (COLS - 1), pal, T2)
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">\n'
        f'  <g shape-rendering="crispEdges">{grid_paths(grid, CELL)}</g>\n'
        f"</svg>\n"
    )


# ── pixel buttons ──────────────────────────────────────────────────────────
def build_button(label: str, accent: str) -> str:
    scale, tracking = 2, 1
    prompt = "> "
    tw = text_width(prompt + label, scale, tracking)
    pad_x, h = 18, 38
    w = tw + pad_x * 2
    W, H = w + 4, h + 4  # room for the dithered drop shadow
    y_text = (h - 14) // 2

    outer = f"M4 0H{w - 4}L{w} 4V{h - 4}L{w - 4} {h}H4L0 {h - 4}V4Z"
    inner = f"M5 2H{w - 5}L{w - 2} 5V{h - 5}L{w - 5} {h - 2}H5L2 {h - 5}V5Z"

    d_prompt = text_path(prompt, pad_x, y_text, scale, tracking)
    d_label = text_path(label, pad_x + text_width(prompt, scale, tracking) + tracking * scale, y_text, scale, tracking)

    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label.title()}">\n'
        f'  <defs><pattern id="sh" width="4" height="4" patternUnits="userSpaceOnUse">'
        f'<rect width="2" height="2" fill="{accent}"/><rect x="2" y="2" width="2" height="2" fill="{accent}"/>'
        f"</pattern></defs>\n"
        f'  <path d="{outer}" transform="translate(3 3)" fill="url(#sh)" opacity="0.8"/>\n'
        f'  <g shape-rendering="crispEdges">\n'
        f'    <path d="{outer}" fill="{accent}"/>\n'
        f'    <path d="{inner}" fill="{PANEL}"/>\n'
        f'    <path d="{d_prompt}" fill="{accent}"/>\n'
        f'    <path d="{d_label}" fill="{WHITE}"/>\n'
        f"  </g>\n"
        f"</svg>\n"
    )


# ── stack panel ────────────────────────────────────────────────────────────
def icon_paths(key: str, x: int, y: int, px: int = 2) -> list[str]:
    """Render a 12x12 pixel icon (24x24 at px=2) as SVG paths."""
    icon = ICONS[key]
    if isinstance(icon, tuple):
        _, text, scale = icon
        w = text_width(text, scale)
        h = 7 * scale
        ox = x + (12 * px - w) // 2
        oy = y + (12 * px - h) // 2
        return [f'<path d="{text_path(text, ox, oy, scale)}" fill="{WHITE}"/>']
    light: set[tuple[int, int]] = set()
    mid: set[tuple[int, int]] = set()
    for r, row in enumerate(icon):
        for c, ch in enumerate(row):
            if ch == "#":
                light.add((c, r))
            elif ch == "o":
                mid.add((c, r))
    out = []
    if light:
        out.append(f'<path d="{runs_path(light, px, x, y)}" fill="{WHITE}"/>')
    if mid:
        out.append(f'<path d="{runs_path(mid, px, x, y)}" fill="{MID}"/>')
    return out


def build_stack() -> str:
    W = 850
    PAD_X, PAD_Y = 26, 24
    CHIPS_X = 190
    RIGHT = W - PAD_X
    CHIP_H, ROW_GAP, CAT_GAP = 38, 8, 16
    ICON = 24

    placed: list[tuple[int, int, int, str, str]] = []
    labels: list[tuple[str, int]] = []
    y = PAD_Y
    for label, items in STACK_CATEGORIES:
        labels.append((label, y))
        x = CHIPS_X
        for name, key in items:
            tw = text_width(name, 2)
            cw = 12 + ICON + 8 + tw + 12
            if x > CHIPS_X and x + cw > RIGHT:
                x = CHIPS_X
                y += CHIP_H + ROW_GAP
            placed.append((x, y, cw, name, key))
            x += cw + 8
        y += CHIP_H + CAT_GAP
    H = y - CAT_GAP + PAD_Y

    body: list[str] = []
    body.append(f'<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>')

    # category labels
    label_els = []
    for label, ly in labels:
        segs, _ = segments([(">", MUTED), (" " + label, LIGHT)], PAD_X, ly + 12, 2)
        for d, color in segs:
            label_els.append(f'<path d="{d}" fill="{color}"/>')
    body.append('<g shape-rendering="crispEdges">' + "".join(label_els) + "</g>")

    # chips (dither shadow pass, then bodies)
    shadows: list[str] = []
    chips: list[str] = []
    for x, cy, cw, name, key in placed:
        outer = f"M4 0H{cw - 4}L{cw} 4V{CHIP_H - 4}L{cw - 4} {CHIP_H}H4L0 {CHIP_H - 4}V4Z"
        inner = f"M5 2H{cw - 5}L{cw - 2} 5V{CHIP_H - 5}L{cw - 5} {CHIP_H - 2}H5L2 {CHIP_H - 5}V5Z"
        shadows.append(f'<path d="{outer}" transform="translate({x + 3} {cy + 3})" fill="url(#sh)"/>')
        chips.append(f'<g transform="translate({x} {cy})">')
        chips.append(f'  <path d="{outer}" fill="#3C3C3C"/>')
        chips.append(f'  <path d="{inner}" fill="#141414"/>')
        chips.append('  <g shape-rendering="crispEdges">')
        for p in icon_paths(key, 12, (CHIP_H - ICON) // 2):
            chips.append("    " + p)
        chips.append(f'    <path d="{text_path(name, 12 + ICON + 8, (CHIP_H - 14) // 2, 2)}" fill="#E4E4E4"/>')
        chips.append("  </g>")
        chips.append("</g>")

    body.append('<g opacity="0.55">' + "".join(shadows) + "</g>")
    body.extend(chips)

    body.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="11" fill="none" stroke="{BORDER}" stroke-width="1.5"/>')

    defs = (
        '<defs><pattern id="sh" width="4" height="4" patternUnits="userSpaceOnUse">'
        '<rect width="2" height="2" fill="#6E6E6E"/><rect x="2" y="2" width="2" height="2" fill="#6E6E6E"/>'
        "</pattern></defs>"
    )
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Technical stack">\n'
        f"  {defs}\n  "
        + "\n  ".join(body)
        + "\n</svg>\n"
    )


CARD_DEFS = (
    '<defs><pattern id="sh" width="4" height="4" patternUnits="userSpaceOnUse">'
    '<rect width="2" height="2" fill="#6E6E6E"/><rect x="2" y="2" width="2" height="2" fill="#6E6E6E"/>'
    "</pattern></defs>"
)


def card_shell(W: int, H: int) -> tuple[str, str]:
    open_ = f'<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>'
    close = f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="11" fill="none" stroke="{BORDER}" stroke-width="1.5"/>'
    return open_, close


def chip_elements(x: int, cy: int, cw: int, name: str, key: str, h: int = 38) -> tuple[str, str]:
    outer = f"M4 0H{cw - 4}L{cw} 4V{h - 4}L{cw - 4} {h}H4L0 {h - 4}V4Z"
    inner = f"M5 2H{cw - 5}L{cw - 2} 5V{h - 5}L{cw - 5} {h - 2}H5L2 {h - 5}V5Z"
    shadow = f'<path d="{outer}" transform="translate({x + 3} {cy + 3})" fill="url(#sh)"/>'
    parts = [
        f'<g transform="translate({x} {cy})">',
        f'<path d="{outer}" fill="#3C3C3C"/>',
        f'<path d="{inner}" fill="#141414"/>',
        '<g shape-rendering="crispEdges">',
    ]
    for p in icon_paths(key, 12, (h - 24) // 2):
        parts.append(p)
    parts.append(f'<path d="{text_path(name, 12 + 24 + 8, (h - 14) // 2, 2)}" fill="#E4E4E4"/>')
    parts.append("</g></g>")
    return shadow, "".join(parts)


def wrap_text(text: str, max_chars: int) -> list[str]:
    words = text.upper().split()
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def build_section_header(title: str) -> str:
    W, H = 850, 40
    parts: list[str] = []
    # ░▒▓ pixel blocks (4px cells, 16x16 each, 4px gaps)
    cells_by_color: dict[str, set[tuple[int, int]]] = {}
    for bi, (bx, color) in enumerate([(4, MUTED), (24, LIGHT), (44, WHITE)]):
        density = 4 + bi * 4
        cells = cells_by_color.setdefault(color, set())
        for r in range(4):
            for c in range(4):
                if BAYER[r][c] < density:
                    cells.add((bx // 4 + c, 3 + r))
    for color, cells in cells_by_color.items():
        parts.append(f'<path d="{runs_path(cells, 4)}" fill="{color}"/>')
    # title
    tw = text_width(title, 3)
    parts.append(f'<path d="{text_path(title, 72, 9, 3)}" fill="{WHITE}"/>')
    # dithered rule fading to the right
    rule_start = 72 + tw + 16
    c0 = (rule_start + 3) // 4
    n = 212 - c0
    rule_cells: set[tuple[int, int]] = set()
    for i in range(n):
        d = (1.0 - i / max(1, n - 1)) ** 0.8
        T = BAYER[0][(c0 + i) % 4]
        if d * 16 > T + 0.5:
            rule_cells.add((c0 + i, 4))
    if rule_cells:
        parts.append(f'<path d="{runs_path(rule_cells, 4, 0, 2)}" fill="{LIGHT}"/>')
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title.title()}">\n'
        f"  <g shape-rendering=\"crispEdges\">" + "".join(parts) + "</g>\n</svg>\n"
    )


def build_about() -> str:
    W, H = 850, 120
    body: list[str] = []
    tx, ty, ts = 26, 24, 72
    outer = f"M6 0H{ts - 6}L{ts} 6V{ts - 6}L{ts - 6} {ts}H6L0 {ts - 6}V6Z"
    inner = f"M7 2H{ts - 7}L{ts - 2} 7V{ts - 7}L{ts - 7} {ts - 2}H7L2 {ts - 7}V7Z"
    body.append(f'<path d="{outer}" transform="translate({tx + 3} {ty + 3})" fill="url(#sh)"/>')
    body.append(
        f'<g transform="translate({tx} {ty})"><path d="{outer}" fill="#3C3C3C"/>'
        f'<path d="{inner}" fill="#141414"/></g>'
    )
    lm = "LM"
    lw = text_width(lm, 5)
    body.append(f'<path d="{text_path(lm, tx + (ts - lw) // 2, ty + (ts - 35) // 2, 5)}" fill="{WHITE}"/>')

    lines = [
        [("CS UNDERGRAD AT ", LIGHT), ("UNIVERSITY OF MINDANAO.", WHITE)],
        [("I BUILD WEB PLATFORMS WITH ", LIGHT), ("LARAVEL + REACT", WHITE)],
        [("AND RESEARCH ", LIGHT), ("COMPUTER VISION", WHITE), (" FOR AGRICULTURE.", LIGHT)],
    ]
    text_els: list[str] = []
    ty0 = 29
    for i, parts in enumerate(lines):
        segs, _ = segments(parts, 122, ty0 + i * 24, 2)
        for d, color in segs:
            text_els.append(f'<path d="{d}" fill="{color}"/>')
    body.append('<g shape-rendering="crispEdges">' + "".join(text_els) + "</g>")

    open_, close = card_shell(W, H)
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="About">\n'
        f"  {CARD_DEFS}\n  {open_}\n  "
        + "\n  ".join(body)
        + f"\n  {close}\n</svg>\n"
    )


def build_experience() -> str:
    W, PAD = 850, 26
    RIGHT = W - PAD
    CHIP_H = 24
    ENTRIES = [
        {
            "title": "FULL-STACK DEVELOPER INTERN",
            "meta": "INFINITY HUB (NURSEWAY)",
            "date": "JUL 2026 - AUG 2026",
            "bullets": [
                "Rebuilt admin, employer, and candidate portals with reusable tables, forms, pagination, skeleton loaders, and micro-interactions.",
                "Shipped multi-currency support, a career guide CMS, candidate verification, real-time messaging, and an improved talent search.",
                "Secured routes with scoped APIs and role-based access control; covered by 51 automated tests.",
            ],
        },
        {
            "title": "COMPUTER VISION RESEARCHER",
            "meta": "UNIVERSITY OF MINDANAO",
            "date": "2026 - PRESENT",
            "bullets": [
                "Custom YOLO architectures with multi-scale attention and dynamic upsampling for agricultural pest detection.",
                "Lightweight CNNs with normalization and global average pooling for plant leaf disease classification.",
            ],
        },
    ]
    MAX_CHARS = 64
    els: list[str] = []
    y = 26
    for idx, e in enumerate(ENTRIES):
        els.append(f'<path d="{text_path(e["title"], PAD, y, 3)}" fill="{WHITE}"/>')
        y += 21 + 12
        meta_y = y
        els.append(f'<path d="{text_path(e["meta"], PAD, meta_y, 2)}" fill="{LIGHT}"/>')
        dw = text_width(e["date"], 2)
        cw = dw + 24
        cx = RIGHT - cw
        cy = meta_y - 5
        outer = f"M3 0H{cw - 3}L{cw} 3V{CHIP_H - 3}L{cw - 3} {CHIP_H}H3L0 {CHIP_H - 3}V3Z"
        inner = f"M4 2H{cw - 4}L{cw - 2} 4V{CHIP_H - 4}L{cw - 4} {CHIP_H - 2}H4L2 {CHIP_H - 4}V4Z"
        els.append(
            f'<g transform="translate({cx} {cy})"><path d="{outer}" fill="#3C3C3C"/>'
            f'<path d="{inner}" fill="#141414"/></g>'
        )
        els.append(f'<path d="{text_path(e["date"], cx + 12, meta_y, 2)}" fill="{LIGHT}"/>')
        y += 14 + 16
        for b in e["bullets"]:
            lines = wrap_text(b, MAX_CHARS)
            els.append(f'<rect x="{PAD + 2}" y="{y + 4}" width="6" height="6" fill="{MID}"/>')
            for line in lines:
                els.append(f'<path d="{text_path(line, PAD + 22, y, 2)}" fill="{LIGHT}"/>')
                y += 20
            y += 6
        if idx < len(ENTRIES) - 1:
            y += 8
            # dithered separator line
            n = (RIGHT - PAD) // 4
            sep_cells: set[tuple[int, int]] = set()
            for i in range(n):
                d = min(1.0, (i + 1) / 8.0, (n - i) / 8.0) * 0.6
                T = BAYER[0][i % 4]
                if d * 16 > T + 0.5:
                    sep_cells.add((i, 0))
            els.append(f'<path d="{runs_path(sep_cells, 4, PAD, y)}" fill="#4A4A4A"/>')
            y += 4 + 18
    H = y - 6 + 26

    open_, close = card_shell(W, H)
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Experience">\n'
        f"  {open_}\n  "
        + "\n  ".join(els)
        + f"\n  {close}\n</svg>\n"
    )


def build_credentials() -> str:
    W, PAD_X, PAD_Y, CHIP_H = 850, 26, 24, 38
    H = PAD_Y + CHIP_H + PAD_Y
    body: list[str] = []
    segs, _ = segments([(">", MUTED), (" CERTIPORT", LIGHT)], PAD_X, PAD_Y + 12, 2)
    labels = "".join(f'<path d="{d}" fill="{color}"/>' for d, color in segs)
    body.append(f'<g shape-rendering="crispEdges">{labels}</g>')
    x = 190
    shadows, chips = [], []
    for name, key in CREDENTIAL_CHIPS:
        cw = text_width(name, 2) + 56
        sh, ch = chip_elements(x, PAD_Y, cw, name, key, CHIP_H)
        shadows.append(sh)
        chips.append(ch)
        x += cw + 8
    body.append('<g opacity="0.55">' + "".join(shadows) + "</g>")
    body.extend(chips)
    open_, close = card_shell(W, H)
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Credentials">\n'
        f"  {CARD_DEFS}\n  {open_}\n  "
        + "\n  ".join(body)
        + f"\n  {close}\n</svg>\n"
    )


def main() -> None:
    outputs = {
        "header-dither.svg": build_header(),
        "about.svg": build_about(),
        "divider.svg": build_divider(),
        "stack.svg": build_stack(),
        "experience.svg": build_experience(),
        "credentials.svg": build_credentials(),
        "sec-about.svg": build_section_header("ABOUT"),
        "sec-stack.svg": build_section_header("STACK"),
        "sec-experience.svg": build_section_header("EXPERIENCE"),
        "sec-credentials.svg": build_section_header("CREDENTIALS"),
        "sec-contributions.svg": build_section_header("CONTRIBUTIONS"),
        "btn-portfolio.svg": build_button("PORTFOLIO", "#E6E6E6"),
        "btn-email.svg": build_button("EMAIL", "#B4B4B4"),
        "btn-connect.svg": build_button("CONNECT", "#8E8E8E"),
    }
    for name, svg in outputs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
    for name in outputs:
        print(f"wrote assets/{name} ({(OUT / name).stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
