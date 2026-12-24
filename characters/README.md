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

page(draw("pug", expr="cheeky", turn=0.5, tilt=5, arms=WAVE), "pug-wave.svg")
page(hug(), "hug.svg", box=(-350, -420, 700, 450), bg="#fff2d7")
```

- `expr`: neutral, smile, happy, worried, sleepy, surprised, cheeky, crying, grumpy
- `turn`: -1 (left) to 1 (right). `look`: -1 (up) to 1 (down). `tilt`: head angle in degrees
- `arms`: `DOWN`, `WAVE`, `CHEER`, `HOLD`, `SHY`, or your own `((x, y), (x, y))` paw positions
- `feet`: stand, sit, run. `prop`: any SVG to hold, such as `at(coin("$"), 0, -50)`
- Other views: `side()`, `back()`, `nap()`. Place anything with `at(drawing, x, y, scale)`

Change a colour in `PAL` and every drawing follows. The PNG sheets are exported from the SVGs in a browser.
