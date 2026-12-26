"""Neon text panels for the profile README: the About panel, section headings and project cards.

GitHub strips CSS and colour from README text, so the coloured text lives in SVG images instead.
JetBrains Mono is monospaced, which lets the script wrap lines exactly by counting characters.

Usage: python make_text_panels.py ASSETS_DIR
"""
import base64
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
(OUT / "projects").mkdir(parents=True, exist_ok=True)

PINK, CYAN, GOLD, LAV, BODY, WHITE = "#ff2a6d", "#05d9e8", "#ffd166", "#b9abe6", "#c8d3f5", "#ffffff"
BG, PANEL, LINE = "#0a0420", "#110a2e", "#2f2266"
ADV = 0.6  # JetBrains Mono advance width, in em


def b64(name):
    return base64.b64encode((HERE / "fonts" / name).read_bytes()).decode()


def font_css(*names):
    faces = {
        "orbitron": '@font-face{font-family:"Orbitron";font-weight:800;src:url(data:font/woff2;base64,%s) format("woff2")}',
        "mono400": '@font-face{font-family:"JBMono";font-weight:400;src:url(data:font/woff2;base64,%s) format("woff2")}',
        "mono600": '@font-face{font-family:"JBMono";font-weight:600;src:url(data:font/woff2;base64,%s) format("woff2")}',
    }
    files = {"orbitron": "orbitron800.woff2", "mono400": "jbmono400.woff2", "mono600": "jbmono600.woff2"}
    return "\n".join(faces[n] % b64(files[n]) for n in names)


