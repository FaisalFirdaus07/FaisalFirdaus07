"""Animated cyberpunk header (SVG) for the profile README.

A rotating 3D DNA helix, a perspective grid that scrolls towards the viewer, a striped neon sun,
a skyline with blinking windows and a glitching name. SMIL and CSS only, so it animates inside
a README <img>. Fonts are embedded, because GitHub does not load web fonts for images.

Usage: python make_header.py OUT.svg
"""
import base64
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = sys.argv[1]
W, H, YH = 1200, 400, 250          # width, height, horizon
PINK, CYAN, PURPLE, BG = "#ff2a6d", "#05d9e8", "#7b2ff7", "#0d0628"
SUN_X, SUN_Y, SUN_R = 780, YH - 62, 132
rnd = random.Random(7)

TAGLINES = [("// HEALTH AI &#183; MEDICAL IMAGE ANALYSIS", CYAN),
            ("// 3D DESIGN &#183; EMBEDDED SYSTEMS", PINK)]
SUBTITLE = "M2 HEALTH AI &#183; UNIVERSIT&#201; BOURGOGNE EUROPE"


def b64(name):
    return base64.b64encode((HERE / "fonts" / name).read_bytes()).decode()


def vals(seq, fmt="{:.1f}"):
    return ";".join(fmt.format(v) for v in seq)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
     'aria-label="Faisal Firdaus: Health AI, medical image analysis, 3D design and embedded systems">']
o.append(f'''<defs>
<style>
@font-face{{font-family:"Orbitron";font-weight:800;src:url(data:font/woff2;base64,{b64("orbitron800.woff2")}) format("woff2")}}
@font-face{{font-family:"JBMono";font-weight:600;src:url(data:font/woff2;base64,{b64("jbmono600.woff2")}) format("woff2")}}
.name{{font-family:"Orbitron",sans-serif;font-weight:800;font-size:66px;letter-spacing:2px}}
.mono{{font-family:"JBMono",monospace;font-weight:600}}
@keyframes gp{{0%,88%,100%{{transform:translate(0,0)}}89%{{transform:translate(-5px,1px)}}91%{{transform:translate(4px,-2px)}}93%{{transform:translate(-2px,0)}}95%{{transform:translate(3px,1px)}}}}
@keyframes gc{{0%,88%,100%{{transform:translate(0,0)}}89%{{transform:translate(5px,-1px)}}91%{{transform:translate(-4px,2px)}}93%{{transform:translate(2px,0)}}95%{{transform:translate(-3px,-1px)}}}}
@keyframes slice{{0%,88%,100%{{clip-path:inset(0 0 0 0)}}90%{{clip-path:inset(30% 0 52% 0);transform:translate(10px,0)}}92%{{clip-path:inset(62% 0 18% 0);transform:translate(-8px,0)}}94%{{clip-path:inset(0 0 0 0)}}}}
.gp{{animation:gp 3.5s infinite}} .gc{{animation:gc 3.5s infinite}} .sl{{animation:slice 3.5s infinite}}
@media (prefers-reduced-motion: reduce){{.gp,.gc,.sl{{animation:none}}}}
</style>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05010f"/><stop offset="0.65" stop-color="{BG}"/><stop offset="1" stop-color="#3b0a4f"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd166"/><stop offset="0.45" stop-color="{PINK}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="0.35" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="floorMask"><rect x="0" y="{YH}" width="{W}" height="{H-YH}" fill="url(#fade)"/></mask>
<clipPath id="sunClip"><circle cx="{SUN_X}" cy="{SUN_Y}" r="{SUN_R}"/></clipPath>
<clipPath id="sunLower"><rect x="600" y="{YH-80}" width="400" height="90"/></clipPath>
<clipPath id="skyClip"><rect x="0" y="0" width="{W}" height="{YH}"/></clipPath>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="bigglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
</defs>''')

