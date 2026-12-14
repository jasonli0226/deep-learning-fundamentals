"""Build the diagram-design HTML sources for Lesson 01.

Runtime: Python 3.10+ (standard library only).
Usage:   python visuals/build_visuals.py      (from the topic folder)
Output:  visuals/<slug>.html, one self-contained diagram per file.

Each file follows the diagram-design skill (skills/diagram-design/SKILL.md):
project skin from references/style-guide.md, system fonts, accessible SVG
(title/desc), arrows drawn before nodes, orthogonal connectors, masked
labels, 4px grid. Sizes use the presentation type ramp on a narrow
(<= 640px) viewBox so the exported SVG stays readable on a phone.
After building, run the skill's self_check.py and verify_geometry.py,
then export each file to images/<slug>.svg with export_svg.py.
"""
from __future__ import annotations

import html
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent

# Project skin (skills/diagram-design/references/style-guide.md, light).
PAPER, PAPER2, INK, MUTED, SOFT = "#f7f9fc", "#eef2f8", "#172033", "#536078", "#5a6680"
RULE_SOLID, ACCENT, ACCENT_TINT = "#c5cfdd", "#2457a6", "rgba(36,87,166,0.08)"
SANS = "'Geist', system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"
SERIF = "'Instrument Serif', 'Noto Serif', serif"

# Phone-readable ramp for a 480-wide viewBox scaled to a 360px column (x0.75):
# sans >= 11px on screen (>= 15 here), monospace >= 13px on screen (>= 18 here).
NAME, SUB, TAG, LABEL = 20, 18, 18, 18


def esc(text: str) -> str:
    return html.escape(text, quote=True)


class Diagram:
    def __init__(self, slug: str, title: str, desc: str, width: int, height: int, eyebrow: str):
        self.slug, self.title, self.desc = slug, title, desc
        self.width, self.height, self.eyebrow = width, height, eyebrow
        self.arrows: list[str] = []
        self.nodes: list[str] = []

    # --- connectors (drawn first) -------------------------------------------
    def path(self, d: str, focal: bool = False, dashed: bool = False) -> None:
        color = ACCENT if focal else MUTED
        marker = "arrow-accent" if focal else "arrow"
        dash = ' stroke-dasharray="5,4"' if dashed else ""
        self.arrows.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5"{dash} marker-end="url(#{marker})"/>')

    def label(self, x: int, y: int, text: str, anchor: str = "start") -> None:
        """Masked arrow label; (x, y) is the mask's top-left (or centre-top when anchor='middle')."""
        w = int(len(text) * LABEL * 0.62 + 12 + 3) // 4 * 4
        h = 16
        left = x - w // 2 if anchor == "middle" else x
        self.arrows.append(
            f'<rect x="{left}" y="{y}" width="{w}" height="{h}" rx="2" fill="{PAPER}"/>'
            f'<text x="{left + w // 2}" y="{y + 12}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" '
            f'text-anchor="middle" letter-spacing="0.06em">{esc(text)}</text>')

    # --- nodes ----------------------------------------------------------------
    def node(self, x: int, y: int, w: int, h: int, name: str, sub: str = "", tag: str = "",
             focal: bool = False, rx: int = 6) -> None:
        stroke = ACCENT if focal else INK
        fill = ACCENT_TINT if focal else "#ffffff"
        parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{PAPER}"/>',
                 f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{1.5 if focal else 1}"/>']
        cx = x + w // 2
        if tag:
            tw = int(len(tag) * TAG * 0.62 + 10 + 3) // 4 * 4
            parts.append(f'<rect x="{x + 8}" y="{y + 8}" width="{tw}" height="16" rx="2" fill="none" stroke="{stroke}" stroke-opacity="0.4" stroke-width="0.8"/>'
                         f'<text x="{x + 8 + tw // 2}" y="{y + 19}" fill="{stroke}" fill-opacity="0.85" font-size="{TAG}" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{esc(tag)}</text>')
        name_y = y + h // 2 + (6 if not sub else -4) + (6 if tag else 0)
        parts.append(f'<text x="{cx}" y="{name_y}" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">{esc(name)}</text>')
        if sub:
            parts.append(f'<text x="{cx}" y="{name_y + 24}" fill="{MUTED}" font-size="{SUB}" font-family="{MONO}" text-anchor="middle">{esc(sub)}</text>')
        self.nodes.append("".join(parts))

    def raw(self, svg: str, layer: str = "nodes") -> None:
        (self.nodes if layer == "nodes" else self.arrows).append(svg)

    # --- output ---------------------------------------------------------------
    def write(self) -> Path:
        s = self.slug
        svg = (f'<svg viewBox="0 0 {self.width} {self.height}" xmlns="http://www.w3.org/2000/svg" role="img" '
               f'aria-labelledby="{s}-title {s}-desc">'
               f'<title id="{s}-title">{esc(self.title)}</title><desc id="{s}-desc">{esc(self.desc)}</desc>'
               '<defs>'
               f'<marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>'
               f'<marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACCENT}"/></marker>'
               '</defs>'
               f'<rect width="100%" height="100%" fill="{PAPER}"/>'
               + "".join(self.arrows) + "".join(self.nodes) + "</svg>")
        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(self.title)}</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{ --color-paper: {PAPER}; --color-ink: {INK}; --color-muted: {MUTED}; --color-accent: {ACCENT};
            --font-sans: {SANS}; --font-serif: {SERIF}; --font-mono: {MONO}; }}
    body {{ font-family: var(--font-sans); background: var(--color-paper); color: var(--color-ink);
           min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 3rem 2rem; }}
    .frame {{ max-width: {self.width + 64}px; width: 100%; }}
    .diagram-container {{ width: 100%; overflow-x: auto; }}
    .eyebrow {{ font-family: var(--font-mono); font-size: 0.66rem; font-weight: 500; letter-spacing: 0.18em;
               text-transform: uppercase; color: var(--color-muted); margin-bottom: 0.5rem; }}
    h1 {{ font-family: var(--font-serif); font-size: 1.75rem; font-weight: 400; line-height: 1.15; margin-bottom: 1.5rem; }}
    svg {{ width: 100%; min-width: {self.width}px; display: block; }}
    @media print {{ .diagram-container {{ overflow-x: visible; }} svg {{ min-width: 0; }} }}
  </style>