GLOW = ('<filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="3" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


def beam(width, height, y0, dur, begin=0.0, color=CYAN):
    return (f'<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="{color}" stop-opacity="0.16"/><stop offset="1" stop-color="{color}" stop-opacity="0"/>'
            f'</linearGradient>', f'<rect x="-220" y="{y0}" width="220" height="{height}" fill="url(#beam)">'
            f'<animate attributeName="x" values="-220;{width}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></rect>')


def wrap(runs, size, width):
    """runs: list of (text, style). Returns lines, each a list of (text, style), wrapped by width in px."""
    max_chars = int(width // (size * ADV))
    words = []
    for text, style in runs:
        for i, w in enumerate(text.split(" ")):
            if w:
                words.append((w, style))
    lines, cur, n = [], [], 0
    for w, style in words:
        need = len(w) + (1 if cur else 0)
        if cur and n + need > max_chars:
            lines.append(cur)
            cur, n = [], 0
            need = len(w)
        cur.append((w, style))
        n += need
    if cur:
        lines.append(cur)
    return lines


def line_svg(line, x, y, size, styles):
    spans, prev, buf = [], None, []
    for w, style in line:
        if style != prev and buf:
            spans.append((" ".join(buf), prev))
            buf = []
        buf.append(w)
        prev = style
    if buf:
        spans.append((" ".join(buf), prev))
    out = []
    for i, (text, style) in enumerate(spans):
        lead = " " if i else ""
        fill, weight = styles[style]
        out.append(f'<tspan fill="{fill}" font-weight="{weight}">{escape(lead + text)}</tspan>')
    return f'<text x="{x}" y="{y}" font-family="JBMono,monospace" font-size="{size}" xml:space="preserve">{"".join(out)}</text>'


STYLES = {"b": (BODY, 400), "w": (WHITE, 600), "c": (CYAN, 600), "p": (PINK, 600)}


def write(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"{name}: {len(svg.encode()) // 1024} KB")


# ---------------------------------------------------------------- section headings
def heading(name, label, right):
    W, H = 1200, 64
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">',
           f'<defs><style>{font_css("orbitron", "mono600")}</style>{GLOW}</defs>',
           f'<rect width="{W}" height="{H}" fill="{BG}"/>',
           f'<text x="24" y="42" font-family="Orbitron,sans-serif" font-weight="800" font-size="26" letter-spacing="3" fill="{PINK}" filter="url(#glow)">&gt; {label}</text>']
    lx = 24 + (len(label) + 2) * 26 * 0.95 + 24
    svg.append(f'<line x1="{lx:.0f}" y1="33" x2="{W - 40 - len(right) * 13 * 0.6 - 30:.0f}" y2="33" stroke="{LINE}" stroke-width="2"/>')
    svg.append(f'<text x="{W - 24}" y="38" text-anchor="end" font-family="JBMono,monospace" font-weight="600" font-size="13" letter-spacing="2" fill="{LAV}">{right}</text>')
    svg.append(f'<rect x="{lx:.0f}" y="31" width="60" height="4" fill="{CYAN}" filter="url(#glow)">'
               f'<animate attributeName="x" values="{lx:.0f};{W - 260};{lx:.0f}" dur="6s" repeatCount="indefinite"/></rect>')
    svg.append('</svg>')
    write(name, "\n".join(svg))


heading("heading_projects.svg", "PROJECTS", "06 ENTRIES")
heading("heading_activity.svg", "ACTIVITY", "LIVE FEED")

# ---------------------------------------------------------------- about panel
ABOUT = [
    [("I come from", "b"), ("Gunadarma University, Indonesia,", "w"),
     ("and I am now in the double-degree M2 Health AI programme at Université Bourgogne Europe in Dijon, France. "
      "Before that I worked as a lab engineer in embedded systems.", "b")],
    [("I build AI that works as a", "b"), ("second opinion", "p"),
     ("for clinicians. I train and test deep learning models on medical images, such as liver tumours on MRI and "
      "tuberculosis on chest X-rays, and package them so a doctor can run a case through the model and compare its "
      "answer with their own reading. The model points out what it sees; the clinician makes the decision.", "b")],
]
STEPS = [
    ("01 // TRAIN", PINK, "Train on real cases.",
     "3D U-Net on liver MRI; ConvNeXt V2 on chest X-rays, checked with 5-fold cross-validation."),
    ("02 // CHECK", CYAN, "Do not miss the disease.",
     "Recall on the disease class comes first: 119 of 120 TB cases caught on the test set."),
    ("03 // HAND OVER", GOLD, "Let the doctor compare.",
     "Command-line tools, Docker images and Gradio demos that run on an ordinary CPU."),
]
NOTE = "NOTE // research and coursework projects; none of them is a certified medical device."

W, PAD, P_SIZE, P_LH = 1200, 40, 21, 33
body = []
y = 104
for para in ABOUT:
    for line in wrap(para, P_SIZE, W - 2 * PAD):
        body.append(line_svg(line, PAD, y, P_SIZE, STYLES))
        y += P_LH
    y += 14
# step cards
GAP, S_SIZE, S_LH = 20, 19, 28
cw = (W - 2 * PAD - 2 * GAP) / 3
step_lines = [wrap([(t, "b")], S_SIZE, cw - 36) for *_, t in STEPS]
ch = 40 + 34 + max(len(s) for s in step_lines) * S_LH + 18
cy = y + 6
for i, ((tag, col, title, _), lines) in enumerate(zip(STEPS, step_lines)):
    cx = PAD + i * (cw + GAP)
    body.append(f'<rect x="{cx:.0f}" y="{cy}" width="{cw:.0f}" height="{ch}" fill="{PANEL}" stroke="{LINE}"/>')
    body.append(f'<rect x="{cx:.0f}" y="{cy}" width="{cw:.0f}" height="3" fill="{col}" filter="url(#glow)">'
                f'<animate attributeName="opacity" values="1;0.45;1" dur="3s" begin="{i * 1.0}s" repeatCount="indefinite"/></rect>')
    body.append(f'<text x="{cx + 18:.0f}" y="{cy + 34}" font-family="JBMono,monospace" font-weight="600" font-size="15" letter-spacing="2" fill="{col}">{tag}</text>')
    body.append(f'<text x="{cx + 18:.0f}" y="{cy + 66}" font-family="JBMono,monospace" font-weight="600" font-size="20" fill="{WHITE}">{escape(title)}</text>')
    ly = cy + 66 + S_LH + 4
    for line in lines:
        body.append(line_svg(line, round(cx + 18), ly, S_SIZE, STYLES))
        ly += S_LH
y = cy + ch + 40
body.append(f'<text x="{PAD}" y="{y}" font-family="JBMono,monospace" font-size="15" fill="{LAV}">{escape(NOTE)}</text>')
H = y + 30
bdef, brect = beam(W, H - 80, 72, 7)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
       'aria-label="About: from Gunadarma University, Indonesia; M2 Health AI at Universite Bourgogne Europe; '
       'builds AI that works as a second opinion for clinicians">',
       f'<defs><style>{font_css("orbitron", "mono400", "mono600")}</style>{GLOW}{bdef}</defs>',
       f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="6" fill="{BG}" stroke="{LINE}"/>',
       f'<text x="{PAD}" y="58" font-family="Orbitron,sans-serif" font-weight="800" font-size="26" letter-spacing="3" fill="{PINK}" filter="url(#glow)">&gt; ABOUT</text>',
       f'<rect x="{PAD + 168}" y="36" width="14" height="24" fill="{PINK}">'
       '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></rect>',
       f'<line x1="{PAD}" y1="76" x2="{W - PAD}" y2="76" stroke="{LINE}"/>',
       *body, brect, '</svg>']
