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
        """Masked arrow label; (x, y) is the mask's top-left (centre-top for 'middle', top-right for 'end')."""
        w = int(len(text) * LABEL * 0.62 + 12 + 3) // 4 * 4
        h = 16
        left = x - w // 2 if anchor == "middle" else x - w if anchor == "end" else x
        self.arrows.append(
            f'<rect x="{left}" y="{y}" width="{w}" height="{h}" rx="2" fill="{PAPER}"/>'
            f'<text x="{left + w // 2}" y="{y + 12}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" '
            f'text-anchor="middle" letter-spacing="0.06em">{esc(text)}</text>')

    # --- nodes ----------------------------------------------------------------
    # 0.62 em/char underestimate; 0.72 is a safer ceiling for Geist/Geist Mono
    # at these sizes (measured against rendered SVG overflow).
    CHAR_W = {"NAME": 0.72, "SUB": 0.66, "TAG": 0.66}

    def _fit(self, text: str, size: float, max_w: float, factor: float) -> tuple[str, float]:
        """Shrink font-size until text fits max_w (floor 14px); returns (text, size)."""
        while len(text) * size * factor > max_w and size > 14:
            size -= 0.5
        return text, round(size, 1)

    def node(self, x: int, y: int, w: int, h: int, name: str, sub: str = "", tag: str = "",
             focal: bool = False, rx: int = 6) -> None:
        stroke = ACCENT if focal else INK
        fill = ACCENT_TINT if focal else "#ffffff"
        parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{PAPER}"/>',
                 f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{1.5 if focal else 1}"/>']
        cx = x + w // 2
        avail = w - 16  # 8px padding each side
        name, name_size = self._fit(name, NAME, avail, self.CHAR_W["NAME"])
        sub, sub_size = self._fit(sub, SUB, avail, self.CHAR_W["SUB"])
        if tag:
            tag, tag_size = self._fit(tag, TAG, avail, self.CHAR_W["TAG"])
            tw = int(len(tag) * tag_size * self.CHAR_W["TAG"] + 12 + 3) // 4 * 4
            # Solid tinted pill, full-opacity text: the pill carries the diagram's
            # thesis word, so it must be the loudest small element (review D).
            parts.append(f'<rect x="{x + 8}" y="{y + 7}" width="{tw}" height="18" rx="3" fill="rgba(36,87,166,0.12)"/>'
                         f'<text x="{x + 8 + tw // 2}" y="{y + 20.5}" fill="{ACCENT}" font-size="{tag_size}" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{esc(tag)}</text>')
        name_y = y + h // 2 + (6 if not sub else -4) + (6 if tag else 0)
        parts.append(f'<text x="{cx}" y="{name_y}" fill="{INK}" font-size="{name_size}" font-weight="600" font-family="{SANS}" text-anchor="middle">{esc(name)}</text>')
        if sub:
            parts.append(f'<text x="{cx}" y="{name_y + 24}" fill="{MUTED}" font-size="{sub_size}" font-family="{MONO}" text-anchor="middle">{esc(sub)}</text>')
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
    d = Diagram("l02-derivative-slope", "The derivative: how fast, right now",
                "The curve is f of w equals 3 w squared. Two shrinking secant steps through w = 1.5 approach the tangent, whose slope 6 w = 9 is the derivative; smaller steps hug the curve more closely.",
                480, 464, "Line chart")
    d.raw(f'<path d="{_curve_path()}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # Axes.
    d.raw(f'<path d="M{_PLOT_L},{_PLOT_T} L{_PLOT_L},{_PLOT_B} L{_PLOT_R},{_PLOT_B}" fill="none" stroke="{RULE_SOLID}" stroke-width="1"/>')
    for wv, lab in ((0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4")):
        d.raw(f'<text x="{_fx(wv)}" y="{_PLOT_B + 22}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="middle">{lab}</text>')
    for fv, lab in ((0, "0"), (24, "24"), (48, "48")):
        d.raw(f'<text x="{_PLOT_L - 10}" y="{_fy(fv) + 6}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">{lab}</text>')
    d.raw(f'<text x="{_PLOT_R}" y="{_PLOT_B + 44}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end" letter-spacing="0.06em">w →</text>')
    d.raw(f'<text x="{_PLOT_L - 10}" y="{_PLOT_T - 12}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start" letter-spacing="0.06em">f(w)</text>')

    # Secant steps through w = 1.5: h = 0.5 then h = 0.1 (see code/l02_derivative.py).
    for h in (0.5, 0.1):
        w0, w1 = 1.5, 1.5 + h
        x0, y0 = _fx(w0), _fy(3.0 * w0 * w0)
        x1, y1 = _fx(w1), _fy(3.0 * w1 * w1)
        d.raw(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5,4"/>')
        d.raw(f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="4" fill="{PAPER}" stroke="{MUTED}" stroke-width="1.5"/>')
    # Tangent (the limit) and the point.
    # 110px each way keeps the tangent's lower end above the w axis.
    d.raw(f'<path d="{_tangent_path(1.5, 110)}" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    x0, y0 = _fx(1.5), _fy(3.0 * 1.5 ** 2)
    d.raw(f'<circle cx="{x0:.2f}" cy="{y0:.2f}" r="5" fill="{ACCENT}"/>')
    # Legend in the empty upper-left of the plot (the curve stays low there), so
    # no label sits on the curve, the secants, or the tangent.
    lx, ly = _PLOT_L + 20, _PLOT_T + 24
    legend = (
        (f'<circle cx="{lx + 12}" cy="{ly - 6}" r="5" fill="{ACCENT}"/>', ACCENT, "w = 1.5, slope 9"),
        (f'<path d="M{lx},{ly + 28 - 6} L{lx + 24},{ly + 28 - 6}" stroke="{ACCENT}" stroke-width="2"/>', ACCENT, "tangent: the limit"),
        (f'<path d="M{lx},{ly + 56 - 6} L{lx + 24},{ly + 56 - 6}" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5,4"/>', MUTED, "secants: h = 0.5, 0.1"),
    )
    for k, (swatch, color, text) in enumerate(legend):
        d.raw(swatch)
        d.raw(f'<text x="{lx + 34}" y="{ly + 28 * k}" fill="{color}" font-size="{LABEL}" font-family="{MONO}">{esc(text)}</text>')
    return d


def chain_rule_steps() -> Diagram:
    d = Diagram("l02-chain-rule-steps", "The chain rule on a two-step pipeline",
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


# --------------------------------------------------------------------------
# Lesson 01 diagrams.
# --------------------------------------------------------------------------

def features_shift() -> Diagram:
    """The lesson's centerpiece: the same spam task built the traditional way
    and the deep-learning way, side by side. Vertical two-column layout so the
    480px phone viewBox stays readable."""
    d = Diagram("l01-features-shift", "Who designs the features?",
                "Left column, the traditional recipe: a human hand-designs features, a simple model learns only the weights. Right column, the deep-learning recipe: stacked layers take the raw data and learn both the features and the final decision. The boundary between hand-designed work and learned work moves leftward.",
                480, 724, "Comparison")
    col_w, col_h, step = 200, 84, 124    # 84px rows leave room for a tag pill above the title
    x1, x2 = 24, 256
    rows = [108 + k * step for k in range(4)]
    for x, title, line1, line2 in ((x1, "Traditional ML", "a human designs", "the features"),
                                   (x2, "Deep learning", "the network learns", "the features")):
        d.raw(f'<text x="{x + col_w // 2}" y="40" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">{title}</text>')
        d.raw(f'<text x="{x + col_w // 2}" y="64" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">{line1}</text>')
        d.raw(f'<text x="{x + col_w // 2}" y="86" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">{line2}</text>')
    # ---- Left: traditional ML ----
    d.node(x1, rows[0], col_w, col_h, "raw data", "email text, pixels")
    d.node(x1, rows[1], col_w, col_h, "hand-crafted features", "designed by experts", tag="human")
    d.node(x1, rows[2], col_w, col_h, "simple model", "learns the weights")
    d.node(x1, rows[3], col_w, col_h, "decision", "spam / not spam")
    # ---- Right: deep learning ----
    d.node(x2, rows[0], col_w, col_h, "raw data", "email text, pixels")
    d.node(x2, rows[1], col_w, col_h, "learned layer 1", "e.g. edges, word pairs", tag="learned", focal=True)
    d.node(x2, rows[2], col_w, col_h, "learned layer 2", "e.g. parts, phrases", tag="learned", focal=True)
    d.node(x2, rows[3], col_w, col_h, "decision", "no feature design step", focal=True)
    for y0, y1 in zip(rows, rows[1:]):
        d.path(f"M{x1 + col_w // 2},{y0 + col_h} L{x1 + col_w // 2},{y1 - 2}")
        d.path(f"M{x2 + col_w // 2},{y0 + col_h} L{x2 + col_w // 2},{y1 - 2}", focal=True)
    # ---- Bottom strip: the shift, three lines; the payoff line is dark and semibold.
    ry = rows[3] + col_h + 28
    d.raw(f'<rect x="24" y="{ry}" width="432" height="104" rx="6" fill="{ACCENT_TINT}" stroke="{ACCENT}" stroke-width="1.5"/>')
    d.raw(f'<text x="240" y="{ry + 32}" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">the shift: hand-crafted → learned</text>')
    d.raw(f'<text x="240" y="{ry + 60}" fill="{MUTED}" font-size="{SUB}" font-family="{MONO}" text-anchor="middle">every upstream step</text>')
    d.raw(f'<text x="240" y="{ry + 86}" fill="{MUTED}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">becomes learnable, given enough data</text>')
    return d


def when_dl() -> Diagram:
    """Rule-of-thumb strip: data size × data type, annotated as heuristic."""
    d = Diagram("l01-when-dl", "When deep learning is (and is not) the right tool",
                "A rule of thumb, not a law: with small tabular data, classical methods like gradient-boosted trees often win; with large data or raw perceptual inputs such as images, audio, and text, deep learning dominates.",
                480, 412, "Quadrant")
    # Two-column strip instead of a full quadrant: clearer at phone width.
    # Both bands use identical typography (review B2): pill chip + 20px title
    # + 18px subtitle, chips centered per the features-shift pill grammar (B3).
    x, w, h = 24, 432, 108
    d.node(x, 40, w, h, "small, structured (tabular) data",
           "rows of counts, prices, readings — often < ~10k",
           tag="classical ML often wins")
    d.raw(f'<text x="{x + 12}" y="166" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}">gradient-boosted trees, logistic regression,</text>')
    d.raw(f'<text x="{x + 12}" y="188" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}">random forests — faster, cheaper,</text>')
    d.raw(f'<text x="{x + 12}" y="210" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}">interpretable, hard to beat here.</text>')
    d.node(x, 232, w, h, "large or raw perceptual data",
           "images, audio, video, free text — millions",
           tag="deep learning dominates", focal=True)
    d.raw(f'<text x="{x + 12}" y="362" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}">nobody can hand-write the features —</text>')
    d.raw(f'<text x="{x + 12}" y="384" fill="{SOFT}" font-size="{SUB}" font-family="{SANS}">which pixels make "a cat"? Learned wins.</text>')
    return d


def _neuron_flow(d: Diagram, inputs: list[tuple[str, str, str]], act: str, out_name: str, out_sub: str) -> None:
    """Inputs (and the bias) on the left, each with its own nested L-route into a
    separate port on the top edge of the sum box, so no two arrows share a stretch.
    Each arrow carries its weight as a masked label just after it leaves its box."""
    x, w, h, gap = 24, 208, 60, 20
    sx, sw, sy = 264, 192, 380            # sum box: below every input row
    ports = [sx + 16 + 32 * k for k in range(len(inputs))][::-1]  # top input -> farthest port
    for k, (name, sub, weight) in enumerate(inputs):
        y0 = 24 + k * (h + gap)
        ymid = y0 + h // 2
        d.path(f"M{x + w},{ymid} L{ports[k]},{ymid} L{ports[k]},{sy - 2}")
        d.label(x + w + 10, ymid - 24, weight)
        d.node(x, y0, w, h, name, sub)
    d.node(sx, sy, sw, h, "z = +1.40", "w·x + b", focal=True)
    oy = sy + h + 56
    cx = sx + sw // 2
    d.path(f"M{cx},{sy + h} L{cx},{oy - 2}", focal=True)
    d.label(cx - 14, sy + h + 20, act, "end")
    d.node(sx, oy, sw, h, out_name, out_sub, focal=True)


def neuron_anatomy() -> Diagram:
    d = Diagram("l03-neuron-anatomy", "One neuron: weighted sum, bias, activation",
                "Three weighted inputs and a bias are added into a score z = 1.40, which the activation tanh turns into the output 0.885; each input arrow is labelled with its weight.",
                480, 576, "Data flow")
    _neuron_flow(d, [("x1 = 3.0", "suspicious words", "×0.5"), ("x2 = 2.0", "length / 100", "×0.3"),
                     ("x3 = 1.0", "unknown sender", "×0.8"), ("b = −1.5", "bias", "+")],
                 "tanh", "out = 0.885", "a confidence")
    return d


def perceptron_anatomy() -> Diagram:
    """Same layout as neuron_anatomy(); the only visible difference is the
    final box: a hard threshold producing a verdict, not a smooth activation
    producing a confidence. Keeps Lesson 02's hard→smooth contrast visual."""
    d = Diagram("l03-perceptron-anatomy", "The perceptron: weighted sum, bias, hard threshold",
                "Three weighted inputs and a bias are added into a score z = 1.40, which the hard threshold turns into the verdict 1 (spam); the layout matches the modern-neuron diagram except the final box, which is a step instead of tanh.",
                480, 576, "Data flow")
    _neuron_flow(d, [("x1 = 3.0", "suspicious words", "×0.5"), ("x2 = 2.0", "email length", "×0.3"),
                     ("x3 = 1.0", "unknown sender", "×0.8"), ("b = −1.5", "bias", "+")],
                 "step", "out = 1", "a verdict: spam")
    return d


def hard_vs_smooth() -> Diagram:
    d = Diagram("l03-hard-vs-smooth", "Why the switch must be smooth to learn",
                "Side by side: the hard step function is flat except for one cliff, so nudging a weight either changes nothing or everything; tanh rises smoothly, so every nudge has a proportional, learnable effect.",
                480, 460, "Line chart")
    # Two panels sharing one canvas: left = step, right = tanh. z in [-3, 3].
    panel_w, gap = 176, 48
    top, bot = 72, 344          # plot y-range (maps output 1..0 for step, 1..-1 for tanh)
    p1x, p2x = 32, 32 + panel_w + gap
    zmax = 3.0

    def zx(p, z):
        return p + (z + zmax) / (2 * zmax) * panel_w

    def step_y(v):  # v in {0,1}
        return bot if v == 0 else top

    def tanh_y(v):  # v in [-1,1]
        return (top + bot) / 2 - v / 2 * (bot - top)

    # Panels: axes.
    for p in (p1x, p2x):
        d.raw(f'<path d="M{p},{top - 24} L{p},{bot} L{p + panel_w},{bot}" fill="none" stroke="{RULE_SOLID}" stroke-width="1"/>')
        d.raw(f'<text x="{p + panel_w / 2:.0f}" y="{bot + 26}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="middle">z</text>')
        d.raw(f'<text x="{p + 8}" y="{top - 8}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start" letter-spacing="0.06em">out</text>')
    # Left: step function — flat 0, cliff at z=0, flat 1.
    d.raw(f'<path d="M{zx(p1x, -zmax):.1f},{step_y(0)} L{zx(p1x, 0):.1f},{step_y(0)} '
          f'L{zx(p1x, 0):.1f},{step_y(1)} L{zx(p1x, zmax):.1f},{step_y(1)}" '
          f'fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    # Right: tanh curve.
    pts = []
    for i in range(0, 121):
        z = -zmax + i * 2 * zmax / 120
        pts.append(f"{'M' if i == 0 else 'L'}{zx(p2x, z):.2f},{tanh_y(math.tanh(z)):.2f}")
    d.raw(f'<path d="{"".join(pts)}" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    # Panel titles and annotations.
    d.raw(f'<text x="{p1x + panel_w / 2:.0f}" y="{top - 38}" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">hard: step(z)</text>')
    d.raw(f'<text x="{p2x + panel_w / 2:.0f}" y="{top - 38}" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">smooth: tanh(z)</text>')
    # Annotations under the curves (short enough to stay inside the panels).
    d.raw(f'<text x="{p1x + panel_w / 2:.0f}" y="{bot + 52}" fill="{MUTED}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">flat, then a cliff</text>')
    d.raw(f'<text x="{p2x + panel_w / 2:.0f}" y="{bot + 52}" fill="{MUTED}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">a slope everywhere</text>')
    # Nudge illustration: a horizontal nudge of z from 1.4 to 2.0 (the worked
    # example), drawn just under each curve so the eye reads the output change.
    for p, fy in ((p1x, lambda z: step_y(1)), (p2x, lambda z: tanh_y(math.tanh(z)))):
        x0, x1 = zx(p, 1.4), zx(p, 2.0)
        y = fy(1.4) + 16
        d.raw(f'<path d="M{x0:.1f},{y:.1f} L{x1:.1f},{y:.1f}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="3,3" marker-end="url(#arrow)"/>')
    return d


def network_forward() -> Diagram:
    """Lesson 04, diagram (a): the 2-hidden-neuron network with the worked
    example's numbers flowing through it. Inputs on the left feed two hidden
    neurons; the hidden outputs feed the output neuron. Every arrow carries
    the value flowing along it, so the hand computation in the lesson can be
    checked against the picture."""
    d = Diagram("l04-network-forward",
                "A 2-hidden-neuron network, forward pass",
                "The two inputs feed hidden neurons h1 and h2, each a weighted sum plus bias passed through tanh; their outputs are combined by the output neuron into the prediction y = 1.09. Values shown are the lesson's worked example.",
                480, 396, "Data flow")
    ix, iw, ih = 24, 150, 60
    hx, hw, hh = 270, 186, 60
    y1, y2 = 32, 168
    # input nodes
    d.node(ix, y1, iw, ih, "x1 = 3.0", "suspicious words")
    d.node(ix, y2, iw, ih, "x2 = 2.0", "length / 100")
    # hidden neurons; input->hidden arrows drawn first. Full bipartite fan-in:
    # x1 feeds h1 and h2, x2 feeds h1 and h2. The two straight arrows carry the
    # same-row connections; the two cross connections run in their own vertical
    # lanes in the gap between the columns (x=240 for x2 up to h1, x=252 for x1
    # down to h2), so no two arrows share a stretch and none crosses a node.
    d.path(f"M{ix + iw},52 L266,52")                                    # x1 -> h1
    d.path(f"M{ix + iw},80 L252,80 L252,180 L266,180")                  # x1 -> h2
    d.path(f"M{ix + iw},184 L240,184 L240,84 L266,84")                  # x2 -> h1
    d.path(f"M{ix + iw},212 L266,212")                                  # x2 -> h2
    d.node(hx, y1, hw, ih, "h1 = tanh(1.00)", "z1 = 0.6x1 - 0.4x2", focal=True)
    d.node(hx, y2, hw, ih, "h2 = tanh(0.30)", "z2 = -0.3x1 + 0.5x2", focal=True)
    # weight tokens sit ON their arrows in the inter-column gap, two per row,
    # stacked with clear space between the masks.
    d.label(ix + iw + 16, 44, "x0.6")
    d.label(ix + iw + 16, 72, "x-0.3")
    d.label(ix + iw + 16, 176, "x-0.4")
    d.label(ix + iw + 16, 204, "x0.5")
    # hidden -> output: h1 exits its bottom edge, runs above h2, then down in a
    # lane just right of the hidden boxes; h2 drops straight down. The x1.0
    # token sits on h1's horizontal stretch, clear of every node.
    ox, ow, oh = hx, hw, ih
    oy = y2 + ih + 72
    rx = ox + hw + 6                     # jog lane, right of the hidden boxes
    d.path(f"M{ox + 48},{y1 + ih} L{ox + 48},132 L{rx},132 L{rx},{oy - 2}")
    d.path(f"M{ox + hw // 2},{y2 + ih} L{ox + hw // 2},{oy - 2}")
    d.label(390, 116, "x1.0", "middle")
    d.label(ox + hw // 2, 244, "x0.8", "middle")
    d.node(ox, oy, ow, oh, "y = +1.09", "1.0*h1 + 0.8*h2 + 0.1", focal=True)
    return d


def loss_compare() -> Diagram:
    """Lesson 04, diagram (b): the loss as one measuring number. Two models'
    predictions on the same two-email batch, side by side, with their MSE."""
    d = Diagram("l04-loss-compare",
                "The loss: one number for how wrong",
                "Two models predict spam confidence for two emails; model A's errors are small, model B's are large. The mean squared error turns each model's errors into one comparable number: 0.025 for A, 0.626 for B.",
                480, 376, "Comparison")
    # two columns of prediction rows: model A (focal, good) and model B (bad)
    colw, rowh, rowgap = 200, 64, 24
    ax, bx = 24, 256
    top = 56
    d.raw(f'<text x="{ax + colw // 2}" y="40" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">model A</text>')
    d.raw(f'<text x="{bx + colw // 2}" y="40" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">model B</text>')
    rows = [("email 1: said 1.09", "answer was 1.0", "error^2 = 0.0090"),
            ("email 2: said 0.20", "answer was 0.0", "error^2 = 0.0414")]
    for k, (title, sub1, sub2) in enumerate(rows):
        y = top + k * (rowh + rowgap)
        d.node(ax, y, colw, rowh, title, sub2)
        d.node(bx, y, colw, rowh, "said 3.10" if k == 0 else "said 0.90", sub2.replace("0.0090", "0.4421").replace("0.0414", "0.8100"))
    # totals
    ty = top + 2 * (rowh + rowgap) + 8
    d.node(ax, ty, colw, 72, "L = 0.025", "mean of 0.0090, 0.0414", focal=True)
    d.node(bx, ty, colw, 72, "L = 0.626", "mean of 0.4421, 0.8100")
    d.raw(f'<text x="240" y="{ty + 104}" fill="{MUTED}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">one number per model: lower means less wrong</text>')
    return d


# --------------------------------------------------------------------------
# Lesson 05 diagrams.
# --------------------------------------------------------------------------

def _gd_plot(wmax: float, lmax: float):
    """Plot-box mapping shared by the two Lesson 05 charts.

    Box: x 56..456 (400 px), y 48..368 (320 px), same as the Lesson 02 charts
    so the lessons' line charts read as one family. Returns (fx, fy)."""
    def fx(w: float) -> float:
        return 56 + w / wmax * 400.0
    def fy(v: float) -> float:
        return 368 - v / lmax * 320.0
    return fx, fy


def descent_curve() -> Diagram:
    """Lesson 05, diagram (a): the 1-D loss curve with the first four descent
    steps drawn ON the curve. Each step's arrow drops from the current point
    straight down to the next point on the curve (the horizontal component is
    the -eta*slope move), so 'step = -eta x slope' is visible, not stated."""
    d = Diagram("l05-descent-curve",
                "Gradient descent on one parameter",
                "The loss curve L of w equals w minus 3, squared. Starting at w = 0, each step moves left or right by learning rate times the slope, then drops onto the curve: four steps walk from L = 9 down toward the minimum at w = 3, and the steps shrink as the slope flattens.",
                480, 464, "Line chart")
    # Loss curve L(w) = (w-3)^2 drawn over w in [-0.4, 6.2]; L stays within
    # [0, 11.56], inside the LMAX = 12 axis (so the curve never leaves the box).
    WMAX, LMAX = 6.2, 12.0
    fx, fy = _gd_plot(WMAX, LMAX)
    pts = []
    n = 96
    for i in range(n + 1):
        w = -0.4 + (WMAX + 0.4) * i / n
        pts.append(f"{'M' if i == 0 else 'L'}{fx(w):.2f},{fy((w - 3) ** 2):.2f}")
    d.raw(f'<path d="{"".join(pts)}" fill="none" stroke="{INK}" stroke-width="2"/>')
    # Axes and ticks.
    d.raw(f'<path d="M56,48 L56,368 L456,368" fill="none" stroke="{RULE_SOLID}" stroke-width="1"/>')
    for wv, lab in ((0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5"), (6, "6")):
        d.raw(f'<text x="{fx(wv):.0f}" y="390" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="middle">{lab}</text>')
    for lv, lab in ((0, "0"), (6, "6"), (12, "12")):
        d.raw(f'<text x="46" y="{fy(lv) + 6:.0f}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">{lab}</text>')
    d.raw(f'<text x="456" y="412" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end" letter-spacing="0.06em">w (the parameter)</text>')
    d.raw(f'<text x="56" y="36" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start" letter-spacing="0.06em">L(w)</text>')
    # The minimum marker.
    d.raw(f'<circle cx="{fx(3.0):.1f}" cy="{fy(0.0):.0f}" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    d.raw(f'<text x="{fx(3.0) + 12:.0f}" y="{fy(0.0) - 14:.0f}" fill="{MUTED}" font-size="{SUB}" font-family="{SANS}" text-anchor="start">minimum: L = 0</text>')
    # First four descent steps from w=0, lr=0.1 (numbers = code/l04_gradient_descent.py).
    w = 0.0
    for k in range(4):
        w_next = w - 0.1 * (2 * (w - 3.0))
        x0, y0 = fx(w), fy((w - 3) ** 2)
        x1, y1 = fx(w_next), fy((w_next - 3) ** 2)
        # Horizontal move (-eta x slope) then the drop onto the curve.
        d.raw(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y0:.2f}" fill="none" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="4,3"/>')
        d.raw(f'<path d="M{x1:.2f},{y0:.2f} L{x1:.2f},{y1 + 4:.2f}" fill="none" stroke="{ACCENT}" stroke-width="1.5" marker-end="url(#arrow-accent)"/>')
        d.raw(f'<circle cx="{x0:.2f}" cy="{y0:.2f}" r="4.5" fill="{ACCENT}"/>')
        if k == 0:
            d.label(int(x0 + (x1 - x0) / 2) + 6, int(y0) - 20, "step 1", "middle")
        w = w_next
    # Final point labelled.
    d.raw(f'<circle cx="{fx(w):.2f}" cy="{fy((w - 3) ** 2):.2f}" r="4.5" fill="{ACCENT}"/>')
    d.raw(f'<text x="{fx(1.55):.0f}" y="{fy((w - 3) ** 2) + 22:.0f}" fill="{ACCENT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">after 4 steps</text>')
    # Slope annotation at the start point: the -6 slope and the -0.6 move.
    d.raw(f'<text x="{fx(0.6) + 14:.0f}" y="{fy(9.0) + 4:.0f}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start">slope -6, move -0.6</text>')
    return d


def lr_compare() -> Diagram:
    """Lesson 05, diagram (b): the learning-rate comparison on the real
    Lesson 04 network. Three loss-vs-step curves: lr 0.01 (too slow),
    0.1 (about right), 0.7 (diverges). Data from code/l04_gradient_descent.py."""
    d = Diagram("l05-lr-compare",
                "The learning rate decides the walk",
                "Loss against training step for the Lesson 04 network at three learning rates: 0.01 falls slowly and is still at 0.006 after ten steps; 0.1 falls smoothly toward zero; 0.7 grows without bound from step one.",
                480, 464, "Line chart")
    # Loss is tiny (0.025 start) for two series and diverging for the third, so
    # a linear axis cannot show all three. Plot LOSS RATIO = L / L(step 0) on a
    # log scale: 0.01 and 0.1 fall below 1; 0.7 rises 35x in 10 steps.
    # Steps 0..9 (the 0.7 series exceeds the axis above step 9; the arrowhead
    # marks that it keeps rising off the top of the chart).
    series = {
        0.01: [0.0252, 0.0217, 0.0189, 0.0167, 0.0149, 0.0134, 0.0122, 0.0112, 0.0103, 0.0096],
        0.1:  [0.0252, 0.0089, 0.0046, 0.0025, 0.0014, 0.0008, 0.0005, 0.0003, 0.0002, 0.0001],
        0.7:  [0.0252, 0.0875, 0.3958, 3.6169, 29.0098, 12.3263, 125.9901, 1289.9073, 13208.4192, 135253.9806],
    }
    base = series[0.1][0]
    ratios = {lr: [v / base for v in vals] for lr, vals in series.items()}
    # Log y: 10^-3 .. 10^5 (8 decades). Y-axis label shortened to fit the left gutter.
    LX0, LX1, LT, LB = 64, 440, 48, 328
    # Axis: horizontal rule at ratio = 1 (e = 0) plus ticks at decades.
    # Tick labels use plain decimals (0.001 .. 100000) so they stay short.
    def ylog(ratio: float) -> float:
        import math
        e = math.log10(ratio)
        return (LT + LB) / 2 - e * (LB - LT) / 13.0
    def fx(step: float) -> float:
        return LX0 + step / 10.0 * (LX1 - LX0)
    ticks = [(-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"),
             (4, "10k"), (5, "100k")]
    for e, lab in ticks:
        y = ylog(10 ** e)
        if LT <= y <= LB:
            d.raw(f'<path d="M{LX0},{y:.1f} L{LX1},{y:.1f}" fill="none" stroke="{RULE_SOLID}" stroke-width="1"/>')
            d.raw(f'<text x="56" y="{y + 5:.1f}" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">{lab}</text>')
    d.raw(f'<text x="48" y="{LT - 14}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start" letter-spacing="0.06em">L / L(start)</text>')
    for s in range(0, 11, 2):
        d.raw(f'<text x="{fx(s):.0f}" y="350" fill="{SOFT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="middle">{s}</text>')
    d.raw(f'<text x="440" y="374" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end" letter-spacing="0.06em">step</text>')
    # Series: lr=0.1 focal (accent), others muted at differing dash so 3 remain distinguishable.
    styles = {0.1: (ACCENT, "", 2), 0.01: (MUTED, "4,3", 1.5), 0.7: (MUTED, "1,3", 1.5)}
    for lr, vals in sorted(ratios.items(), reverse=True):
        color, dash, wid = styles[lr]
        d_attr = f' stroke-dasharray="{dash}"' if dash else ""
        pts = " ".join(f"{fx(s):.1f},{ylog(v):.1f}" for s, v in enumerate(vals))
        d.raw(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{wid}"{d_attr} stroke-linejoin="round"/>')
        if lr == 0.7:
            d.raw(f'<path d="M{fx(9):.1f},{ylog(vals[9]):.1f} L{fx(9):.1f},{ylog(vals[9]) - 14:.1f} L{fx(9.35):.1f},{ylog(vals[9]) - 14:.1f}" fill="none" stroke="{color}" stroke-width="{wid}" marker-end="url(#arrow)"/>')
    d.raw(f'<circle cx="{fx(0):.1f}" cy="{ylog(1.0):.1f}" r="4.5" fill="{ACCENT}"/>')
    d.raw(f'<text x="{fx(0) + 10:.0f}" y="{ylog(1.0) + 5:.0f}" fill="{INK}" font-size="{LABEL}" font-family="{MONO}" text-anchor="start">all start at L = 0.025</text>')
    # End-of-series labels (name the lr, the visual's whole question).
    d.raw(f'<text x="{fx(9) - 4:.0f}" y="{ylog(ratios[0.1][9]) - 10:.1f}" fill="{ACCENT}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">lr 0.1</text>')
    d.raw(f'<text x="{fx(9) - 4:.0f}" y="{ylog(ratios[0.01][9]) - 10:.1f}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">lr 0.01</text>')
    d.raw(f'<text x="{fx(9.5):.0f}" y="{ylog(ratios[0.7][8]) + 22:.1f}" fill="{MUTED}" font-size="{LABEL}" font-family="{MONO}" text-anchor="end">lr 0.7 diverges</text>')
    # Verdict strip.
    ry = 386
    d.raw(f'<rect x="56" y="{ry}" width="384" height="54" rx="6" fill="{ACCENT_TINT}" stroke="{ACCENT}" stroke-width="1.5"/>')
    d.raw(f'<text x="248" y="{ry + 23}" fill="{INK}" font-size="{NAME}" font-weight="600" font-family="{SANS}" text-anchor="middle">one dial, three walks</text>')
    d.raw(f'<text x="248" y="{ry + 45}" fill="{MUTED}" font-size="{SUB}" font-family="{SANS}" text-anchor="middle">step size sets speed and stability</text>')
    return d



# Slug registry — single source of truth; check_export reads this.
BUILDERS = [
    "l01-features-shift",
    "l01-when-dl",
    "l02-derivative-slope",
    "l02-chain-rule-steps",
    "l03-neuron-anatomy",
    "l03-perceptron-anatomy",
    "l03-hard-vs-smooth",
    "l04-network-forward",
    "l04-loss-compare",
    "l05-descent-curve",
    "l05-lr-compare",
]


def main() -> None:
    for build in (features_shift, when_dl, derivative_slope, chain_rule_steps,
                  neuron_anatomy, perceptron_anatomy, hard_vs_smooth,
                  network_forward, loss_compare, descent_curve, lr_compare):
        print("wrote", build().write().name)


if __name__ == "__main__":
    main()
