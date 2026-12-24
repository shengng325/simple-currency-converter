# Pug & Husky

Character kit for the two mascots used in the app icons.

| File | What it is |
|---|---|
| `pug-sheet`, `husky-sheet` | Model sheets: main design, turnaround, expressions, poses, colours |
| `together-sheet` | Both dogs at the right relative size |
| `poses/*.svg` | Ready-to-use poses with transparent backgrounds |
| `kit.py` | The drawing kit (plain Python, no dependencies) |
| `make_sheets.py` | Rebuilds the SVG sheets and poses |

## New drawings

```python
from kit import *

page(draw("pug", "worried", turn=0.5, paws=coin("$")), "pug.svg")
page(hug(), "hug.svg", box=(-360, -400, 720, 430), bg="#fff2d7")
```

- Expressions: neutral, smile, happy, worried, sleepy, surprised, yum, crying, shy
- `turn`: -1 (left) to 1 (right). `look`: -1 (up) to 1 (down)
- `paws`: `True`, `None`, or something to hold. Also `with_collar=True`, `with_tail=False`
- Poses: `wave()`, `nibble()`, `hide()`, `nap()`, `side()`, `back()`. Together: `hug()`, `swap()`
- Place anything with `at(drawing, x, y, scale)`

## Style rules

One-piece bean body, tiny dot eyes, flat pale colours, soft wobbly brown line.
Never split the head from the body, enlarge the eyes or add shading.

Change a colour in `PAL` and every drawing follows. The PNG sheets are exported from the SVGs in a browser.
