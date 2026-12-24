"""Pug & Husky character kit. Pure Python, no dependencies.

    from kit import *
    page(draw("pug", "smile", paws=coin("$")), "out.svg")

The shapes are the ones in the app icons and the hug wallpaper: a one-piece bean
body, tiny dot eyes, flat pale colours and a soft, slightly wobbly brown line.
Do not split the head from the body, enlarge the eyes, or add shading.
Drawings are centred on x=0 and stand on y=0. A dog is about 310 wide and 300 tall.
"""
import itertools

LINE, INK, BLUSH, WHITE, GOLD = "#86695a", "#5f4c42", "#f3b3a5", "#fffaf0", "#fae6a6"
PAL = {"pug": dict(coat="#f1e1c5", ear="#ad9384", mask="#cbb3a3", paw="#f1e1c5"),
       "husky": dict(coat="#b9c3c9", ear="#b9c3c9", mask=WHITE, paw=WHITE, collar="#ec8a80")}
_n = itertools.count()

# ---------- primitives (shapes use a 512 grid: centre x=256, feet at y=440) ----------
def P(d, fill="none", w=10, stroke=LINE): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def F(d, fill): return f'<path d="{d}" fill="{fill}" stroke="none"/>'
def E(x, y, rx, ry, fill, w=10): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" ' + (f'stroke="{LINE}" stroke-width="{w}"/>' if w else 'stroke="none"/>')
def G(s, t): return f'<g transform="{t}">{s}</g>'
def mirror(s): return G(s, "translate(512 0) scale(-1 1)")
def both(s): return s + mirror(s)
def clip(d, s):
    i = f"k{next(_n)}"; return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def pen(s): return f'<g filter="url(#hand)">{G(s, "translate(-256 -440)")}</g>'
def at(s, x=0, y=0, k=1, r=0): return G(s, f"translate({x} {y}) scale({k}) rotate({r})")

# ---------- shapes ----------
BODY = "M256 138C338 138 384 192 396 276C410 372 398 432 256 432C114 432 102 372 116 276C128 192 174 138 256 138Z"
SIDE = "M246 138C328 138 370 184 381 230C402 234 408 264 393 280C405 374 396 432 256 432C114 432 102 372 116 276C128 192 166 138 246 138Z"
LOAF = "M256 176C366 176 432 236 438 312C444 380 400 392 256 392C112 392 68 380 74 312C80 236 146 176 256 176Z"
EAR = {"pug": "M180 160C146 146 104 176 98 222C94 258 124 266 142 242C158 220 160 188 180 160Z",
       "husky": "M150 206C140 170 142 142 154 120Q190 128 214 150Z"}
MASK = "M256 214C240 186 176 184 158 222C142 262 164 304 256 304C348 304 370 262 354 222C336 184 272 186 256 214Z"

def ear(c): return P(EAR[c], PAL[c]["ear"])
def tail(c):
    if c == "pug":
        d = "M112 388C70 396 52 356 78 340C102 328 112 362 88 364"
        return P(d, w=28) + P(d, w=11, stroke=PAL[c]["coat"])
    return (P("M380 410C440 418 486 388 482 330C480 306 462 300 450 316C436 342 416 348 390 350Z", PAL[c]["coat"])
            + P("M482 330C480 306 462 300 450 316Q444 328 436 335Q462 350 482 338Z", WHITE, 7))
def feet(c): return both(E(196, 430, 30, 15, PAL[c]["coat"]))
def paw(c, x, y): return E(x, y, 18, 14.5, PAL[c]["paw"], 9)

# ---------- faces: keep every mark tiny ----------
EXPRESSIONS = ["neutral", "smile", "happy", "worried", "sleepy", "surprised", "yum", "crying", "shy"]
def face(c, expr="neutral"):
    pug = c == "pug"; X, Y = (56, 240) if pug else (50, 244)
    L = lambda d, w=7: P(d, w=w, stroke=INK)
    dots = lambda r=11, dy=0: both(E(256 - X, Y + dy, r, r, INK, 0))
    smile = L("M242 272Q249 282 256 272Q263 282 270 272"); frown = L("M243 281Q256 270 269 281")
    lid = both(L(f"M{256-X-12} {Y-1}Q{256-X} {Y+9} {256-X+12} {Y-1}"))
    brow = both(L(f"M{256-X-11} {Y-23}Q{256-X} {Y-31} {256-X+10} {Y-31}", 5))
    drop = lambda x, y, k: G(P("M0 -13C8 -2 9 2 9 6A9 9 0 0 1 -9 6C-9 2 -8 -2 0 -13Z", "#bcdce4", 5), f"translate({x} {y}) scale({k})")
    e, m, extra, b = dots(), smile, "", 17
    if expr == "neutral": m = frown if pug else smile
    elif expr == "smile": pass
    elif expr == "happy": e = both(L(f"M{256-X-12} {Y+4}Q{256-X} {Y-9} {256-X+12} {Y+4}"))
    elif expr == "worried": e, m, extra = dots(10) + brow, frown, drop(408, 134, 1.5)
    elif expr == "sleepy": e, m = lid, L("M251 276H261")
    elif expr == "surprised": m = E(256, 279, 6, 7, INK, 0)
    elif expr == "yum": m = P("M256 274V281Q257 289 264 288Q271 287 270 274Z", "#f0a099", 5, INK) + smile
    elif expr == "crying": e, m, extra = lid + brow, frown, both(drop(256 - X - 4, Y + 24, 1))
    elif expr == "shy": e, m, b = dots(10, 3), L("M249 277Q256 281 263 277"), 24
    else: raise ValueError(f"unknown expression: {expr}")
    return both(E(180 if pug else 182, 271, b, b * .6, BLUSH, 0)) + e + E(256, 253, 13, 9, INK, 0) + m + extra