# sky and twinkling stars
o.append(f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{YH}" fill="url(#sky)"/>')
for _ in range(46):
    x, y = rnd.uniform(0, W), rnd.uniform(6, YH - 90)
    d, b = rnd.uniform(2.2, 5.5), rnd.uniform(0, 4)
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([0.8, 1, 1.3]):.1f}" fill="#e6f1ff">'
             f'<animate attributeName="opacity" values="0.15;1;0.15" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

# sun with stripes sliding down
o.append(f'<circle cx="{SUN_X}" cy="{SUN_Y}" r="150" fill="{PINK}" opacity="0.35" filter="url(#bigglow)"/>')
o.append('<g clip-path="url(#sunClip)">')
o.append(f'<rect x="640" y="{YH-196}" width="280" height="206" fill="url(#sun)"/>')
o.append('<g clip-path="url(#sunLower)"><g>')
for k in range(9):
    o.append(f'<rect x="640" y="{YH - 84 + k * 14}" width="280" height="{3 + k * 0.7:.1f}" fill="{BG}"/>')
o.append('<animateTransform attributeName="transform" type="translate" values="0 0;0 14" dur="2.4s" repeatCount="indefinite"/></g></g></g>')


def skyline(x0, x1, hmin, hmax, fill, win_p):
    x = x0
    while x < x1:
        w = rnd.randint(26, 52)
        h = rnd.randint(hmin, hmax)
        if 660 < x < 900:          # keep the sun visible
            h = min(h, rnd.randint(18, 46))
        o.append(f'<rect x="{x}" y="{YH-h}" width="{w}" height="{h}" fill="{fill}"/>')
        for wx in range(x + 5, x + w - 6, 9):
            for wy in range(YH - h + 8, YH - 6, 12):
                if rnd.random() < win_p:
                    col = rnd.choice([CYAN, CYAN, PINK, "#ffd166"])
                    d, b = rnd.uniform(1.5, 7), rnd.uniform(0, 6)
                    o.append(f'<rect x="{wx}" y="{wy}" width="4" height="5" fill="{col}">'
                             f'<animate attributeName="opacity" values="1;1;0.1;1" keyTimes="0;0.7;0.75;1" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></rect>')
        x += w + rnd.randint(2, 10)


o.append('<g clip-path="url(#skyClip)">')
skyline(440, W, 40, 120, "#1a0b3a", 0.10)
skyline(470, W, 20, 80, "#0f0524", 0.16)
o.append('</g>')

# rotating 3D DNA helix: x, size and opacity follow the depth of each base
CX, TOP, BOT, R, N, FR = 1050, 34, 236, 44, 15, 48
o.append('<g filter="url(#glow)"><g>')
o.append('<animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="5s" repeatCount="indefinite"/>')
thetas = [2 * math.pi * f / FR for f in range(FR + 1)]
for k in range(N):
    y = TOP + (BOT - TOP) * k / (N - 1)
    ph = k * 0.52
    xa = [CX + R * math.cos(t + ph) for t in thetas]
    xb = [CX + R * math.cos(t + ph + math.pi) for t in thetas]
    za = [math.sin(t + ph) for t in thetas]
    zb = [-z for z in za]
    o.append(f'<line y1="{y:.1f}" y2="{y:.1f}" stroke="{PURPLE}" stroke-width="2" opacity="0.75">'
             f'<animate attributeName="x1" values="{vals(xa)}" dur="7s" repeatCount="indefinite"/>'
             f'<animate attributeName="x2" values="{vals(xb)}" dur="7s" repeatCount="indefinite"/></line>')
    for xs, zs, col in ((xa, za, PINK), (xb, zb, CYAN)):
        o.append(f'<circle cy="{y:.1f}" fill="{col}">'
                 f'<animate attributeName="cx" values="{vals(xs)}" dur="7s" repeatCount="indefinite"/>'
                 f'<animate attributeName="r" values="{vals([3.2 + 2.6 * (z + 1) / 2 for z in zs], "{:.2f}")}" dur="7s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="{vals([0.35 + 0.65 * (z + 1) / 2 for z in zs], "{:.2f}")}" dur="7s" repeatCount="indefinite"/></circle>')
o.append('</g></g>')

# floor: perspective grid scrolling towards the viewer
o.append(f'<rect x="0" y="{YH}" width="{W}" height="{H-YH}" fill="#0a0420"/>')
o.append(f'<g mask="url(#floorMask)" stroke="{PINK}" stroke-width="1.6" filter="url(#glow)">')
VX, F = 600, H - YH
for j in range(-16, 17):
    o.append(f'<line x1="{VX}" y1="{YH}" x2="{VX + j * 95}" y2="{H}"/>')
SAMPLES = 24
for i in range(16):
    ys = []
    for s in range(SAMPLES + 1):
        w = 1 + i - s / SAMPLES
        ys.append(min(H + 40, YH + F / w) if w > 0.05 else H + 40)
    o.append(f'<line x1="0" x2="{W}"><animate attributeName="y1" values="{vals(ys)}" dur="1.6s" repeatCount="indefinite"/>'
             f'<animate attributeName="y2" values="{vals(ys)}" dur="1.6s" repeatCount="indefinite"/></line>')
o.append('</g>')
o.append(f'<line x1="0" y1="{YH}" x2="{W}" y2="{YH}" stroke="{PINK}" stroke-width="2.2" filter="url(#glow)"/>')

# name block
for n, (text, col) in enumerate(TAGLINES):
    o.append(f'<text x="64" y="{54 + n * 24}" class="mono" font-size="15" letter-spacing="4" fill="{col}">{text}</text>')
for line, y in (("FAISAL", 156), ("FIRDAUS", 228)):
    o.append(f'<g class="gp"><text x="64" y="{y}" class="name" fill="{PINK}" opacity="0.85" transform="translate(3 0)">{line}</text></g>')
    o.append(f'<g class="gc"><text x="64" y="{y}" class="name" fill="{CYAN}" opacity="0.85" transform="translate(-3 0)">{line}</text></g>')
    o.append(f'<g class="sl"><text x="64" y="{y}" class="name" fill="#ffffff">{line}</text></g>')
o.append(f'<text x="64" y="{YH + 46}" class="mono" font-size="15" fill="#d1c4ff">{SUBTITLE}</text>')
o.append('</svg>')

Path(out).write_text("\n".join(o), encoding="utf-8")
print("bytes", Path(out).stat().st_size)
