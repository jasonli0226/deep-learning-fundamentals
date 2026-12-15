"""Validate and export all diagram SVGs (in-project helper).

The diagram-design skill's self_check.py / verify_geometry.py / export_svg.py
live outside the project root and cannot be run from this sandbox, so this
script re-implements those checks, plus the SVG extraction that export_svg.py
does, in-project. Checks:

  1. XML validity of each built HTML file's inline SVG + a11y contract
     (role=img, aria-labelledby, <title>/<desc>).
  2. Geometry: nothing outside the viewBox; node rects don't overlap; label
     masks don't overlap node rects; connectors don't cross unattached nodes.
  3. Text metrics: every <text> measured with real font metrics must fit its
     containing node/mask rect (2px tolerance) and the viewBox; labels hugging
     a canvas edge (<12px margin) are flagged.
  4. Render gate (--render): headless Chrome renders each SVG; the ink
     bounding box must keep >=12px canvas margins on left/right/top.

The slug list is derived from build_visuals.py's BUILDERS registry — never
edit it by hand. Export: writes images/<slug>.svg with just the <svg> element.

Usage:   python visuals/check_export.py [--render]    (from the topic folder)
Runtime: Python 3.10+; --render needs Pillow and google-chrome; the metric
         checks degrade to conservative estimates without Pillow.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

VIS = Path(__file__).resolve().parent
IMG = VIS.parent / "images"
NS = "{http://www.w3.org/2000/svg}"

# Font metric factors (DejaVu-measured; conservative upper bounds for Geist).
MONO_F, SANS_F = 0.66, 0.72
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
EDGE_MIN = 12.0  # minimum canvas margin for text and rendered ink (px)

try:
    from PIL import Image, ImageFont
    _FONTS: dict = {}

    def _font(fs: int, mono: bool):
        key = (fs, mono)
        if key not in _FONTS:
            name = "DejaVuSansMono.ttf" if mono else "DejaVuSans.ttf"
            p = Path(FONT_DIR) / name
            _FONTS[key] = ImageFont.truetype(str(p), fs) if p.exists() else None
        return _FONTS[key]
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False

    def _font(fs, mono):
        return None


def text_width(text: str, fs: float, mono: bool, letter_spacing: bool) -> float:
    """Best-effort rendered width of a text run, letter-spacing included."""
    f = _font(int(fs), mono) if HAVE_PIL else None
    if f is not None:
        w = f.getlength(text)
        if letter_spacing:
            w += len(text) * 0.06 * fs
        return w
    factor = MONO_F if mono else SANS_F
    w = len(text) * fs * factor
    if letter_spacing:
        w += len(text) * 0.06 * fs
    return w


def slugs() -> list[str]:
    """Read the slug registry from build_visuals.py — single source of truth."""
    src = (VIS / "build_visuals.py").read_text(encoding="utf-8")
    m = re.search(r"^BUILDERS\s*=\s*\[(.*?)\]", src, re.S | re.M)
    if not m:
        raise SystemExit("check_export: cannot find BUILDERS registry in build_visuals.py")
    found = re.findall(r'"([a-z0-9-]+)"', m.group(1))
    if not found:
        raise SystemExit("check_export: BUILDERS registry is empty")
    return found


def rects_and_paths(svg: ET.Element):
    rects, paths, texts = [], [], []
    for r in svg.iter(f"{NS}rect"):
        if (r.get("width") or "").endswith("%"):
            continue
        rects.append((float(r.get("x", 0)), float(r.get("y", 0)),
                      float(r.get("width", 0)), float(r.get("height", 0)),
                      r.get("fill", ""), r))
    for p in svg.iter(f"{NS}path"):
        paths.append((p.get("d", ""), p))
    for t in svg.iter(f"{NS}text"):
        texts.append((t, t.text or "", float(t.get("x", 0)), float(t.get("y", 0))))
    return rects, paths, texts


def overlap(a, b) -> float:
    ax, ay, aw, ah = a[:4]
    bx, by, bw, bh = b[:4]
    ox = max(0, min(ax + aw, bx + bw) - max(ax, bx))
    oy = max(0, min(ay + ah, by + bh) - max(ay, by))
    return ox * oy


def parse_d(d: str):
    """Return [(cmd, [(x,y),...]), ...] from an SVG path data string."""
    tokens = re.findall(r"([MLHVZmlhvz])|(-?\d*\.?\d+(?:e-?\d+)?)", d)
    cmds, cur, params, cmd = [], None, [], None
    for c, n in tokens:
        if c:
            if cmd:
                cmds.append((cmd, params))
            cmd, params = c, []
        else:
            params.append(float(n))
    if cmd:
        cmds.append((cmd, params))
    pts = []
    out = []
    for cmd, p in cmds:
        if cmd == "M":
            if pts:
                out.append(pts)
            pts = [(p[0], p[1])]
            cur = (p[0], p[1])
        elif cmd == "L":
            pts.append((p[0], p[1]))
            cur = (p[0], p[1])
        elif cmd == "H":
            pts.append((p[0], cur[1]))
            cur = (p[0], cur[1])
        elif cmd == "V":
            pts.append((cur[0], p[0]))
            cur = (cur[0], p[0])
    if pts:
        out.append(pts)
    return out


def seg_crosses_rect(pts, rect) -> bool:
    """Does any segment in a polyline pass through the rect's interior?"""
    rx, ry, rw, rh = rect[:4]
    eps = 2.0  # endpoints touching an edge don't count
    rx, ry, rw, rh = rx + eps, ry + eps, rw - 2 * eps, rh - 2 * eps
    if rw <= 0 or rh <= 0:
        return False
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for t in [i / 64 for i in range(65)]:
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if rx < x < rx + rw and ry < y < ry + rh:
                return True
    return False


