"""Isometric 3D contribution chart in the neon palette.

Bars rise on load and the brightest tops pulse. Pass the JSON answer of GitHub's GraphQL
contributionCalendar query to draw real data; without it the chart shows sample data and says so.

Usage: python make_contrib3d.py OUT.svg [calendar.json]
"""
import json
import random
import sys
from datetime import date
from pathlib import Path

out = sys.argv[1]
data_file = sys.argv[2] if len(sys.argv) > 2 else None
rnd = random.Random(11)
W, H = 1200, 470
WEEKS, DAYS = 30, 7
CW, CH = 15, 8.6
OX, OY = 600 - (WEEKS - DAYS) * CW / 2, 104
TOP = ["#1d1440", "#5b1a78", "#a3217f", "#e0287a", "#ff2a6d"]
LEFT = ["#140d2e", "#3d1153", "#6e1757", "#9a1b55", "#b81e4d"]
RIGHT = ["#0f0a24", "#2c0c3d", "#511142", "#73143f", "#8a1638"]
LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

cells = []
if data_file:
    cal = json.loads(Path(data_file).read_text(encoding="utf-8"))
    cal = cal["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"][-WEEKS:]
    first = WEEKS - len(weeks)
    count = 0
    for w, week in enumerate(weeks, start=first):
        for day in week["contributionDays"]:
            d = (date.fromisoformat(day["date"]).weekday() + 1) % 7   # GitHub rows start on Sunday
            cells.append((w, d, LEVEL.get(day["contributionLevel"], 0)))
            count += day["contributionCount"]
    caption = f"LAST {len(weeks)} WEEKS // {count} CONTRIBUTIONS // REDRAWN DAILY"
else:
    for w in range(WEEKS):
        for d in range(DAYS):
            v = rnd.random() * (0.6 + 0.4 * (w / WEEKS))
            lvl = 0 if v < 0.28 else 1 if v < 0.45 else 2 if v < 0.6 else 3 if v < 0.72 else 4
            cells.append((w, d, lvl))
    caption = "SAMPLE DATA: THE DAILY ACTION DRAWS THE REAL ONE"

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
     f'aria-label="3D contribution chart: {caption.lower()}">',
     '<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2" result="b"/>'
     '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
     '</defs>',
     f'<rect width="{W}" height="{H}" fill="#0a0420"/>']

cells.sort(key=lambda c: (c[0] + c[1], c[0]))
for w, d, lvl in cells:
    x = OX + (w - d) * CW
    y = OY + (w + d) * CH
    h = 3 + lvl * 15 + (rnd.random() * 8 if lvl else 0)

    def faces(hh):
        return (f"{x-CW},{y+CH-hh} {x},{y+2*CH-hh} {x},{y+2*CH} {x-CW},{y+CH}",
                f"{x+CW},{y+CH-hh} {x},{y+2*CH-hh} {x},{y+2*CH} {x+CW},{y+CH}",
                f"{x},{y-hh} {x+CW},{y+CH-hh} {x},{y+2*CH-hh} {x-CW},{y+CH-hh}")

    flat, full = faces(0), faces(h)
    begin = f"{(w + d) * 0.035:.2f}s"
    rise = ('<animate attributeName="points" from="{a}" to="{b}" dur="1.1s" begin="' + begin +
            '" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1"/>')
    pulse = (f'<animate attributeName="opacity" values="1;0.55;1" dur="{rnd.uniform(2, 4):.1f}s" '
             f'begin="{rnd.uniform(1.5, 4):.1f}s" repeatCount="indefinite"/>') if lvl == 4 else ''
    glow = ' filter="url(#g)"' if lvl == 4 else ''
    cols = (LEFT[lvl], RIGHT[lvl], TOP[lvl])
    parts = []
    for i in range(3):
        extra = glow if i == 2 else ''
        inner = rise.format(a=flat[i], b=full[i]) + (pulse if i == 2 else '')
        parts.append(f'<polygon points="{full[i]}" fill="{cols[i]}"{extra}>{inner}</polygon>')
    o.append('<g>' + ''.join(parts) + '</g>')

o.append('<text x="40" y="44" font-family="Consolas,monospace" font-size="15" letter-spacing="3" fill="#05d9e8">'
         '// CONTRIBUTIONS 3D</text>')
o.append(f'<text x="40" y="68" font-family="Consolas,monospace" font-size="13" fill="#b9abe6">{caption}</text>')
o.append('</svg>')
Path(out).write_text("\n".join(o), encoding="utf-8")
print(caption)
