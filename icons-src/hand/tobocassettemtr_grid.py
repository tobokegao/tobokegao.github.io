"""The Tobo Cassette MTR mark: the one input strip of its panel seen from above. A dark body
16 pixels wide split by a darker line: on the left three rows of knobs (3x3), the two switches
and the fader; on the right the TAPE LEVEL meter (two columns of lit segments in a dark frame),
the two red CAL readouts and the BYPASS key. Drawn straight onto the 24x24 grid for
scripts/hd_icons.py. Writes icons-src/hd/tobocassettemtr.txt (letters = the colors in
ICONS["tobocassettemtr"]); then run
    python scripts/hd_icons.py --only tobocassettemtr
"""
from pathlib import Path

N = 24
X0, X1 = 4, 20                      # the body: columns 4..19
rows = [["d" if X0 <= x < X1 else "." for x in range(N)] for _ in range(N)]


def box(c, x0, y0, w, h):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            rows[y][x] = c


box("e", 13, 0, 1, N)               # the line between the two halves
for ky in (1, 5, 9):                # the knobs, three rows of two
    for kx in (5, 9):
        box("g", kx, ky, 3, 3)
box("s", 6, 13, 1, 2)               # the TAPE and NR switches
box("s", 10, 13, 1, 2)
box("e", 8, 16, 1, 8)               # the fader's slot, down to the lower edge
box("s", 7, 18, 3, 2)               # the fader's cap
box("e", 14, 1, 5, 13)              # the meter's frame
for y in range(2, 13, 2):           # the lit segments
    rows[y][15] = rows[y][17] = "m"
box("r", 15, 15, 3, 1)              # REC CAL and PLAY CAL
box("r", 15, 18, 3, 1)
box("s", 15, 21, 3, 2)              # BYPASS
out = Path(__file__).resolve().parent.parent / "hd" / "tobocassettemtr.txt"
out.write_text("\n".join("".join(r) for r in rows) + "\n", "utf-8")
print(out.read_text("utf-8"))
