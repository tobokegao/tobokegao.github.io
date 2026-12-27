"""The TOBO FX RACK mark: three panels standing side by side, as in the rack. Each is a white
panel with a colored header, in the rack's own colors: navy (MACRO) with four knobs, blue with
a filter curve, yellow with one big knob. Drawn straight onto the 24x24 grid for
scripts/hd_icons.py. Writes icons-src/hd/tobofxrack.txt (letters = the colors in
ICONS["tobofxrack"]); then run
    python scripts/hd_icons.py --only tobofxrack
"""
from pathlib import Path

N = 24
Y0, Y1 = 3, 21                      # the panels: rows 3..20
rows = [["." for _ in range(N)] for _ in range(N)]


def box(c, x0, y0, w, h):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            rows[y][x] = c


def put(c, x0, y0, art):
    for y, line in enumerate(art):
        for x, p in enumerate(line):
            if p == "#":
                rows[y0 + y][x0 + x] = c


for x0, head in ((0, "d"), (8, "b"), (16, "y")):
    box("w", x0, Y0, 8, Y1 - Y0)    # the white panel
    box(head, x0, Y0, 8, 5)         # its header
for x0 in (8, 16):                  # the gap between two panels
    box(".", x0 - 1, Y0, 1, Y1 - Y0)
for ky in (10, 15):                 # MACRO: four knobs
    for kx in (1, 4):
        box("d", kx, ky, 2, 3)
put("b", 9, 10, ("..##.",           # the filter curve
                 ".####",
                 "#####",
                 "#####",
                 "#####",
                 "#####",
                 "#####",
                 "#####"))
put("o", 17, 11, (".###.",          # one big knob
                  "#####",
                  "#####",
                  "#####",
                  ".###."))
box("w", 19, 11, 1, 2)              # its pointer
out = Path(__file__).resolve().parent.parent / "hd" / "tobofxrack.txt"
out.write_text("\n".join("".join(r) for r in rows) + "\n", "utf-8")
print(out.read_text("utf-8"))
