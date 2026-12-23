"""Neon toolkit panel (SVG) for the profile README.

Icons come from skillicons.dev (MIT licence) and are embedded as data URIs, so the image needs
no network access once it sits in the repo. Tools without an icon are drawn as neon chips.
A scan beam sweeps across the panel and the icon frames pulse one after another.

Usage: python make_toolkit.py OUT.svg
"""
import base64
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = sys.argv[1]

PINK, CYAN, GOLD, BG, PANEL, LINE = "#ff2a6d", "#05d9e8", "#ffd166", "#0a0420", "#110a2e", "#2f2266"

ROWS = [
    ("DEEP LEARNING", PINK, ["python", "pytorch", "tensorflow"],
     ["Keras", "nnU-Net v2", "timm", "PyTorch Geometric", "ONNX"]),
    ("CLASSICAL ML", CYAN, ["sklearn"], ["XGBoost", "LightGBM", "CatBoost", "Optuna"]),
    ("DATA + VIZ", GOLD, ["mysql", "redis"], ["pandas", "NumPy", "SciPy", "Matplotlib", "seaborn", "NetworkX"]),
    ("MEDICAL IMAGING", PINK, ["opencv", "matlab"], ["SimpleITK", "scikit-image", "pydicom", "nibabel", "MedPy"]),
    ("LLM + AGENTS", CYAN, [], ["LangGraph", "Ollama", "sentence-transformers", "Qwen2.5", "MiniLM"]),
    ("WEB + APPS", GOLD, ["html", "css", "react", "ts", "tailwind", "vite", "fastapi", "flask"],
     ["Streamlit", "Gradio"]),
    ("DEVOPS", PINK, ["docker", "linux", "githubactions", "git", "gitlab", "bash", "powershell"],
     ["Docker Compose", "HF Spaces", "GPU over SSH"]),
    ("EMBEDDED + DESIGN", CYAN, ["c", "cpp", "arduino", "raspberrypi", "firebase", "blender"],
     ["ESP32", "FreeRTOS", "KiCad", "MAX30102"]),
]

W = 1200
TOP, ROW_H, LABEL_W, ICON = 92, 72, 250, 48
H = TOP + ROW_H * len(ROWS) + 28
CHAR = 0.6 * 14  # JetBrains Mono advance at 14 px


def b64(path):
    return base64.b64encode(path.read_bytes()).decode()


o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
     'aria-label="Toolkit: deep learning, classical ML, data, medical imaging, LLM, web, DevOps, embedded and design">',
     f'''<defs><style>
@font-face{{font-family:"Orbitron";font-weight:800;src:url(data:font/woff2;base64,{b64(HERE / "fonts/orbitron800.woff2")}) format("woff2")}}
@font-face{{font-family:"JBMono";font-weight:600;src:url(data:font/woff2;base64,{b64(HERE / "fonts/jbmono600.woff2")}) format("woff2")}}
.h{{font-family:"Orbitron",sans-serif;font-weight:800}} .m{{font-family:"JBMono",monospace;font-weight:600}}
</style>
<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="0.5" stop-color="{CYAN}" stop-opacity="0.22"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="panel"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="6"/></clipPath>
</defs>''',
     f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="6" fill="{BG}" stroke="{LINE}"/>',
     f'<text x="40" y="52" class="h" font-size="22" letter-spacing="3" fill="{PINK}" filter="url(#glow)">&gt; TOOLKIT</text>',
     f'<text x="{W-40}" y="52" class="m" font-size="13" letter-spacing="2" fill="#a99bd9" text-anchor="end">LOADOUT // {len(ROWS)} MODULES</text>',
     f'<line x1="40" y1="70" x2="{W-40}" y2="70" stroke="{LINE}"/>']

slot = 0
for r, (label, color, icons, chips) in enumerate(ROWS):
    y = TOP + r * ROW_H
    cy = y + (ROW_H - 12) / 2
    o.append(f'<rect x="40" y="{y}" width="{W-80}" height="{ROW_H-12}" fill="{PANEL}" stroke="{LINE}"/>')
    o.append(f'<rect x="40" y="{y}" width="4" height="{ROW_H-12}" fill="{color}" filter="url(#glow)"/>')
    o.append(f'<text x="62" y="{cy+5:.0f}" class="m" font-size="14" letter-spacing="2" fill="{color}">{label}</text>')
    x = 40 + LABEL_W
    for name in icons:
        icon = HERE / "icons" / f"{name}.svg"
        begin = slot * 0.35
        o.append(f'<rect x="{x-3}" y="{y+3}" width="{ICON+6}" height="{ICON+6}" rx="12" fill="none" stroke="{color}" '
                 f'stroke-width="2" opacity="0" filter="url(#glow)"><animate attributeName="opacity" '
                 f'values="0;0.9;0" keyTimes="0;0.06;0.16" dur="9s" begin="{begin:.2f}s" repeatCount="indefinite"/></rect>')
        o.append(f'<image x="{x}" y="{y+6}" width="{ICON}" height="{ICON}" '
                 f'href="data:image/svg+xml;base64,{b64(icon)}"><title>{name}</title></image>')
        x += ICON + 12
        slot += 1
    if icons:
        x += 10
    for chip in chips:
        cw = len(chip) * CHAR + 24
        if x + cw > W - 52:
            raise SystemExit(f"row {label}: chip {chip!r} does not fit")
        o.append(f'<rect x="{x}" y="{cy-12:.0f}" width="{cw:.0f}" height="30" fill="none" stroke="{color}" stroke-opacity="0.75"/>')
        o.append(f'<text x="{x + 12}" y="{cy+8:.0f}" class="m" font-size="14" fill="#e6f1ff">{chip}</text>')
        x += cw + 10

o.append(f'<g clip-path="url(#panel)"><rect x="-260" y="72" width="260" height="{H-90}" fill="url(#beam)">'
         f'<animate attributeName="x" values="-260;{W}" dur="4.5s" repeatCount="indefinite"/></rect></g>')
o.append('</svg>')

Path(out).write_text("\n".join(o), encoding="utf-8")
print("rows", len(ROWS), "bytes", Path(out).stat().st_size)