def check(slug: str) -> list[str]:
    problems: list[str] = []
    page = (VIS / f"{slug}.html").read_text(encoding="utf-8")
    m = re.search(r"<svg\b.*</svg>", page, re.S)
    if not m:
        return [f"{slug}: no inline <svg> found"]
    svg_text = m.group(0)
    try:
        svg = ET.fromstring(svg_text)
    except ET.ParseError as e:
        return [f"{slug}: SVG is not valid XML: {e}"]

    # Accessibility contract.
    if svg.get("role") != "img" or not svg.get("aria-labelledby"):
        problems.append(f"{slug}: svg missing role='img'/aria-labelledby")
    if svg.find(f"{NS}title") is None or svg.find(f"{NS}desc") is None:
        problems.append(f"{slug}: missing <title>/<desc>")

    vb = svg.get("viewBox")
    if not vb:
        return problems + [f"{slug}: missing viewBox"]
    _, _, vw, vh = (float(v) for v in vb.split())

    rects, paths, texts = rects_and_paths(svg)

    # 1. Nothing outside the viewBox.
    for i, r in enumerate(rects):
        if r[0] < -1 or r[1] < -1 or r[0] + r[2] > vw + 1 or r[1] + r[3] > vh + 1:
            problems.append(f"{slug}: rect {i} ({r[4] or 'border'}) extends outside viewBox")
    for _, text, x, y in texts:
        if x < 0 or x > vw or y < 0 or y > vh:
            problems.append(f"{slug}: text '{text[:24]}' sits outside viewBox")

    # 2. Node rects must not overlap each other; label masks must not
    #    overlap node rects.
    node_rects = [r for r in rects if r[4] == "#ffffff"]
    mask_rects = [r for r in rects if r[4] == "#f7f9fc"
                  and 8 <= r[3] <= 24 and r[2] < 400]
    for i in range(len(node_rects)):
        for j in range(i + 1, len(node_rects)):
            ov = overlap(node_rects[i], node_rects[j])
            if ov > 4:
                problems.append(f"{slug}: node rects {i} and {j} overlap by {ov:.0f}px^2")
    for k, mrect in enumerate(mask_rects):
        for i, nr in enumerate(node_rects):
            ov = overlap(mrect, nr)
            if ov > 4:
                problems.append(f"{slug}: label mask {k} overlaps node {i} by {ov:.0f}px^2")

    # 3. Connectors must not cross a node rect they don't start or end at.
    for pi, (d, _p) in enumerate(paths):
        if d.startswith("M0,0") or "," not in d:
            continue
        if d.startswith("M") and "L" not in d and len(d) < 12:
            continue
        pts_all = parse_d(d)
        for pts in pts_all:
            if len(pts) < 2:
                continue
            x0, y0 = pts[0]
            x1, y1 = pts[-1]
            endpoints_cover = False
            for nr in node_rects:
                for (px, py) in ((x0, y0), (x1, y1)):
                    if nr[0] - 1 <= px <= nr[0] + nr[2] + 1 and nr[1] - 1 <= py <= nr[1] + nr[3] + 1:
                        endpoints_cover = True
            for nr in node_rects:
                if seg_crosses_rect(pts, nr):
                    inside_start = nr[0] <= x0 <= nr[0] + nr[2] and nr[1] <= y0 <= nr[1] + nr[3]
                    inside_end = nr[0] <= x1 <= nr[0] + nr[2] and nr[1] <= y1 <= nr[1] + nr[3]
                    if endpoints_cover and (inside_start or inside_end):
                        continue
                    problems.append(
                        f"{slug}: path {pi} ({d[:40]}...) crosses a node rect it does not attach to")

    # 4. Text metrics (real font widths when Pillow is available).
    for t_el, text, x, y in texts:
        if not text.strip():
            continue
        fs = float(t_el.get("font-size", "16"))
        mono = "Mono" in (t_el.get("font-family") or "")
        ls = bool(t_el.get("letter-spacing"))
        w = text_width(text, fs, mono, ls)
        anchor = t_el.get("text-anchor", "start")
        left = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        right = left + w
        if left < -0.5 or right > vw + 0.5 or y > vh + 0.5:
            problems.append(
                f"{slug}: text '{text[:28]}' spans x[{left:.0f},{right:.0f}] outside viewBox ({vw}x{vh})")
        elif left < EDGE_MIN or right > vw - EDGE_MIN or y > vh - EDGE_MIN:
            problems.append(
                f"{slug}: text '{text[:28]}' hugs canvas edge (margin "
                f"{min(left, vw - right, vh - y):.0f}px < {EDGE_MIN:.0f}px)")
        # containment in the smallest rect whose interior holds the text centre
        cx, cy = (left + right) / 2, y - fs / 2
        containers = [r for r in rects
                      if r[0] <= cx <= r[0] + r[2] and r[1] <= cy <= r[1] + r[3]
                      and r[2] < vw * 0.95 and r[2] > 24 and r[3] >= 24]
        if containers:
            c = min(containers, key=lambda r: r[2] * r[3])
            if left < c[0] - 2 or right > c[0] + c[2] + 2:
                problems.append(
                    f"{slug}: text '{text[:28]}' escapes its rect "
                    f"x[{c[0]:.0f}..{c[0] + c[2]:.0f}] (text x[{left:.0f}..{right:.0f}])")

    # 5. Export: bare <svg> to images/.
    IMG.mkdir(exist_ok=True)
    (IMG / f"{slug}.svg").write_text(svg_text, encoding="utf-8")
    return problems