write("about.svg", "\n".join(svg))

# ---------------------------------------------------------------- languages panel
# level: number of CEFR segments lit (A1..C2 = 1..6); a .5 lights half a segment
LANGS = [
    ("INDONESIAN", "NATIVE", 6, PINK),
    ("ENGLISH", "WORKING LANGUAGE", None, CYAN),
    ("FRENCH", "A2 (LOW)", 1.5, GOLD),
]
CEFR = ["A1", "A2", "B1", "B2", "C1", "C2"]
W, PAD = 1200, 40
GAP = 20
cw = (W - 2 * PAD - 2 * GAP) / 3
H = 214
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
     'aria-label="Languages: Indonesian, native; English, working language; French, A2 (low)">',
     f'<defs><style>{font_css("orbitron", "mono400", "mono600")}</style>{GLOW}</defs>',
     f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="6" fill="{BG}" stroke="{LINE}"/>',
     f'<text x="{PAD}" y="52" font-family="Orbitron,sans-serif" font-weight="800" font-size="24" letter-spacing="3" fill="{PINK}" filter="url(#glow)">&gt; LANGUAGES</text>',
     f'<text x="{W - PAD}" y="50" text-anchor="end" font-family="JBMono,monospace" font-weight="600" font-size="13" letter-spacing="2" fill="{LAV}">CEFR SCALE // A1 TO C2</text>']
