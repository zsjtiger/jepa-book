#!/usr/bin/env python3
"""Shared SVG component & vector icon kit for the JEPA Book Project (process-infographic-svg style)."""

import os
import xml.etree.ElementTree as ET
import cairosvg

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT_DIR, exist_ok=True)

# CairoSVG picks the first font in font-family without multi-font fallback.
FONT_SANS = "\"'PingFang SC', 'Hiragino Sans GB', 'Noto Sans SC', sans-serif\""
FONT_MIXED = "\"'Arial Unicode MS', 'PingFang SC', sans-serif\""
FONT_MATH = "\"'STIXGeneral', 'Arial Unicode MS', serif\""

# Fixed colour semantics across the whole book
C_BLUE = "#2563eb"
C_BLUE_LT = "#eff6ff"
C_PURPLE = "#7c3aed"
C_PURPLE_LT = "#f5f3ff"
C_TEAL = "#0d9488"
C_TEAL_LT = "#f0fdfa"
C_GREEN = "#16a34a"
C_GREEN_LT = "#f0fdf4"
C_AMBER = "#d97706"
C_AMBER_LT = "#fffbeb"
C_RED = "#dc2626"
C_RED_LT = "#fef2f2"
C_ORANGE = "#ea580c"
C_ORANGE_LT = "#fff7ed"
C_BRAND = "#1E7A55"

C_TEXT = "#1f2937"
C_SUB = "#64748b"
C_MUTED = "#94a3b8"
C_BORDER = "#d9dee7"
C_GRID = "#e2e8f0"
C_BG = "#f8fafc"
C_WHITE = "#ffffff"

COLOR_LT = {
    C_BLUE: C_BLUE_LT,
    C_PURPLE: C_PURPLE_LT,
    C_TEAL: C_TEAL_LT,
    C_GREEN: C_GREEN_LT,
    C_AMBER: C_AMBER_LT,
    C_RED: C_RED_LT,
    C_ORANGE: C_ORANGE_LT,
    C_BRAND: "#ecfdf5",
    C_SUB: "#f1f5f9",
}

ARROW_ID = {
    C_BLUE: "arrow-blue",
    C_PURPLE: "arrow-purple",
    C_TEAL: "arrow-teal",
    C_GREEN: "arrow-green",
    C_AMBER: "arrow-amber",
    C_RED: "arrow-red",
    C_ORANGE: "arrow-orange",
    C_SUB: "arrow-slate",
    C_TEXT: "arrow-dark",
}


def esc(s: str) -> str:
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def sub(txt: str, fs: int = 9) -> str:
    """Subscript helper. Do not use inside text-anchor='middle' in CairoSVG."""
    return f'<tspan dy="3" font-size="{fs}">{esc(txt)}</tspan><tspan dy="-3">&#8203;</tspan>'


def sup(txt: str, fs: int = 9) -> str:
    """Superscript helper. Do not use inside text-anchor='middle' in CairoSVG."""
    return f'<tspan dy="-4" font-size="{fs}">{esc(txt)}</tspan><tspan dy="4">&#8203;</tspan>'


def _markers() -> str:
    defs = []
    for color, mid in ARROW_ID.items():
        defs.append(
            f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" '
            f'markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
            f'<path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{color}"/></marker>'
        )
    return "\n    ".join(defs)


