"""Draws every graphic on the profile. Run: python3 scripts/build.py"""
import math
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "assets"
P = 14  # dot pitch, shared by every graphic
THEMES = {
    "dark": dict(field="#1d2531", dot="#dfe7ef", ember="#ff7a2f", glow="#ffc27a"),
    "light": dict(field="#e4e8ed", dot="#222b36", ember="#ee5510", glow="#ff9d4d"),
}
FONT = {
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "N": ["10001", "11001", "11001", "10101", "10011", "10011", "10001"],
}
BRAILLE = dict(a="1", b="12", c="14", d="145", e="15", f="124", g="1245", h="125", i="24",
    j="245", k="13", l="123", m="134", n="1345", o="135", p="1234", q="12345", r="1235",
    s="234", t="2345", u="136", v="1236", w="2456", x="1346", y="13456", z="1356")

def braille(text, col, row):
    """Uncontracted Braille; each cell is 2x3 dots plus a one-dot gap."""
    for i, ch in enumerate(text):
        for d in BRAILLE.get(ch, ""):
            n = int(d) - 1
            yield col + i * 3 + n // 3, row + n % 3

def svg(cols, rows, dots, t, title, period, meteor="", extra=""):
    """dots: (col, row, delay). Each dot is always visible; an ember copy flares over it."""
    w, h = cols * P, rows * P
    body = []
    for c, r, d in dots:
        x, y = c * P + P // 2, r * P + P // 2
        body.append(f'<g class="d" style="--t:{d:.2f}s"><circle cx="{x}" cy="{y}" r="5"/>'
                    f'<circle class="e" cx="{x}" cy="{y}" r="5.6"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<title>{title}</title>
<style>
.d{{fill:{t["dot"]}}}
.e{{fill:{t["ember"]};opacity:0;animation:heat {period}s linear var(--t) infinite}}
@keyframes heat{{0%{{opacity:0}}1.5%{{opacity:1}}5%{{opacity:1}}16%,100%{{opacity:0}}}}
{extra}
@media (prefers-reduced-motion:reduce){{.e,.m{{animation:none;opacity:0}}}}
</style>
<defs><pattern id="f" width="{P}" height="{P}" patternUnits="userSpaceOnUse"><circle cx="{P/2}" cy="{P/2}" r="2" fill="{t["field"]}"/></pattern></defs>
<rect width="{w}" height="{h}" fill="url(#f)"/>
{"".join(body)}
{meteor}
</svg>'''

def hero(t):
    cols, rows, slope, run = 60, 18, .22, 1.7
    pts = [(3 + i * 6 + x, 3 + y) for i, ch in enumerate("FARDEEN")
           for y, line in enumerate(FONT[ch]) for x, b in enumerate(line) if b == "1"]
    pts += list(braille("golam bari fardeen", 3, 12))
    w, x0, x1 = cols * P, -40, cols * P + 420
    y0 = 30
    dots = [(c, r, .4 + run * (c * P - x0) / (x1 - x0) + r * .012) for c, r in pts]
    y1 = y0 + (x1 - x0) * slope
    ang = math.degrees(math.atan(slope))
    m = f'''<defs><linearGradient id="tail"><stop offset="0" stop-color="{t["ember"]}" stop-opacity="0"/><stop offset=".75" stop-color="{t["ember"]}" stop-opacity=".75"/><stop offset="1" stop-color="{t["glow"]}"/></linearGradient></defs>
<g class="m"><g transform="rotate({ang:.1f})"><path d="M-300 0L-4 -6A6 6 0 0 1 -4 6Z" fill="url(#tail)"/><circle r="7.5" fill="{t["glow"]}"/></g></g>'''
    css = f'''.m{{opacity:0;animation:fly 9s linear .4s infinite}}
@keyframes fly{{0%{{opacity:1;transform:translate({x0}px,{y0}px)}}{run/9*100:.2f}%{{opacity:1;transform:translate({x1}px,{y1:.0f}px)}}{run/9*100+.1:.2f}%,100%{{opacity:0;transform:translate({x1}px,{y1:.0f}px)}}}}'''
    return svg(cols, rows, dots, t, "Fardeen, in raised dots, with Golam Bari Fardeen in Braille below", 9, m, css)

ART = {
 "argus": ("Smart glasses", """
........................
........................
..#######......#######..
.#.......#....#.......#.
#.........####.........#
#.........#..#.........#
#...##....#..#....##...#
#...##....#..#....##...#
.#.......#....#.......#.
..#######......#######..
........................
........................"""),
 "pangochain": ("Three linked blocks", """
........................
........................
........................
.######..######..######.
.#....#..#....#..#....#.
.#.##.####.##.####.##.#.
.#.##.####.##.####.##.#.
.#....#..#....#..#....#.
.######..######..######.
........................
........................
........................"""),
 "sharestrength": ("Two people holding hands", """
.....##..........##.....
....####........####....
....####........####....
.....##..........##.....
........................
...######......######...
..#.####.#....#.####.#..
.#..####..#..#..####..#.
....####...##...####....
....#..#........#..#....
....#..#........#..#....
...##..##......##..##..."""),
}
def tile(name, t):
    if name == "braille-printer":
        order = [p for i, s in enumerate(("words", "you can", "feel")) for p in braille(s, 2, 1 + i * 4)]
        return svg(24, 12, [(c, r, i * .07) for i, (c, r) in enumerate(order)], t, "Braille reading: words you can feel", 6)
    title, art = ART[name]
    pts = [(c, r) for r, l in enumerate(art.strip().split("\n")) for c, ch in enumerate(l) if ch == "#"]
    delay = {"argus": lambda c, r: c * .07,
             "pangochain": lambda c, r: min(c // 8, 2) * .75 + (c % 8) * .03,
             "sharestrength": lambda c, r: abs(c - 11.5) * .11}[name]
    return svg(24, 12, [(c, r, delay(c, r)) for c, r in pts], t, title, 6)

for theme, t in THEMES.items():
    (OUT / f"hero-{theme}.svg").write_text(hero(t))
    for n in ("braille-printer", *ART):
        (OUT / f"{n}-{theme}.svg").write_text(tile(n, t))
