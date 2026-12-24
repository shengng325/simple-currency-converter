"""Pug & Husky character kit. Pure Python, no dependencies.

    from kit import draw, page
    page(draw("pug", expr="happy", arms=WAVE), "out.svg")

Every drawing uses the same construction, so the dogs always stay on model.
Local space: the ground is y=0, the centre is x=0, and up is negative.
A dog is roughly 340 wide and 310 (pug) or 385 (husky) tall.
"""
import itertools

LINE = "#6b5044"   # all outlines
INK = "#4a3730"    # eyes, nose, mouth
BLUSH = "#f2a79b"
PAL = {
    "pug":   dict(coat="#f4e3c6", shade="#e6cfab", ear="#8f7567", mask="#b79f90", light="#fbf1de", inner="#a88c7d"),
    "husky": dict(coat="#b4c1ca", shade="#9dacb7", ear="#b4c1ca", mask="#fffaf1", light="#fffaf1", inner="#f3bdb2",
                  collar="#e8786d", tag="#f7d67c"),
}
_id = itertools.count()

# ---------- primitives ----------
def path(d, fill="none", w=8, stroke=LINE, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'
def blob(d, fill): return f'<path d="{d}" fill="{fill}" stroke="none"/>'
def oval(x, y, rx, ry, fill, w=0, stroke=LINE):
    s = f'stroke="{stroke}" stroke-width="{w}"' if w else 'stroke="none"'
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {s}/>'
def group(s, t): return f'<g transform="{t}">{s}</g>'
def flip(s): return group(s, "scale(-1 1)")
def both(s): return s + flip(s)
def at(s, x=0, y=0, k=1, r=0): return group(s, f"translate({x} {y}) scale({k}) rotate({r})")

def solid(d, base, shade, inside="", w=9):
    """Shape with one soft shadow on the lower right, markings clipped inside, outline on top."""
    i = f"c{next(_id)}"
    return (f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">'
            f'<path d="{d}" fill="{shade}" stroke="none"/><g transform="translate(-9 -11)">{blob(d, base)}</g>{inside}</g>'
            + path(d, w=w))

# ---------- construction shapes ----------
HEAD = {
 "pug": "M0 -300C78 -300 124 -262 134 -204C160 -178 160 -120 116 -102C82 -89 42 -86 0 -86C-42 -86 -82 -89 -116 -102C-160 -120 -160 -178 -134 -204C-124 -262 -78 -300 0 -300Z",
 "husky": "M0 -316C68 -316 112 -278 124 -226C128 -206 140 -188 162 -174Q150 -166 146 -160Q152 -150 156 -140Q142 -138 132 -134C108 -102 58 -88 0 -88C-58 -88 -108 -102 -132 -134Q-142 -138 -156 -140Q-152 -150 -146 -160Q-150 -166 -162 -174C-140 -188 -128 -206 -124 -226C-112 -278 -68 -316 0 -316Z",
}
BODY = "M0 -128C58 -128 88 -92 98 -50C106 -12 76 0 0 0C-76 0 -106 -12 -98 -50C-88 -92 -58 -128 0 -128Z"
SIDE_BODY = "M-14 -128C44 -128 74 -94 78 -50C80 -10 58 0 -6 0C-74 0 -102 -14 -98 -56C-92 -100 -62 -128 -14 -128Z"
SIDE_HEAD = {
 "pug": "M-10 -300C62 -300 108 -268 118 -216C144 -210 154 -184 148 -152C138 -112 94 -88 24 -86C-66 -84 -128 -116 -132 -188C-134 -254 -84 -300 -10 -300Z",
 "husky": "M-14 -316C54 -316 98 -284 108 -230C132 -224 152 -210 153 -190C153 -168 136 -152 116 -142C90 -102 40 -88 -14 -88C-50 -88 -84 -98 -106 -120Q-124 -118 -138 -124Q-128 -136 -128 -146Q-142 -154 -150 -166Q-132 -176 -130 -200C-128 -272 -84 -316 -14 -316Z",
}
def ear(c):
    p = PAL[c]
    if c == "pug":  # folded button ear
        return path("M-70 -290C-104 -310 -146 -290 -164 -246C-176 -212 -164 -182 -144 -186C-112 -196 -84 -236 -70 -290Z", p["ear"], 9)
    return (path("M-122 -232C-134 -290 -130 -340 -112 -372Q-104 -384 -92 -376C-66 -360 -46 -334 -34 -302Z", p["ear"], 9)
            + blob("M-108 -268C-114 -304 -112 -330 -102 -350C-84 -336 -70 -318 -62 -300Z", p["inner"]))
def tail(c):  # sits on the viewer's right, behind the body
    p = PAL[c]
    if c == "pug":
        d = "M84 -42C122 -30 146 -56 136 -84C126 -108 94 -100 98 -78C102 -64 118 -66 118 -76"
        return path(d, w=32) + path(d, w=15, stroke=p["coat"])
    d = "M70 -14C128 -2 176 -38 172 -98C170 -126 148 -132 136 -112C122 -84 104 -74 78 -70Z"
    return solid(d, p["coat"], p["shade"], blob("M180 -86Q166 -100 154 -92Q142 -102 126 -96L130 -150H190Z", p["light"]))
def foot(x, y=-6, c="pug", rx=31, ry=16):
    return oval(x, y, rx, ry, PAL[c]["light" if c == "husky" else "coat"], 8)

def arm(c, side, hand, bend=0, front=False):
    """Stubby arm from the shoulder to `hand`. bend bows it outwards."""
    p, sx, sy = PAL[c], (76 if front else 70) * side, -64 if front else -84
    rx, ry = (sx + 3 * side, sy + 14) if front else (sx - 3 * side, sy - 14)  # root hides on the coat or under the chin
    hx, hy = hand
    mx, my = (sx + hx) / 2 + bend * side, (sy + hy) / 2
    d = f"M{sx} {sy}Q{mx} {my} {hx} {hy}"
    root = f"M{rx} {ry}L{sx} {sy}Q{mx} {my} {hx} {hy}"
    s = path(d, w=45) + path(root, w=28, stroke=p["coat"])
    if c == "husky":  # white mitten
        dx, dy = hx - mx, hy - my; n = (dx * dx + dy * dy) ** .5 or 1
        s += path(f"M{hx - dx / n * 7:.1f} {hy - dy / n * 7:.1f}L{hx} {hy}", w=28, stroke=p["light"])
    return s
# arm presets: ((left hand), (right hand)) as seen by the viewer
DOWN = ((-96, -40), (96, -40)); WAVE = ((-96, -40), (172, -128)); CHEER = ((-166, -150), (166, -150))
HOLD = ((-46, -48), (46, -48)); SHY = ((-26, -86), (26, -86))

# ---------- expressions ----------
def face(c, expr="neutral", sep=None):
    pug = c == "pug"
    X, Y = (60, -192) if pug else (54, -198)
    ny = Y + 13; my = ny + 21
    dot = lambda r=10.5: both(oval(X, Y, r, r * 1.08, INK))
    ln = lambda d, w=6.5: path(d, w=w, stroke=INK)
    smile = ln(f"M-15 {my-3}Q-8 {my+8} 0 {my-3}Q8 {my+8} 15 {my-3}")
    frown = ln(f"M-12 {my+5}Q0 {my-6} 12 {my+5}")
    opened = path(f"M-19 {my-3}Q0 {my+3} 19 {my-3}Q18 {my+25} 0 {my+25}Q-18 {my+25} -19 {my-3}Z", "#a8554d", 6, INK) + oval(0, my + 17, 9, 5, "#f0958c")
    closed_up = both(ln(f"M{X-15} {Y+6}Q{X} {Y-13} {X+15} {Y+6}"))
    closed_dn = both(ln(f"M{X-15} {Y-2}Q{X} {Y+11} {X+15} {Y-2}"))
    sad_brow = both(ln(f"M{X-14} {Y-31}Q{X} {Y-29} {X+13} {Y-20}", 6))
    mad_brow = both(ln(f"M{X-16} {Y-20}L{X+12} {Y-29}", 6))
    drop = lambda x, y, k=1: at(path("M0 -14C9 -2 10 3 10 7A10 10 0 0 1 -10 7C-10 3 -9 -2 0 -14Z", "#a9d3e2", 5), x, y, k)
    extra = ""
    if expr == "neutral": e, m = dot(), frown if pug else smile
    elif expr == "smile": e, m = dot(), smile
    elif expr == "happy": e, m = closed_up, opened
    elif expr == "worried": e, m = dot(9.5) + sad_brow, ln(f"M-15 {my+3}Q-9 {my-6} -3 {my+2}Q3 {my+9} 8 {my+1}Q11 {my-3} 15 {my+1}"); extra = drop(*((158, -286) if pug else (150, -246)), 1.2)
    elif expr == "sleepy": e, m = closed_dn, oval(0, my + 6, 6, 5, "#a8554d", 5, INK)
    elif expr == "surprised": e, m = dot(13), oval(0, my + 9, 9, 11, "#a8554d", 6, INK)
    elif expr == "cheeky":
        e = oval(-X, Y, 10.5, 11.3, INK) + ln(f"M{X-15} {Y+5}Q{X} {Y-12} {X+15} {Y+5}")
        m = path(f"M-1 {my+1}V{my+13}Q1 {my+24} 11 {my+23}Q21 {my+21} 19 {my+9}L17 {my-3}Z", "#f0958c", 6, INK) + ln(f"M-20 {my-6}Q-10 {my+9} 0 {my-2}Q10 {my+9} 22 {my-8}")
    elif expr == "crying": e, m = closed_dn + sad_brow, ln(f"M-13 {my+8}Q0 {my-7} 13 {my+8}"); extra = both(drop(X + 14, Y + 32, 1.15))
    elif expr == "grumpy": e, m = dot() + mad_brow, ln(f"M-12 {my+3}H12")
    else: raise ValueError(f"unknown expression: {expr}")
    nose = path(f"M-13 {ny-4}Q-12 {ny-10} 0 {ny-10}Q12 {ny-10} 13 {ny-4}Q11 {ny+7} 0 {ny+9}Q-11 {ny+7} -13 {ny-4}Z", INK, 2, INK)
    ch = both(oval(X + 34, Y + 31, 17, 10, BLUSH))
    return ch + e + nose + m + extra
EXPRESSIONS = ["neutral", "smile", "happy", "worried", "sleepy", "surprised", "cheeky", "crying", "grumpy"]

def markings(c):
    p = PAL[c]
    if c == "pug":
        return (blob("M0 -214C36 -214 60 -192 60 -162C60 -126 34 -110 0 -110C-34 -110 -60 -126 -60 -162C-60 -192 -36 -214 0 -214Z", p["mask"])
                + path("M-20 -248Q0 -236 20 -248M-13 -230Q0 -222 13 -230", w=6, stroke=p["mask"]))
    return blob("M0 -246C-12 -284 -72 -290 -96 -250C-118 -212 -176 -190 -170 -140C-150 -84 -60 -70 0 -70C60 -70 150 -84 170 -140C176 -190 118 -212 96 -250C72 -290 12 -284 0 -246Z", p["mask"])

# ---------- assembly ----------
def head(c, expr="neutral", turn=0, look=0):
    """turn: -1 (viewer's left) to 1 (right). look: -1 (up) to 1 (down)."""
    p = PAL[c]; dx, dy = turn * 34, look * 14
    move = lambda s: group(s, f"translate({dx} {dy})")
    L = at(ear(c), -turn * 9 if turn < 0 else turn * 5, 0); R = at(flip(ear(c)), -turn * 9 if turn > 0 else turn * 5, 0)
    core = solid(HEAD[c], p["coat"], p["shade"], move(markings(c)))
    return (core + L + R if c == "pug" else L + R + core) + move(face(c, expr))

def torso(c, feet="stand"):
    p = PAL[c]
    belly = blob("M0 -112C44 -112 62 -76 62 -44C62 -10 36 6 0 6C-36 6 -62 -10 -62 -44C-62 -76 -44 -112 0 -112Z", p["light"])
    s = solid(BODY, p["coat"], p["shade"], belly)
    if feet == "stand": s = s + both(foot(46, -4, c))
    elif feet == "run": s = foot(-74, -8, c) + foot(66, -20, c) + s
    if feet == "sit":  # soles towards us
        sole = oval(74, -14, 27, 29, p["light"], 8) + oval(74, -8, 11, 9, BLUSH) + "".join(oval(74 + a, b, 4.5, 5, BLUSH) for a, b in ((-12, -24), (0, -29), (12, -24)))
        s += both(sole)
    if c == "husky":
        s += path("M-72 -92Q0 -62 72 -92", w=25) + path("M-72 -92Q0 -62 72 -92", w=12, stroke=p["collar"]) + oval(0, -61, 12, 12, p["tag"], 6)
    return s

def draw(c, expr="neutral", turn=0, look=0, tilt=0, arms=DOWN, feet="stand", bend=(8, 8), hands="behind", prop="", tail_side=1):
    """One dog. hands: "behind" or "front" of the head. prop: SVG held between body and paws."""
    front = hands == "front"
    a = "" if arms is None else arm(c, -1, arms[0], bend[0], front) + arm(c, 1, arms[1], bend[1], front)
    h = group(head(c, expr, turn, look), f"rotate({tilt} 0 -96)")
    t = tail(c) if tail_side == 1 else flip(tail(c))
    return t + torso(c, feet) + (h + prop + a if front else prop + a + h)

def side(c, expr="neutral"):
    """Profile, facing right. Wrap in flip() to face left."""
    p, pug = PAL[c], c == "pug"
    if pug:
        inside = oval(134, -160, 52, 50, p["mask"]) + path("M62 -252Q75 -240 88 -248M70 -234Q80 -226 90 -232", w=6, stroke=p["mask"])
        f = oval(76, -196, 10.5, 11.3, INK) + oval(140, -190, 10, 9, INK) + path("M140 -180Q138 -166 122 -160Q112 -160 108 -152", w=6.5, stroke=INK) + oval(62, -160, 17, 10, BLUSH)
        e = path("M-2 -286C-46 -296 -84 -256 -80 -210C-76 -182 -50 -182 -34 -204C-12 -232 0 -256 -2 -286Z", p["ear"], 9)
        h = solid(SIDE_HEAD[c], p["coat"], p["shade"], inside) + e
    else:
        inside = blob("M72 -266C36 -262 22 -222 34 -190C10 -160 -30 -140 -80 -120L-60 -60H190V-222C150 -226 112 -238 98 -254Q86 -266 72 -266Z", p["mask"])
        f = oval(72, -202, 10.5, 11.3, INK) + oval(146, -199, 12, 10, INK) + path("M138 -172Q122 -156 100 -167", w=6.5, stroke=INK) + oval(62, -168, 17, 10, BLUSH)
        one = path("M-74 -290C-84 -330 -78 -358 -62 -378Q-54 -386 -44 -378C-18 -358 6 -332 14 -300Z", p["ear"], 9)
        h = at(one, 52, 4, .94) + one + blob("M-56 -306C-62 -328 -60 -344 -52 -356C-36 -342 -22 -326 -14 -310Z", p["inner"]) + solid(SIDE_HEAD[c], p["coat"], p["shade"], inside)
    b = foot(40, -4, c) + solid(SIDE_BODY, p["coat"], p["shade"], oval(70, -40, 44, 60, p["light"])) + foot(-34, -4, c)
    t = at(flip(tail(c)), 0, 0)
    col = "" if pug else path("M-62 -100Q10 -62 66 -92", w=25) + path("M-62 -100Q10 -62 66 -92", w=12, stroke=p["collar"]) + oval(52, -66, 11, 12, p["tag"], 6)
    a = path("M8 -72Q16 -52 30 -42", w=45) + path("M-4 -78L8 -72Q16 -52 30 -42", w=28, stroke=p["coat"]) + ("" if pug else path("M25 -46L30 -42", w=28, stroke=p["light"]))
    return t + b + col + a + h + f

def back(c):
    p = PAL[c]
    hd = solid(HEAD[c], p["coat"], p["shade"])
    e = both(ear(c)) if c == "pug" else both(ear(c).split("/>")[0] + "/>")
    t = at(tail(c), -112, 10, .95) if c == "pug" else solid("M-16 -16C-64 -50 -56 -118 4 -150C52 -116 58 -50 18 -16Z", p["coat"], p["shade"], blob("M-70 -96Q-44 -112 -28 -98Q-8 -114 8 -98Q28 -112 70 -96V-170H-70Z", p["light"]))
    b = both(foot(46, -4, c)) + arm(c, -1, DOWN[0], 8) + arm(c, 1, DOWN[1], 8) + solid(BODY, p["coat"], p["shade"])
    if c == "husky": b += path("M-72 -92Q0 -62 72 -92", w=25) + path("M-72 -92Q0 -62 72 -92", w=12, stroke=p["collar"])
    return b + (hd + e if c == "pug" else e + hd) + t

def nap(c, expr="sleepy"):
    """Lying flat, chin on the floor."""
    p = PAL[c]
    b = "M-60 -112C40 -150 190 -140 206 -56C212 -10 190 0 120 0H-60Z"
    t = at(tail(c), 92, -4, .9)
    return t + solid(b, p["coat"], p["shade"]) + foot(150, -6, c, 34, 15) + at(head(c, expr), -40, 86) + oval(-104, -4, 27, 15, p["light" if c == "husky" else "coat"], 8) + oval(24, -4, 27, 15, p["light" if c == "husky" else "coat"], 8)

# ---------- props ----------
def coin(sym="$", r=40):
    g = {"$": "M19 -17C13 -30 -18 -30 -18 -15C-18 2 20 -4 20 15C20 31 -13 32 -20 18M0 -38V38", "¥": "M-22 -32L0 -5L22 -32M0 -5V34M-20 1H20M-20 17H20"}[sym]
    return group(oval(0, 0, 56, 56, "#f7d67c", 11) + path(g, w=10), f"scale({r/56})")

# ---------- output ----------
def svg(content, box=(-240, -420, 480, 450), bg=None, size=None):
    x, y, w, h = box; W, H = size or (w, h)
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{W}" height="{H}">{r}'
            f'<g stroke-linecap="round" stroke-linejoin="round">{content}</g></svg>')
def page(content, file, **kw):
    with open(file, "w", encoding="utf-8") as f: f.write(svg(content, **kw))

def reach(c, start, hand):
    """A free arm for hugs and hand-holding. Start it on the coat, near the edge of the body."""
    (x, y), (hx, hy) = start, hand; d = 1 if hx > x else -1
    p = PAL[c]; q = f"Q{(x + hx) / 2} {(y + hy) / 2 + 9} {hx} {hy}"
    s = path(f"M{x} {y}{q}", w=45) + path(f"M{x - 12 * d} {y}L{x} {y}{q}", w=28, stroke=p["coat"])
    return s + (path(f"M{hx - 7 * d} {hy}L{hx} {hy}", w=28, stroke=p["light"]) if c == "husky" else "")
def hug():
    """Pug on the left, husky on the right, cheek to cheek."""
    a = at(draw("pug", "happy", turn=-.1, tilt=5, arms=None, tail_side=-1), -128, 0)
    b = at(draw("husky", "smile", turn=-.3, tilt=-5, arms=None), 128, 0)
    return a + b + reach("husky", (42, -68), (-66, -76)) + reach("pug", (-42, -40), (62, -32))