def render_page(
    filename: str,
    fig_num: str,
    title: str,
    subtitle: str,
    footer_left: str,
    page_label: str,
    body: str,
    width: int = 1200,
    height: int = 800,
    scale: float = 1.5,
) -> None:
    fy = height - 52
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <filter id="shadow" x="-6%" y="-6%" width="112%" height="118%">
      <feDropShadow dx="0" dy="4" stdDeviation="7" flood-color="#0f172a" flood-opacity="0.06"/>
    </filter>
    <filter id="shadow-sm" x="-8%" y="-8%" width="116%" height="124%">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.05"/>
    </filter>
    <linearGradient id="bg-grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#fcfdff"/>
    </linearGradient>
    <linearGradient id="jepa-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f0fdf4"/>
      <stop offset="100%" stop-color="#dcfce7"/>
    </linearGradient>
    <linearGradient id="blue-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#eff6ff"/>
      <stop offset="100%" stop-color="#dbeafe"/>
    </linearGradient>
    <linearGradient id="teal-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f0fdfa"/>
      <stop offset="100%" stop-color="#ccfbf1"/>
    </linearGradient>
    <linearGradient id="purple-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f5f3ff"/>
      <stop offset="100%" stop-color="#ede9fe"/>
    </linearGradient>
    <linearGradient id="amber-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fffbeb"/>
      <stop offset="100%" stop-color="#fef3c7"/>
    </linearGradient>
    <pattern id="subtle-dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#cbd5e1" opacity="0.5"/>
    </pattern>
    {_markers()}
  </defs>

  <rect width="{width}" height="{height}" fill="url(#bg-grad)"/>
  <rect x="40" y="28" width="28" height="4" rx="2" fill="{C_BRAND}"/>

  <g id="caption-block">
    <text x="76" y="34" font-family={FONT_SANS} font-size="14" font-weight="700" fill="{C_BRAND}">{esc(fig_num)}</text>
    <text x="40" y="68" font-family={FONT_MIXED} font-size="22" font-weight="700" fill="{C_TEXT}">{esc(title)}</text>
    <text x="40" y="93" font-family={FONT_MIXED} font-size="13" fill="{C_SUB}">{esc(subtitle)}</text>
  </g>

  <g id="diagram-body">
{body}
  </g>

  <g id="footer">
    <line x1="40" y1="{fy}" x2="{width - 40}" y2="{fy}" stroke="{C_BORDER}" stroke-width="1"/>
    <text x="40" y="{fy + 24}" font-family={FONT_SANS} font-size="11" fill="{C_SUB}">{esc(footer_left)}</text>
    <text x="{width - 40}" y="{fy + 24}" text-anchor="end" font-family={FONT_SANS} font-size="11" fill="{C_SUB}">{esc(page_label)}</text>
  </g>