for i, (name, level, lit, col) in enumerate(LANGS):
    x0 = PAD + i * (cw + GAP)
    y0 = 78
    s.append(f'<rect x="{x0:.0f}" y="{y0}" width="{cw:.0f}" height="112" fill="{PANEL}" stroke="{LINE}"/>')
    s.append(f'<rect x="{x0:.0f}" y="{y0}" width="4" height="112" fill="{col}" filter="url(#glow)"/>')
    s.append(f'<text x="{x0 + 22:.0f}" y="{y0 + 34}" font-family="JBMono,monospace" font-weight="600" font-size="20" fill="{WHITE}">{name}</text>')
    s.append(f'<text x="{x0 + cw - 18:.0f}" y="{y0 + 34}" text-anchor="end" font-family="JBMono,monospace" font-weight="600" font-size="15" letter-spacing="1" fill="{col}">{level}</text>')
    seg_w = (cw - 44 - 5 * 6) / 6
    for k, lab in enumerate(CEFR if lit is not None else []):
        sx = x0 + 22 + k * (seg_w + 6)
        sy = y0 + 54
        s.append(f'<rect x="{sx:.1f}" y="{sy}" width="{seg_w:.1f}" height="14" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
        if lit is not None and k < lit:
            frac = min(1.0, lit - k)
            fw = seg_w * frac
            delay = 0.4 + i * 0.3 + k * 0.18
            total = delay + 0.35
            s.append(f'<rect x="{sx:.1f}" y="{sy}" width="{fw:.1f}" height="14" fill="{col}" filter="url(#glow)">'
                     f'<animate attributeName="width" values="0;0;{fw:.1f}" keyTimes="0;{delay / total:.3f};1" dur="{total:.2f}s" fill="freeze"/>'
                     f'<animate attributeName="opacity" values="1;0.6;1" dur="3s" begin="{2 + k * 0.2:.1f}s" repeatCount="indefinite"/></rect>')
        s.append(f'<text x="{sx + seg_w / 2:.1f}" y="{sy + 36}" text-anchor="middle" font-family="JBMono,monospace" font-size="13" fill="{LAV}">{lab}</text>')
    if lit is None:
        s.append(f'<text x="{x0 + 22:.0f}" y="{y0 + 72}" font-family="JBMono,monospace" font-size="15" fill="{BODY}">'
                 'Used daily in study and code.</text>')
s.append('</svg>')
write("languages.svg", "\n".join(s))

# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("p01.svg", "P-01 // MRI", "GROUP, ONGOING", "3D liver and tumour segmentation",
     "ATLAS challenge (MICCAI 2023): 3D U-Net with 16.6 M parameters on 60 contrast MRI volumes, scored with the nine official metrics.",
     "PyTorch · Docker · Bash", CYAN),
    ("p02.svg", "P-02 // X-RAY", "LEAD AI ENGINEER", "Tuberculosis on chest X-rays",
     "Second-opinion model, ConvNeXt V2 + CBAM on TBX11K: accuracy 98.3 % and macro AUC-ROC 0.9975 in 5-fold CV on a balanced 3,600-image subset.",
     "PyTorch · ONNX · Gradio", PINK),
    ("p03.svg", "P-03 // TEM", "GROUP PROJECT", "Nanoparticles in TEM images",
     "Classical image-processing pipeline, no machine learning: mean DICE 0.658 on 136 images.",
     "OpenCV · scikit-image · GitHub Actions", PINK),
    ("p04.svg", "P-04 // GRAPH", "GROUP OF 4", "AlzGraph",
     "LLM agents build an Alzheimer's knowledge graph. My part: PubMed retrieval through synonyms and MeSH terms.",
     "LangGraph · FastAPI · React", CYAN),
    ("p05.svg", "P-05 // LLM", "PERSONAL", "Light QA API",
     "Question answering with MiniLM retrieval and Qwen2.5-1.5B, served from Hugging Face Spaces.",
     "FastAPI · Docker", CYAN),
    ("p07.svg", "P-06 // FORENSICS", "PERSONAL", "Image manipulation localization",
     "Dual-stream U-Net (RGB + noise) that marks the edited regions of a photo: F1 0.728 on synthetic edits, 0.469 on the cross-dataset CASIA v1 test.",
     "PyTorch · OpenCV · Gradio", PINK),
]
CW_, CPAD, T_SIZE, T_LH = 600, 28, 19, 28
texts = [wrap([(p[4], "b")], T_SIZE, CW_ - 2 * CPAD) for p in PROJECTS]
CH_ = 132 + max(len(t) for t in texts) * T_LH + 44   # same height for every card, so rows line up
CUT = 26
for k, ((fname, code, role, title, text, stack, col), lines) in enumerate(zip(PROJECTS, texts)):
    shape = f"0,0 {CW_ - CUT},0 {CW_},{CUT} {CW_},{CH_} {CUT},{CH_} 0,{CH_ - CUT}"
    inner = f"1.5,1.5 {CW_ - CUT - 0.6},1.5 {CW_ - 1.5},{CUT + 0.6} {CW_ - 1.5},{CH_ - 1.5} {CUT + 0.6},{CH_ - 1.5} 1.5,{CH_ - CUT - 0.6}"
    bdef, brect = beam(CW_, CH_, 0, 5, begin=k * 0.8, color=col)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW_}" height="{CH_}" viewBox="0 0 {CW_} {CH_}" role="img" '
         f'aria-label="{escape(title)}: {escape(text)}">',
         f'<defs><style>{font_css("mono400", "mono600")}</style>{GLOW}{bdef}<clipPath id="cut"><polygon points="{shape}"/></clipPath></defs>',
         f'<polygon points="{shape}" fill="{PANEL}"/>',
         f'<g clip-path="url(#cut)">{brect}</g>',
         f'<polygon points="{inner}" fill="none" stroke="{col}" stroke-width="2" opacity="0.55" filter="url(#glow)">'
         f'<animate attributeName="opacity" values="0.55;0.95;0.55" dur="4s" begin="{k * 0.6}s" repeatCount="indefinite"/></polygon>',
         f'<text x="{CPAD}" y="44" font-family="JBMono,monospace" font-weight="600" font-size="16" letter-spacing="1.5" fill="{col}">{code}</text>',
         f'<text x="{CW_ - CUT - 12}" y="44" text-anchor="end" font-family="JBMono,monospace" font-weight="600" font-size="14" letter-spacing="1.5" fill="{LAV}">{role}</text>',
         f'<text x="{CPAD}" y="88" font-family="JBMono,monospace" font-weight="600" font-size="24" fill="{WHITE}">{escape(title)}</text>']
    ly = 88 + 40
    for line in lines:
        s.append(line_svg(line, CPAD, ly, T_SIZE, STYLES))
        ly += T_LH
    s.append(f'<text x="{CPAD}" y="{CH_ - 28}" font-family="JBMono,monospace" font-weight="600" font-size="16" fill="#ff7aa2">{escape(stack)}</text>')
    s.append('</svg>')
    write(f"projects/{fname}", "\n".join(s))