def marks(c):
    if c == "pug": return E(256, 264, 50, 38, PAL[c]["mask"], 0) + P("M236 204Q256 216 276 204", w=8, stroke=PAL[c]["mask"])
    return F(MASK, WHITE)
def collar(): return P("M119 308Q256 350 393 308", w=13, stroke=PAL["husky"]["collar"])

# ---------- whole dogs ----------
def bean(c, expr="neutral", turn=0, look=0, with_tail=True, with_collar=False, body=BODY, drop=0, with_feet=True):
    """Unfinished drawing on the 512 grid. turn/look: -1 to 1."""
    es = G(both(ear(c)), f"translate({-turn*5} {drop})")
    f = G(marks(c), f"translate({turn*30} {look*12 + drop*.85})"); g = G(face(c, expr), f"translate({turn*30} {look*12 + drop*.85})")
    s = (tail(c) if with_tail else "") + (feet(c) if with_feet else "") + (es if c == "husky" else "") + P(body, PAL[c]["coat"])
    return s + clip(body, f) + P(body) + (collar() if with_collar else "") + (es if c == "pug" else "") + g
def draw(c, expr="neutral", turn=0, look=0, paws=True, **kw):
    """paws: True (resting), None, or something to hold such as coin("$")."""
    s = bean(c, expr, turn, look, **kw)
    if paws is True: s += paw(c, 206, 352) + paw(c, 306, 352)
    elif paws: s += G(paws, "translate(256 366)") + paw(c, 196, 368) + paw(c, 316, 368)
    return pen(s)
def coin(sym="$", r=58):
    g = {"$": "M19 -17C13 -30 -18 -30 -18 -15C-18 2 20 -4 20 15C20 31 -13 32 -20 18M0 -38V38", "¥": "M-22 -32L0 -5L22 -32M0 -5V34M-20 1H20M-20 17H20"}[sym]
    return G(E(0, 0, 56, 56, GOLD) + P(g), f"scale({r/56})")
def side(c):
    """Profile, facing right."""
    p = PAL[c]; pug = c == "pug"
    s = mirror(tail(c)) if not pug else tail(c)
    s += E(206, 430, 30, 15, p["coat"]) + E(318, 430, 30, 15, p["coat"])
    if not pug: e = P("M196 168C190 130 196 104 212 80Q250 100 268 150Z", p["ear"]); s += G(e, "translate(56 8)") + e
    s += P(SIDE, p["coat"])
    s += clip(SIDE, E(376, 262, 44, 38, p["mask"], 0) + P("M322 200Q336 210 350 202", w=8, stroke=p["mask"]) if pug else F("M330 192C290 196 278 234 290 268C304 300 350 306 420 300V200Q360 214 330 192Z", WHITE))
    s += P(SIDE)
    if pug: s += G(P(EAR[c], p["ear"]), "translate(84 6)")
    mouth = "M372 282Q380 272 391 277" if pug else "M366 272Q374 284 388 276"
    return pen(s + E(328, 242, 11, 11, INK, 0) + E(308, 272, 17, 10, BLUSH, 0) + E(395, 250, 11, 9, INK, 0) + P(mouth, w=7, stroke=INK) + paw(c, 306, 352))
def back(c):
    p = PAL[c]; es = both(ear(c))
    t = G(tail(c), "translate(166 -28)") if c == "pug" else (P("M240 414C188 392 192 322 256 290C320 322 324 392 272 414Z", p["coat"]) + P("M212 330Q226 304 256 290Q286 304 300 330Q286 342 274 332Q256 346 238 332Q226 342 212 330Z", WHITE, 7))
    return pen(feet(c) + (es if c == "husky" else "") + P(BODY, p["coat"]) + (es if c == "pug" else "") + t)

