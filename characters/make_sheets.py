"""Writes the model sheets and ready-to-use poses next to this file. Run: python3 make_sheets.py"""
import os
from kit import *
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 2400, 1790
F = 'font-family="Nunito, Arial Rounded MT Bold, Arial, sans-serif"'
def text(s, x, y, size=30, w=700, a="middle", fill=LINE): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{a}" fill="{fill}" {F}>{s}</text>'
def panel(x, y, w, h, title): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="36" fill="#fffaf0"/>' + text(title, x + 34, y + 52, 32, 800, "start")
POSES = {
 "wave": lambda c: draw(c, "happy", tilt=-5, arms=WAVE),
 "cheer": lambda c: draw(c, "happy", look=-.4, arms=CHEER),
 "coin": lambda c: draw(c, "smile", arms=HOLD, prop=at(coin("$" if c == "pug" else "¥", 42), 0, -50)),
 "shy": lambda c: draw(c, "worried", turn=.5, look=.4, tilt=5, arms=SHY, hands="front"),
 "sit": lambda c: draw(c, "cheeky", tilt=6, feet="sit"),
 "nap": nap,
}
NOTES = {
 "pug": ("Pug", "The worrier. Naughty, and knows it.", ["Wide bun head, bigger than the body", "Two forehead wrinkles, always", "Folded button ears, darkest colour", "Cinnamon roll tail", "Resting face is a small frown"]),
 "husky": ("Husky", "The cheerful one. Sorry about nothing.", ["Tall ears, pointy cheek fluff", "White heart-shaped face", "White mittens and socks", "Red collar with a gold coin tag", "Resting face is a small smile"]),
}
def sheet(c):
    name, line, rules = NOTES[c]; p = PAL[c]
    s = text(name, 90, 130, 84, 800, "start", INK) + text(line, 92, 180, 32, 700, "start")
    s += panel(60, 220, 700, 840, "Main design") + at(draw(c), 410, 960, 1.72)
    s += panel(800, 60, 1540, 460, "Turnaround")
    for i, (n, g) in enumerate((("Front", draw(c)), ("3/4", draw(c, turn=.9, tail_side=-1)), ("Side", side(c)), ("Back", back(c)))): s += at(g, 1000 + i * 380, 448, .83) + text(n, 1000 + i * 380, 496, 24)
    s += panel(800, 560, 1540, 500, "Expressions")
    for i, e in enumerate(EXPRESSIONS[1:]): x, y = 1000 + i % 4 * 380, 792 + i // 4 * 222; s += at(head(c, e), x, y + 49, .57) + text(e.capitalize(), x, y + 33, 24)
    s += panel(60, 1100, 1700, 630, "Poses")
    for i, (n, g) in enumerate(POSES.items()): x, y = 350 + i % 3 * 560, 1378 + i // 3 * 280; s += at(g(c), x - (30 if n == "nap" else 0), y, .61) + text(n.capitalize(), x, y + 35, 24)
    s += panel(1800, 1100, 540, 630, "Keep on model")
    for i, r in enumerate(rules): s += oval(1846, 1200 + i * 46, 6, 6, BLUSH) + text(r, 1866, 1209 + i * 46, 25, 700, "start")
    cols = [("Coat", p["coat"]), ("Shadow", p["shade"]), ("Ears", p["ear"]), ("Mask", p["mask"]), ("Blush", BLUSH), ("Line", LINE)] if c == "pug" else [("Coat", p["coat"]), ("Shadow", p["shade"]), ("White", p["light"]), ("Collar", p["collar"]), ("Tag", p["tag"]), ("Line", LINE)]
    for i, (n, v) in enumerate(cols): x, y = 1890 + i % 3 * 170, 1476 + i // 3 * 122; s += oval(x, y, 36, 36, v, 4, "#e5d6bd") + text(n, x, y + 60, 21) + text(v, x, y + 80, 17)
    return s
def duo():
    s = text("Together", 90, 130, 84, 800, "start", INK) + text("Same height at the head, so the ears make the husky look taller.", 92, 180, 32, 700, "start")
    s += panel(60, 220, 1120, 700, "Hug") + at(hug(), 620, 850, 1.5)
    s += panel(1220, 220, 1120, 700, "Swap") + at(draw("pug", "worried", turn=.6, arms=((-96, -40), (128, -66)), bend=(8, 0), tail_side=-1), 1530, 850, 1.3) + at(draw("husky", "cheeky", turn=-.6, arms=((-128, -66), (96, -40)), bend=(0, 8)), 2030, 850, 1.3) + at(coin("$", 44), 1702, 752) + at(coin("¥", 44), 1858, 752)
    s += panel(60, 960, 2280, 480, "Nap time") + at(nap("pug"), 700, 1385, 1.08) + at(nap("husky"), 1640, 1385, 1.08)
    return s
if __name__ == "__main__":
    os.makedirs(HERE + "/poses", exist_ok=True)
    for c in PAL:
        page(sheet(c), f"{HERE}/{c}-sheet.svg", box=(0, 0, W, H), bg="#f3e6cd")
        for n, g in {"stand": draw, **POSES}.items(): page(g(c), f"{HERE}/poses/{c}-{n}.svg")
    page(duo(), HERE + "/together-sheet.svg", box=(0, 0, W, 1500), bg="#f3e6cd")
    page(hug(), HERE + "/poses/hug.svg", box=(-350, -420, 700, 450))
