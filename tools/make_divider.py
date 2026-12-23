"""Animated neon divider: a pink-to-cyan rule with a spark running along it.

Usage: python make_divider.py OUT.svg
"""
import sys
from pathlib import Path

svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="20" viewBox="0 0 1200 20" role="img" aria-label="divider">
<defs>
<linearGradient id="base" x1="0" x2="1"><stop offset="0" stop-color="#ff2a6d" stop-opacity="0"/><stop offset="0.2" stop-color="#ff2a6d"/><stop offset="0.8" stop-color="#05d9e8"/><stop offset="1" stop-color="#05d9e8" stop-opacity="0"/></linearGradient>
<linearGradient id="spark" x1="0" x2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
<filter id="g" x="-10%" y="-200%" width="120%" height="500%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<g filter="url(#g)">
<rect x="0" y="9" width="1200" height="2" fill="url(#base)"/>
<rect x="-160" y="8" width="160" height="4" fill="url(#spark)"><animate attributeName="x" values="-160;1200" dur="3.2s" repeatCount="indefinite"/></rect>
</g>
</svg>
'''
Path(sys.argv[1]).write_text(svg, encoding="utf-8")
print("ok")