# ---------- poses ----------
def wave(c):
    p = PAL[c]; d = "M376 300Q412 284 424 256"
    a = P(d, w=46) + P("M352 312L" + d[1:], w=26, stroke=p["coat"]) + (P("M420 266L424 256", w=26, stroke=WHITE) if c == "husky" else "")
    return pen(bean(c, "smile", with_tail=c == "pug") + a + paw(c, 206, 352))
def nap(c):
    s = G(tail(c), "translate(-8 -44)" if c == "pug" else "translate(12 -44)") + bean(c, "sleepy", with_tail=False, body=LOAF, drop=36, with_feet=False)
    return pen(G(s + both(E(214, 390, 24, 13, PAL[c]["paw"])), "translate(0 40)"))
def nibble(c):
    b = "M55 -10A56 56 0 1 1 10 -55A17 17 0 0 0 25 -31A17 17 0 0 0 55 -10Z"
    g = P(b, GOLD) + P("M19 -17C13 -30 -18 -30 -18 -15C-18 2 20 -4 20 15C20 31 -13 32 -20 18M0 -34V38")
    return pen(bean(c, "yum") + G(g, "translate(256 366)") + "".join(E(x, y, 4, 4, GOLD, 4) for x, y in ((314, 324), (330, 340), (322, 306))) + paw(c, 200, 370) + paw(c, 312, 374))
def hide(c):
    """Under a spotty cloth, convinced nobody can see."""
    cloth = "M256 112C344 112 392 176 404 268Q414 360 436 420Q404 440 376 422Q346 444 316 424Q286 444 256 424Q226 444 196 424Q166 444 136 422Q108 440 76 420Q98 360 108 268C120 176 168 112 256 112Z"
    hole = "M256 184C330 184 362 226 362 274C362 328 318 350 256 350C194 350 150 328 150 274C150 226 182 184 256 184Z"
    blue = "#c9dbdc"; s = both(E(210, 430, 26, 13, PAL[c]["coat"]))
    if c == "husky": s += both(G(P(EAR[c], blue), "translate(-2 -14)"))
    s += P(cloth, blue) + "".join(E(x, y, 8, 8, WHITE, 0) for x, y in ((184, 164), (256, 146), (328, 164), (130, 262), (382, 262), (122, 340), (390, 340), (180, 388), (256, 398), (332, 388)))
    inner = G(marks(c), "translate(0 14)") + (both(G(ear(c), "translate(14 22)")) if c == "pug" else "")
    return pen(s + F(hole, PAL[c]["coat"]) + clip(hole, inner) + P(hole) + G(face(c, "shy"), "translate(0 14)"))

# ---------- together ----------
def _arm(d, c, root): return P(d, w=44) + P(root + d.replace("M", "L", 1), w=26, stroke=c)
def hug():
    """The wallpaper drawing."""
    pug = bean("pug", "neutral").replace(face("pug", "neutral"), G(face("pug", "smile"), "translate(-30 0)")).replace(marks("pug"), G(marks("pug"), "translate(-30 0)"))
    s = G(pug, "translate(-112 0) rotate(4 256 430)") + G(bean("husky", with_collar=True), "translate(112 0) rotate(-4 256 430)")
    s += _arm("M268 366Q226 352 190 362", PAL["husky"]["coat"], "M312 372") + F("M212 349Q205 361 212 372Q190 378 178 368Q174 356 186 349Q200 346 212 349Z", WHITE)
    return pen(s + _arm("M236 412Q286 400 322 408", PAL["pug"]["coat"], "M190 414"))
def swap():
    """The app icon drawing."""
    a = P("M-60 -402Q-2 -436 56 -406M34 -432L58 -405L24 -392M60 -366Q2 -334 -56 -362M-34 -336L-58 -363L-24 -376", w=12)
    return at(draw("husky", paws=coin("¥"), with_tail=False), 140) + at(draw("pug", paws=coin("$"), with_tail=False), -140) + f'<g filter="url(#hand)">{a}</g>'

# ---------- output ----------
HAND = '<defs><filter id="hand" filterUnits="userSpaceOnUse" x="-460" y="-520" width="920" height="620"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="8" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
def svg(content, box=(-230, -400, 460, 430), bg=None, size=None):
    x, y, w, h = box; W, H = size or (w, h)
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{W}" height="{H}">{HAND}{r}'
            f'<g stroke-linecap="round" stroke-linejoin="round">{content}</g></svg>')
def page(content, file, **kw):
    with open(file, "w", encoding="utf-8") as f: f.write(svg(content, **kw))