</svg>
'''
    ET.fromstring(svg)
    svg_path = os.path.join(OUT_DIR, f"{filename}.svg")
    png_path = os.path.join(OUT_DIR, f"{filename}.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    cairosvg.svg2png(url=svg_path, write_to=png_path, scale=scale)
    print(f"[OK] {filename} ({width}x{height})")


# --- Vector Icon Library (pure paths, zero emoji) ---

_ICON_PATHS = {
    "noise": '<path d="M4 14 L7.5 6.5 L11.5 21 L15.5 6 L19.5 21.5 L24 14" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "curve": '<path d="M5 21 C9 11, 16 8, 22.5 7.5" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"/><path d="M18.5 4.8 L22.8 7.5 L19.2 11" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9.5" cy="14" r="2.5" fill="{c}"/>',
    "grid": '<circle cx="8.5" cy="19.5" r="2.4" fill="{c}"/><circle cx="19.5" cy="8.5" r="2.4" fill="{c}"/><circle cx="19.5" cy="19.5" r="1.9" fill="{c}" opacity="0.4"/><circle cx="8.5" cy="8.5" r="1.9" fill="{c}" opacity="0.4"/><line x1="10.5" y1="17.5" x2="17.5" y2="10.5" stroke="{c}" stroke-width="1.9" stroke-linecap="round"/>',
    "encoder": '<polygon points="5.5,6.5 22.5,6.5 16.5,14.5 16.5,21.5 11.5,21.5 11.5,14.5" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><line x1="8" y1="10" x2="20" y2="10" stroke="{c}" stroke-width="1.3" opacity="0.6"/>',
    "pixel": '<rect x="6" y="6" width="6.5" height="6.5" rx="1.2" fill="{c}"/><rect x="15.5" y="6" width="6.5" height="6.5" rx="1.2" fill="{c}" opacity="0.38"/><rect x="6" y="15.5" width="6.5" height="6.5" rx="1.2" fill="{c}" opacity="0.38"/><rect x="15.5" y="15.5" width="6.5" height="6.5" rx="1.2" fill="{c}"/>',
    "predictor": '<circle cx="8" cy="18.5" r="2.8" fill="{c}"/><circle cx="20" cy="9.5" r="2.8" fill="none" stroke="{c}" stroke-width="2"/><path d="M10.5 16.5 L17.5 11.5" stroke="{c}" stroke-width="2" stroke-dasharray="3 2" stroke-linecap="round"/>',
    "target": '<circle cx="14" cy="14" r="8" fill="none" stroke="{c}" stroke-width="1.8"/><circle cx="14" cy="14" r="4.5" fill="none" stroke="{c}" stroke-width="1.3" opacity="0.6"/><circle cx="14" cy="14" r="2.2" fill="{c}"/>',
    "shield": '<path d="M14 5 L22 8.2 V14 C22 18.8 18 21.8 14 23 C10 21.8 6 18.8 6 14 V8.2 Z" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><path d="M10.2 14 L13 16.8 L18 11.2" fill="none" stroke="{c}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
    "bottleneck": '<path d="M6.5 6 H21.5 L15.8 14 L21.5 22 H6.5 L12.2 14 Z" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/>',
    "uncertainty": '<circle cx="14" cy="14" r="8" fill="none" stroke="{c}" stroke-width="1.8" stroke-dasharray="3 2"/><circle cx="10.8" cy="11.8" r="1.6" fill="{c}"/><circle cx="17.2" cy="16.2" r="1.6" fill="{c}"/><circle cx="16.2" cy="10.8" r="1.4" fill="{c}" opacity="0.7"/>',
    "energy": '<path d="M4 19 C7 19, 8 8, 12 8 C15 8, 16 18, 19 18 C21 18, 22 11, 24 9" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="8" r="2" fill="{c}"/><circle cx="19" cy="18" r="2" fill="{c}"/>',
    "latent": '<circle cx="14" cy="14" r="3" fill="{c}"/><ellipse cx="14" cy="14" rx="9" ry="4" fill="none" stroke="{c}" stroke-width="1.6"/><ellipse cx="14" cy="14" rx="9" ry="4" transform="rotate(60 14 14)" fill="none" stroke="{c}" stroke-width="1.4" opacity="0.65"/>',
    "layers": '<polygon points="14,5 23,10 14,15 5,10" fill="{c}" opacity="0.25" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/><polyline points="5,14.5 14,19.5 23,14.5" fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/><polyline points="5,18.5 14,23.5 23,18.5" fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>',
    "clock": '<circle cx="14" cy="14" r="8.5" fill="none" stroke="{c}" stroke-width="1.8"/><polyline points="14,9 14,14 18,16.5" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "video": '<rect x="5" y="8" width="13" height="12" rx="2" fill="none" stroke="{c}" stroke-width="1.8"/><polygon points="18,12 23,9 23,19 18,16" fill="{c}" opacity="0.3" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>',
    "image": '<rect x="5" y="6.5" width="18" height="15" rx="2" fill="none" stroke="{c}" stroke-width="1.8"/><circle cx="10.5" cy="11.5" r="1.8" fill="{c}"/><polyline points="6.5,19 12,13.5 16,17.5 19,14.5 21.5,18" fill="none" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>',
    "database": '<ellipse cx="14" cy="8" rx="7.5" ry="3" fill="{c}" opacity="0.22" stroke="{c}" stroke-width="1.7"/><path d="M6.5 8 V19.5 C6.5 21.2 9.9 22.5 14 22.5 C18.1 22.5 21.5 21.2 21.5 19.5 V8" fill="none" stroke="{c}" stroke-width="1.7"/><path d="M6.5 13.8 C6.5 15.5 9.9 16.8 14 16.8 C18.1 16.8 21.5 15.5 21.5 13.8" fill="none" stroke="{c}" stroke-width="1.5"/>',
    "cube": '<polygon points="14,5 22,9.5 22,18.5 14,23 6,18.5 6,9.5" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><polyline points="6,9.5 14,14 22,9.5" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><line x1="14" y1="14" x2="14" y2="23" stroke="{c}" stroke-width="1.8"/>',
    "masked": '<rect x="5.5" y="5.5" width="4.8" height="4.8" rx="0.8" fill="{c}"/><rect x="11.6" y="5.5" width="4.8" height="4.8" rx="0.8" fill="none" stroke="{c}" stroke-width="1.2" stroke-dasharray="2 1"/><rect x="17.7" y="5.5" width="4.8" height="4.8" rx="0.8" fill="{c}"/><rect x="5.5" y="11.6" width="4.8" height="4.8" rx="0.8" fill="none" stroke="{c}" stroke-width="1.2" stroke-dasharray="2 1"/><rect x="11.6" y="11.6" width="4.8" height="4.8" rx="0.8" fill="none" stroke="{c}" stroke-width="1.2" stroke-dasharray="2 1"/><rect x="17.7" y="11.6" width="4.8" height="4.8" rx="0.8" fill="{c}"/><rect x="5.5" y="17.7" width="4.8" height="4.8" rx="0.8" fill="{c}"/><rect x="11.6" y="17.7" width="4.8" height="4.8" rx="0.8" fill="{c}"/><rect x="17.7" y="17.7" width="4.8" height="4.8" rx="0.8" fill="none" stroke="{c}" stroke-width="1.2" stroke-dasharray="2 1"/>',
    "brain": '<path d="M13 6 C9.5 6 7 8.3 7 11.2 C5.6 12 5 13.7 5.8 15.2 C5.5 17.5 7 19.6 9.2 20 C10 21.4 11.4 22 13 22 Z" fill="{c}" opacity="0.2" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/><path d="M15 6 C18.5 6 21 8.3 21 11.2 C22.4 12 23 13.7 22.2 15.2 C22.5 17.5 21 19.6 18.8 20 C18 21.4 16.6 22 15 22 Z" fill="none" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>',
    "robot": '<rect x="6.5" y="9" width="15" height="12" rx="3" fill="none" stroke="{c}" stroke-width="1.8"/><circle cx="11" cy="14.5" r="1.6" fill="{c}"/><circle cx="17" cy="14.5" r="1.6" fill="{c}"/><line x1="14" y1="5" x2="14" y2="9" stroke="{c}" stroke-width="1.8"/><circle cx="14" cy="4.8" r="1.5" fill="{c}"/><line x1="10.5" y1="18" x2="17.5" y2="18" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>',
    "car": '<path d="M6 16 L8 10.5 H20 L22 16 V20 H6 Z" fill="{c}" opacity="0.18" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/><circle cx="9.5" cy="19.5" r="2" fill="{c}"/><circle cx="18.5" cy="19.5" r="2" fill="{c}"/>',
    "eye": '<path d="M4.5 14 C7.5 9, 20.5 9, 23.5 14 C20.5 19, 7.5 19, 4.5 14 Z" fill="none" stroke="{c}" stroke-width="1.8"/><circle cx="14" cy="14" r="3" fill="{c}"/>',
    "compass": '<circle cx="14" cy="14" r="8.5" fill="none" stroke="{c}" stroke-width="1.8"/><polygon points="14,8.5 16.5,14 14,19.5 11.5,14" fill="{c}" opacity="0.3" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>',
    "chart": '<line x1="6" y1="21.5" x2="22" y2="21.5" stroke="{c}" stroke-width="1.6"/><rect x="7.5" y="14" width="3.5" height="7.5" rx="0.8" fill="{c}" opacity="0.45"/><rect x="12.5" y="9.5" width="3.5" height="12" rx="0.8" fill="{c}" opacity="0.72"/><rect x="17.5" y="6.5" width="3.5" height="15" rx="0.8" fill="{c}"/>',
    "bolt": '<polygon points="15.5,4.5 7,15.5 13.5,15.5 12,23.5 21,12.5 14.5,12.5" fill="{c}" opacity="0.22" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>',
    "lock": '<rect x="7" y="12.5" width="14" height="9.5" rx="2" fill="{c}" opacity="0.2" stroke="{c}" stroke-width="1.7"/><path d="M10 12.5 V9.5 C10 7.2 11.8 5.5 14 5.5 C16.2 5.5 18 7.2 18 9.5 V12.5" fill="none" stroke="{c}" stroke-width="1.7"/>',
    "dual": '<rect x="5" y="7" width="7" height="14" rx="2.5" fill="none" stroke="{c}" stroke-width="1.7"/><rect x="16" y="7" width="7" height="14" rx="2.5" fill="{c}" opacity="0.24" stroke="{c}" stroke-width="1.7"/><line x1="12" y1="14" x2="16" y2="14" stroke="{c}" stroke-width="1.7"/>',
    "gear": '<circle cx="14" cy="14" r="4" fill="none" stroke="{c}" stroke-width="1.8"/><circle cx="14" cy="14" r="7.5" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="3.2 2.7"/>',
    "rocket": '<path d="M14 4.5 C17.5 7.5, 19.5 12, 19.5 16.5 L14 20.5 L8.5 16.5 C8.5 12, 10.5 7.5, 14 4.5 Z" fill="{c}" opacity="0.2" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/><circle cx="14" cy="12" r="2" fill="{c}"/>',
    "check": '<circle cx="14" cy="14" r="8" fill="{c}" opacity="0.16" stroke="{c}" stroke-width="1.8"/><path d="M10 14 L12.8 16.8 L18.2 11.2" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "warn": '<polygon points="14,5.5 23,21.5 5,21.5" fill="{c}" opacity="0.18" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><line x1="14" y1="11" x2="14" y2="16" stroke="{c}" stroke-width="2" stroke-linecap="round"/><circle cx="14" cy="18.8" r="1.2" fill="{c}"/>',
    "cross": '<circle cx="14" cy="14" r="8" fill="{c}" opacity="0.16" stroke="{c}" stroke-width="1.8"/><path d="M10.5 10.5 L17.5 17.5 M17.5 10.5 L10.5 17.5" stroke="{c}" stroke-width="2" stroke-linecap="round"/>',
    "search": '<circle cx="12.5" cy="12.5" r="6" fill="none" stroke="{c}" stroke-width="1.9"/><line x1="17" y1="17" x2="22" y2="22" stroke="{c}" stroke-width="2" stroke-linecap="round"/>',
    "wave": '<path d="M4 14 Q7 7, 10 14 T16 14 T22 14" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"/>',
    "puzzle": '<rect x="6" y="6" width="7" height="7" rx="1.4" fill="none" stroke="{c}" stroke-width="1.7"/><rect x="15" y="6" width="7" height="7" rx="1.4" fill="{c}" opacity="0.35" stroke="{c}" stroke-width="1.7"/><rect x="6" y="15" width="7" height="7" rx="1.4" fill="{c}" opacity="0.35" stroke="{c}" stroke-width="1.7"/><rect x="15" y="15" width="7" height="7" rx="1.4" fill="none" stroke="{c}" stroke-width="1.7"/>',
}


def icon(name: str, x: float, y: float, color: str, size: int = 28) -> str:
    inner = _ICON_PATHS.get(name, _ICON_PATHS["cube"]).format(c=color)
    s = size / 28.0
    return (
        f'<g transform="translate({x},{y}) scale({s:.3f})">'
        f'<rect x="0" y="0" width="28" height="28" rx="7" fill="{color}" fill-opacity="0.11"/>'
        f'{inner}</g>'
    )


def panel(x: float, y: float, w: float, h: float, title: str, color: str, fill: str = C_BG, dashed: bool = False) -> str:
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    pw = max(140, min(w - 40, len(title) * 12 + 44))
    px = x + 22
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="15" fill="{fill}" stroke="{color}" stroke-width="1.4"{dash}/>'
        f'<rect x="{px}" y="{y - 14}" width="{pw}" height="28" rx="14" fill="{color}" filter="url(#shadow-sm)"/>'
        f'<text x="{px + pw/2:.1f}" y="{y + 5}" text-anchor="middle" font-family={FONT_MIXED} font-size="12.5" font-weight="700" fill="{C_WHITE}">{esc(title)}</text>'
    )


def card(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    lines: list,
    color: str = C_BLUE,
    icon_name: str = None,
    fill: str = C_WHITE,
    top_bar: bool = True,
    title_size: float = 14.5,
    line_size: float = 11.8,
) -> str:
    bar = f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="{color}"/>' if top_bar else ""
    tx = x + 16
    ty = y + (32 if top_bar else 28)
    ic = ""
    if icon_name:
        ic = icon(icon_name, x + 14, y + (16 if top_bar else 12), color, 26)
        tx = x + 48
    out = [
        f'<g filter="url(#shadow-sm)">',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{color}" stroke-opacity="0.7" stroke-width="1.3"/>',
        bar,
        ic,
        f'<text x="{tx}" y="{ty}" font-family={FONT_MIXED} font-size="{title_size}" font-weight="700" fill="{color}">{esc(title)}</text>',
    ]
    ly = y + (58 if top_bar else 52)
    step = max(17, min(22, (h - (66 if top_bar else 60)) / max(1, len(lines))))
    for ln in lines:
        if isinstance(ln, tuple):
            ltxt, lcol, lwt = ln
            out.append(f'<text x="{x + 16}" y="{ly:.1f}" font-family={FONT_MIXED} font-size="{line_size}" font-weight="{lwt}" fill="{lcol}">{esc(ltxt)}</text>')
        else:
            out.append(f'<text x="{x + 16}" y="{ly:.1f}" font-family={FONT_MIXED} font-size="{line_size}" fill="{C_TEXT}">{esc(ln)}</text>')
        ly += step
    out.append("</g>")
    return "\n".join(out)


def badge_num(cx: float, cy: float, txt: str, color: str, r: float = 14) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
        f'<text x="{cx}" y="{cy + 4.5}" text-anchor="middle" font-family={FONT_SANS} font-size="12" font-weight="700" fill="{C_WHITE}">{esc(txt)}</text>'
    )


def arrow(x1: float, y1: float, x2: float, y2: float, color: str = C_BLUE, width: float = 2.4, dashed: bool = False, label: str = None, label_dy: float = -8) -> str:
    mid = ARROW_ID.get(color, "arrow-blue")
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    res = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dash} marker-end="url(#{mid})"/>'
    if label:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2 + label_dy
        res += f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" font-family={FONT_MIXED} font-size="11" font-weight="700" fill="{color}">{esc(label)}</text>'
    return res


def poly_arrow(d: str, color: str = C_BLUE, width: float = 2.4, dashed: bool = False) -> str:
    mid = ARROW_ID.get(color, "arrow-blue")
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash} marker-end="url(#{mid})"/>'


def pill(x: float, y: float, w: float, h: float, text: str, color: str, fill: str = None, text_color: str = None, font_size: float = 11.5) -> str:
    fl = fill if fill else COLOR_LT.get(color, C_BG)
    tc = text_color if text_color else color
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2:.1f}" fill="{fl}" stroke="{color}" stroke-width="1"/>'
        f'<text x="{x + w/2:.1f}" y="{y + h/2 + 4:.1f}" text-anchor="middle" font-family={FONT_MIXED} font-size="{font_size}" font-weight="700" fill="{tc}">{esc(text)}</text>'
    )
