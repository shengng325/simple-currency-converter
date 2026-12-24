"""Writes the model sheets and ready-to-use poses next to this file. Run: python3 make_sheets.py"""
import glob, os
from kit import *
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 2400, 1790; BG = "#f3e8d2"
def text(s, x, y, size=30, w=700, a="middle", fill=LINE): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{a}" fill="{fill}" font-family="Nunito, Arial Rounded MT Bold, Arial, sans-serif">{s}</text>'
def panel(x, y, w, h, title): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="36" fill="#fdf6e8"/>' + text(title, x + 34, y + 52, 32, 800, "start")
POSES = {"hello": wave, "coin": lambda c: draw(c, paws=coin("$" if c == "pug" else "¥")), "nibble": nibble, "hide": hide, "nap": nap,
         "peek": lambda c: draw(c, "surprised", turn=.9, look=-.5)}
NOTES = {"pug": ("Pug", "Always a bit worried.", ["One bean: no neck, no big head", "Tiny dot eyes, set wide", "One small forehead wrinkle", "Floppy ears, darkest colour", "Small frown when resting"]),
         "husky": ("Husky", "Quietly pleased.", ["One bean: no neck, no big head", "Tiny dot eyes, set wide", "Small ears, same grey as body", "White face shaped like a heart", "Red collar is optional"])}
def sheet(c):
    name, line, rules = NOTES[c]; p = PAL[c]
    s = text(name, 90, 130, 84, 800, "start", INK) + text(line, 92, 180, 32, 700, "start")
    s += panel(60, 220, 700, 840, "Main design") + at(draw(c), 410 + (30 if c == "pug" else -44), 900, 1.5)
    s += panel(800, 60, 1540, 460, "All sides")
    for i, (n, g) in enumerate((("Front", draw(c)), ("3/4", draw(c, turn=1)), ("Side", side(c)), ("Back", back(c)))): s += at(g, 1000 + i * 380 + (0 if i == 3 else (14 if (c == "pug" or i == 2) else -14)), 440, .84) + text(n, 1000 + i * 380, 494, 24)
    s += panel(800, 560, 1540, 500, "Faces")
    for i, e in enumerate(EXPRESSIONS[1:]): x, y = 1000 + i % 4 * 380, 792 + i // 4 * 222; s += at(draw(c, e, with_tail=False, paws=None), x, y, .53) + text(e.capitalize(), x, y + 35, 24)
    s += panel(60, 1100, 1700, 630, "Poses")
    for i, (n, g) in enumerate(POSES.items()): x, y = 350 + i % 3 * 560, 1376 + i // 3 * 290; s += at(g(c), x, y, .66) + text(n.capitalize(), x, y + 38, 24)
    s += panel(1800, 1100, 540, 630, "Always keep")
    for i, r in enumerate(rules): s += E(1846, 1200 + i * 46, 6, 6, BLUSH, 0) + text(r, 1866, 1209 + i * 46, 25, 700, "start")
    cols = [("Coat", p["coat"]), ("Ears", p["ear"]), ("Muzzle", p["mask"]), ("Blush", BLUSH), ("Line", LINE), ("Eyes", INK)] if c == "pug" else [("Coat", p["coat"]), ("White", WHITE), ("Collar", p["collar"]), ("Blush", BLUSH), ("Line", LINE), ("Eyes", INK)]
    for i, (n, v) in enumerate(cols): x, y = 1890 + i % 3 * 170, 1480 + i // 3 * 126; s += f'<circle cx="{x}" cy="{y}" r="34" fill="{v}" stroke="#e5d6bd" stroke-width="4"/>' + text(n, x, y + 60, 21) + text(v, x, y + 81, 17)
    return s
def duo():
    s = text("Together", 90, 130, 84, 800, "start", INK) + text("Same size, side by side.", 92, 180, 32, 700, "start")
    s += panel(60, 220, 1120, 700, "Hug (wallpaper)") + at(hug(), 620, 800, 1.45)
    s += panel(1220, 220, 1120, 700, "Swap (app icon)") + at(swap(), 1780, 860, 1.36)
    return s + panel(60, 960, 2280, 480, "Nap time") + at(nap("pug"), 860, 1370, 1.3) + at(nap("husky"), 1500, 1370, 1.3)
if __name__ == "__main__":
    os.makedirs(HERE + "/poses", exist_ok=True)
    for c in PAL:
        page(sheet(c), f"{HERE}/{c}-sheet.svg", box=(0, 0, W, H), bg=BG)
        for n, g in {"stand": draw, **POSES}.items(): page(g(c), f"{HERE}/poses/{c}-{n}.svg")
    page(duo(), HERE + "/together-sheet.svg", box=(0, 0, W, 1500), bg=BG)
    page(hug(), HERE + "/poses/hug.svg", box=(-360, -400, 720, 430)); page(swap(), HERE + "/poses/swap.svg", box=(-330, -460, 660, 490))
