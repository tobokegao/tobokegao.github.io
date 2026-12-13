"""The TOBO SAMPLER mark: the waveform screen at the top of its panel. A navy screen 22 pixels
wide with the light blue rule along its top, the dotted waveform in the panel's light blue
(one dot every other pixel, standing up from the bottom as on the panel), the white S flag at
the left edge and the grey L and R flags with their lines. Drawn straight onto the 24x24 grid
for scripts/hd_icons.py. Writes icons-src/hd/tobosampler.txt (letters = the colors in
ICONS["tobosampler"]); then run
    python scripts/hd_icons.py --only tobosampler
"""
from pathlib import Path

N = 24
X0, X1, Y0, Y1 = 1, 23, 4, 20         # the screen: columns 1..22, rows 4..19
rows = [["d" if X0 <= x < X1 and Y0 <= y < Y1 else "." for x in range(N)] for y in range(N)]

for x in range(3, 21):                # the rule along the top
    rows[7][x] = "b"
FLAGS = {3: "w", 9: "s", 16: "s"}     # S, L, R: a line down to the bottom row of dots
for fx, c in FLAGS.items():
    rows[5][fx] = rows[5][fx + 1] = c  # the flag's head, two pixels wide
    rows[6][fx] = rows[6][fx + 1] = c
    for y in range(7, 19):
        rows[y][fx] = c
# the waveform: how many dots each column stands up from the bottom row (18), rows 18, 16, ...
HEIGHT = {5: 2, 7: 4, 11: 5, 13: 3, 18: 5, 20: 3}
for x, h in HEIGHT.items():
    for i in range(h):
        y = 18 - 2 * i
        if rows[y][x] == "d":
            rows[y][x] = "b"

out = Path(__file__).resolve().parent.parent / "hd" / "tobosampler.txt"
out.write_text("\n".join("".join(r) for r in rows) + "\n", "utf-8")
print(out.read_text("utf-8"))