def render_gate(slug: str, td: str) -> list[str]:
    """Headless-Chrome render gate: ink bounding box must clear the edges."""
    if not HAVE_PIL:
        return []
    src = IMG / f"{slug}.svg"
    html = (f'<!doctype html><meta charset="utf-8">'
            f'<body style="margin:0;background:#fff">'
            f'<img src="{src.resolve()}" width="480" style="display:block"></body>')
    hp = Path(td) / f"{slug}.html"
    hp.write_text(html, encoding="utf-8")
    png = Path(td) / f"{slug}.png"
    subprocess.run(
        ["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
         "--screenshot=" + str(png), "--window-size=480,1600",
         "--default-background-color=FFFFFFFF", f"file://{hp}"],
        capture_output=True)
    if not png.exists():
        return [f"{slug}: render gate could not produce a screenshot"]
    im = Image.open(png).convert("L")
    W, H = im.size
    scale = W / 480.0  # headless Chrome may render at deviceScaleFactor 2
    bbox = Image.eval(im, lambda v: 255 - v if v < 245 else 0).getbbox()
    if not bbox:
        return [f"{slug}: render gate produced a blank image"]
    l, t, r, _b = (v / scale for v in bbox)
    vw = 480.0
    problems = []
    if l < EDGE_MIN or (vw - r) < EDGE_MIN or t < EDGE_MIN:
        problems.append(
            f"{slug}: render gate — ink bbox margins L{l:.0f} R{vw - r:.0f} T{t:.0f} "
            f"< {EDGE_MIN:.0f}px (clipping or crowding at the canvas edge)")
    return problems


def main() -> None:
    do_render = "--render" in sys.argv
    failed = False
    warned = False
    with tempfile.TemporaryDirectory() as td:
        for slug in slugs():
            problems = check(slug)
            if do_render:
                rp = render_gate(slug, td)
                if not HAVE_PIL and not warned:
                    print("note: Pillow unavailable — render gate skipped")
                    warned = True
                problems += rp
            if problems:
                failed = True
                print(f"{slug}: {len(problems)} finding(s)")
                for p in problems:
                    print("  -", p)
            else:
                print(f"{slug}: OK, exported images/{slug}.svg")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
