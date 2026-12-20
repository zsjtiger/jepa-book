#!/usr/bin/env python3
"""Generate a publication-grade portrait book cover (SVG + PNG) for JEPA Book."""

import os
import xml.etree.ElementTree as ET
import cairosvg

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT_DIR, exist_ok=True)

FONT_SANS = "\"'PingFang SC', 'Hiragino Sans GB', 'Noto Sans SC', sans-serif\""
FONT_MIXED = "\"'Arial Unicode MS', 'PingFang SC', sans-serif\""

# Build decorative pixel-to-latent grid fading into glowing manifold nodes
pixel_dots = []
for r in range(6):
    for c in range(5):
        px = 112 + c * 28
        py = 528 + r * 28
        op = 0.14 + (c * 0.08) + ((r + c) % 2) * 0.06
        fill = "#94a3b8" if c < 3 else "#2dd4bf"
        pixel_dots.append(f'<rect x="{px}" y="{py}" width="16" height="16" rx="3" fill="{fill}" opacity="{op:.2f}"/>')

# Delicate converging projection rays from pixel grid into latent core
proj_rays = []
for ry in [536, 564, 592, 620, 648, 676]:
    proj_rays.append(
        f'<path d="M 244 {ry} C 318 {ry}, 342 606, 424 606" fill="none" stroke="#34d399" stroke-width="1.2" stroke-dasharray="4 4" opacity="0.45"/>'
    )

# Latent orbital nodes
orbit_nodes = [
    (424, 606, 11, "#34d399", "#ffffff"),
    (526, 532, 7.5, "#38bdf8", "#e0f2fe"),
    (594, 616, 8.5, "#a7f3d0", "#ffffff"),
    (508, 692, 6.5, "#60a5fa", "#dbeafe"),
    (360, 514, 6.0, "#2dd4bf", "#ccfbf1"),
]

svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1120" width="800" height="1120">
  <defs>
    <linearGradient id="cover-bg" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0%" stop-color="#0b1523"/>
      <stop offset="52%" stop-color="#0f232c"/>
      <stop offset="100%" stop-color="#0b2e26"/>
    </linearGradient>
    <radialGradient id="glow-green" cx="62%" cy="54%" r="42%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#0d9488" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#0b1523" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-blue" cx="18%" cy="18%" r="36%">
      <stop offset="0%" stop-color="#3b82f6" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#0b1523" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accent-bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#34d399"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <pattern id="cover-dots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#64748b" opacity="0.25"/>
    </pattern>
    <marker id="arr-mint" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#34d399"/>
    </marker>
    <marker id="arr-sky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Deep Editorial Cover Background -->
  <rect width="800" height="1120" fill="url(#cover-bg)"/>
  <rect width="800" height="1120" fill="url(#cover-dots)"/>
  <rect width="800" height="1120" fill="url(#glow-green)"/>
  <rect width="800" height="1120" fill="url(#glow-blue)"/>

  <!-- Subtle outer architectural frame -->
  <rect x="44" y="44" width="712" height="1032" rx="18" fill="none" stroke="#34d399" stroke-opacity="0.20" stroke-width="1.2"/>

  <!-- Top Series Tag -->
  <rect x="78" y="88" width="54" height="5" rx="2.5" fill="url(#accent-bar)"/>
  <text x="148" y="96" font-family={FONT_MIXED} font-size="14" font-weight="700" letter-spacing="2" fill="#6ee7b7">JOINT-EMBEDDING PREDICTIVE ARCHITECTURE</text>

  <!-- Main Title Block -->
  <text x="78" y="218" font-family={FONT_SANS} font-size="88" font-weight="700" letter-spacing="3" fill="#f8fafc">JEPA</text>
  <rect x="78" y="242" width="120" height="4" rx="2" fill="#10b981"/>
  <text x="78" y="308" font-family={FONT_SANS} font-size="40" font-weight="700" letter-spacing="1" fill="#ecfdf5">在表征空间中预测世界</text>
  <text x="78" y="358" font-family={FONT_SANS} font-size="20" fill="#cbd5e1">从理论动机、核心架构到视频世界模型与自主规划</text>

  <!-- Delicate pill tags -->
  <g transform="translate(78, 392)">
    <rect x="0" y="0" width="96" height="28" rx="14" fill="#10b981" fill-opacity="0.18" stroke="#34d399" stroke-opacity="0.5"/>
    <text x="48" y="19" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="#a7f3d0">能量模型</text>

    <rect x="110" y="0" width="96" height="28" rx="14" fill="#0ea5e9" fill-opacity="0.18" stroke="#38bdf8" stroke-opacity="0.5"/>
    <text x="158" y="19" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="#bae6fd">I/V-JEPA</text>

    <rect x="220" y="0" width="96" height="28" rx="14" fill="#14b8a6" fill-opacity="0.18" stroke="#2dd4bf" stroke-opacity="0.5"/>
    <text x="268" y="19" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="#99f6e4">世界模型</text>

    <rect x="330" y="0" width="96" height="28" rx="14" fill="#10b981" fill-opacity="0.18" stroke="#34d399" stroke-opacity="0.5"/>
    <text x="378" y="19" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="#a7f3d0">潜空间规划</text>
  </g>

  <!-- Visual Centerpiece: Pixel Space -> Projection -> Latent Manifold Orbits -->
  <g id="cover-artwork">
    <!-- Left label: Pixel Space -->
    <text x="174" y="508" text-anchor="middle" font-family={FONT_MIXED} font-size="12" fill="#94a3b8" letter-spacing="1">PIXEL SPACE</text>
    {"".join(pixel_dots)}

    <!-- Converging projection lines -->
    {"".join(proj_rays)}

    <!-- Main latent manifold concentric orbits -->
    <ellipse cx="496" cy="606" rx="176" ry="74" transform="rotate(-18 496 606)" fill="none" stroke="#34d399" stroke-width="1.5" opacity="0.38"/>
    <ellipse cx="496" cy="606" rx="152" ry="96" transform="rotate(24 496 606)" fill="none" stroke="#38bdf8" stroke-width="1.4" opacity="0.32"/>
    <ellipse cx="496" cy="606" rx="112" ry="112" fill="#10b981" fill-opacity="0.06" stroke="#6ee7b7" stroke-width="1.2" stroke-dasharray="5 5" opacity="0.45"/>

    <!-- Manifold ribbon curve -->
    <path d="M 332 648 C 392 558, 488 532, 578 582 C 626 608, 658 586, 686 550" fill="none" stroke="#34d399" stroke-width="3" opacity="0.72" stroke-linecap="round"/>

    <!-- Prediction arrows in latent space -->
    <line x1="435" y1="598" x2="518" y2="538" stroke="#38bdf8" stroke-width="2.2" marker-end="url(#arr-sky)"/>
    <line x1="435" y1="607" x2="584" y2="615" stroke="#34d399" stroke-width="2.4" marker-end="url(#arr-mint)"/>
    <line x1="431" y1="616" x2="501" y2="686" stroke="#34d399" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr-mint)" opacity="0.8"/>

    <!-- Latent nodes -->
    {"".join(f'<circle cx="{cx}" cy="{cy}" r="{r + 7}" fill="{col}" opacity="0.20"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{st}" stroke-width="2"/>' for cx, cy, r, col, st in orbit_nodes)}

    <!-- Minimal node labels -->
    <text x="412" y="638" text-anchor="middle" font-family={FONT_MIXED} font-size="14" font-weight="700" fill="#a7f3d0">s_x</text>
    <text x="614" y="620" font-family={FONT_MIXED} font-size="14" font-weight="700" fill="#ecfdf5">ŝ_y</text>
    <text x="546" y="512" font-family={FONT_MIXED} font-size="13" font-weight="700" fill="#7dd3fc">z</text>

    <!-- Right label: Latent Space -->
    <text x="506" y="758" text-anchor="middle" font-family={FONT_MIXED} font-size="12" fill="#6ee7b7" letter-spacing="1.5">REPRESENTATION SPACE</text>
  </g>

  <!-- Subtle bottom rule + Author block -->
  <line x1="78" y1="886" x2="722" y2="886" stroke="#34d399" stroke-opacity="0.32" stroke-width="1.2"/>

  <text x="78" y="944" font-family={FONT_SANS} font-size="14" fill="#94a3b8" letter-spacing="2">作者 / AUTHOR</text>
  <text x="78" y="988" font-family={FONT_SANS} font-size="32" font-weight="700" fill="#f8fafc">Tiger（许奎）</text>

  <text x="722" y="952" text-anchor="end" font-family={FONT_MIXED} font-size="13" fill="#6ee7b7">Predicting in Abstract</text>
  <text x="722" y="974" text-anchor="end" font-family={FONT_MIXED} font-size="13" fill="#6ee7b7">Representation Space</text>
  <text x="722" y="1028" text-anchor="end" font-family={FONT_MIXED} font-size="12" fill="#64748b">github.com/zsjtiger/jepa-book</text>
</svg>
'''

ET.fromstring(svg)
svg_path = os.path.join(OUT_DIR, "cover.svg")
png_path = os.path.join(OUT_DIR, "cover.png")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg)
cairosvg.svg2png(url=svg_path, write_to=png_path, scale=2.0)
print(f"Generated {svg_path} and {png_path}")