</head>
<body>
  <div class="frame">
    <p class="eyebrow">{esc(self.eyebrow)} · Diagram Design</p>
    <h1>{esc(self.title)}</h1>
    <div class="diagram-container">
      {svg}
    </div>
  </div>
</body>
</html>
"""
        path = OUT / f"{s}.html"
        path.write_text(page, encoding="utf-8")
        return path


# --------------------------------------------------------------------------
# Curve geometry shared by the derivative diagram. f(w) = 3w^2 is drawn over
# w in [0, 4]; the plot box is x 56..456 (400 px), y 48..368 (320 px).
# The quadratic maps w=0 -> bottom-left, w=4 -> top-right, so screen y runs
# opposite to f: y_screen = y_base - f(w) * scale.
# --------------------------------------------------------------------------
_PLOT_L, _PLOT_R, _PLOT_T, _PLOT_B = 56, 456, 48, 368
_FMAX = 3.0 * 4.0 ** 2  # 48; f over [0,4] spans 0..48


def _fx(w: float) -> float:
    return _PLOT_L + w / 4.0 * (_PLOT_R - _PLOT_L)


def _fy(fv: float) -> float:
    return _PLOT_B - fv / _FMAX * (_PLOT_B - _PLOT_T)


def _curve_path() -> str:
    pts = []
    for i in range(0, 81):
        w = i * 4.0 / 80
        pts.append(f"{'M' if i == 0 else 'L'}{_fx(w):.2f},{_fy(3.0 * w * w):.2f}")
    return "".join(pts)


def _tangent_path(w0: float, length: float) -> str:
    """Tangent segment through (w0, f(w0)) with slope 6*w0, ±length px along the line.

    px slope = (data slope) * (y px per data unit) / (x px per data unit).
    """
    slope_data = 6.0 * w0                     # f'(w) for f(w)=3w^2, data units
    y_px = (_PLOT_B - _PLOT_T) / _FMAX        # 320/48 px per data-y
    x_px = (_PLOT_R - _PLOT_L) / 4.0          # 400/4 px per data-w
    m_px = slope_data * y_px / x_px           # px per px
    x0, y0 = _fx(w0), _fy(3.0 * w0 * w0)
    dx = length / math.sqrt(1 + m_px ** 2)
    dy = m_px * dx
    return f"M{x0 - dx:.2f},{y0 + dy:.2f} L{x0 + dx:.2f},{y0 - dy:.2f}"


def derivative_slope() -> Diagram:
    d = Diagram("l01-derivative-slope", "The derivative: how fast, right now",
                "The curve is f of w equals 3 w squared. Two shrinking secant steps through w = 1.5 approach the tangent, whose slope 6 w = 9 is the derivative; smaller steps hug the curve more closely.",
                480, 448, "Line chart")
    d.raw(f'<path d="{_curve_path()}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # Axes.
    d.raw(f'<path d="M{_PLOT_L},{_PLOT_T} L{_PLOT_L},{_PLOT_B} L{_PLOT_R},{_PLOT_B}" fill="none" stroke="{RULE_SOLID}" stroke-width="1"/>')
    for wv, lab in ((0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4")):
        d.raw(f'<text x="{_fx(wv)}" y="{_PLOT_B + 22}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="middle">{lab}</text>')
    for fv, lab in ((0, "0"), (24, "24"), (48, "48")):
        d.raw(f'<text x="{_PLOT_L - 10}" y="{_fy(fv) + 6}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">{lab}</text>')
    d.raw(f'<text x="{_PLOT_R}" y="{_PLOT_B + 44}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end" letter-spacing="0.06em">w →</text>')
    d.raw(f'<text x="{_PLOT_L - 10}" y="{_PLOT_T - 12}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start" letter-spacing="0.06em">f(w)</text>')

    # Secant steps through w = 1.5: h = 0.5 then h = 0.1 (see code/l01_derivative.py).
    for h in (0.5, 0.1):
        w0, w1 = 1.5, 1.5 + h
        x0, y0 = _fx(w0), _fy(3.0 * w0 * w0)
        x1, y1 = _fx(w1), _fy(3.0 * w1 * w1)
        d.raw(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5,4"/>')
        d.raw(f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="4" fill="{PAPER}" stroke="{MUTED}" stroke-width="1.5"/>')
    # Tangent (the limit) and the point.
    d.raw(f'<path d="{_tangent_path(1.5, 150)}" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    x0, y0 = _fx(1.5), _fy(3.0 * 1.5 ** 2)
    d.raw(f'<circle cx="{x0:.2f}" cy="{y0:.2f}" r="5" fill="{ACCENT}"/>')
    d.label(x0 + 14, y0 + 16, "w = 1.5 · slope 9")
    d.label(_fx(1.6) + 6, _fy(3.0 * 1.6 ** 2) - 18, "h = 0.5 then 0.1")
    d.label(_fx(3.1) - 6, _fy(3.0 * 3.1 ** 2) - 22, "tangent: the limit", "middle")
    return d


def chain_rule_steps() -> Diagram:
    d = Diagram("l01-chain-rule-steps", "The chain rule on a two-step pipeline",
                "A nudge to w moves u = 3 w by 3 per unit, and u moves the output by about 0.000494 per unit at u = 4.5; multiplying the two slopes gives the output's slope 0.001481.",
                480, 464, "Data flow")
    # Three nodes in a column; side annotations carry the local slopes.
    x, w, h, cx = 36, 408, 72, 240
    ys = [32, 160, 288]
    d.path(f"M{cx},{ys[0] + h} L{cx},{ys[1] - 2}")
    d.path(f"M{cx},{ys[1] + h} L{cx},{ys[2] - 2}", focal=True)
    d.label(cx + 14, (ys[0] + h + ys[1]) // 2 - 8, "slope ×3")
    d.label(cx + 14, (ys[1] + h + ys[2]) // 2 - 8, "slope ≈ 0.000494")
    d.node(x, ys[0], w, h, "nudge w by 0.1", "the input you control")
    d.node(x, ys[1], w, h, "u = 3w = 4.5", "inner step: u moves 0.3")
    d.node(x, ys[2], w, h, "tanh(u) ≈ 0.9998", "outer step: output moves ≈ 0.000148", focal=True)
    # Result strip at the bottom.
    ry = ys[2] + h + 28
    d.node(x, ry, w, 60, "output slope ≈ 0.001481", "3 × 0.000494 = the chain rule", focal=True)
    d.path(f"M{cx},{ys[2] + h} L{cx},{ry - 2}")
    return d


def main() -> None:
    for build in (derivative_slope, chain_rule_steps):
        print("wrote", build().write().name)


if __name__ == "__main__":
    main()
