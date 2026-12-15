#!/usr/bin/env python3
"""Browser publication check for a published topic site.

Serves the site over local HTTP, opens every page in headless Chromium at a
phone width and a desktop width, and reports what a student would see broken:

* formulas MathJax did not typeset (raw TeX such as $$, \\frac or \\( left in
  the rendered text) and TeX errors MathJax drew in place of a formula;
* images that failed to load, and failed requests (404s, CDN errors);
* console errors;
* a page wider than the phone viewport (horizontal scroll).

It also saves a full-page screenshot of each page at both widths, so a
reviewer can look at the pages the student will receive.

Runtime: Python 3.10+ and Playwright (`pip install playwright`, then
`python -m playwright install chromium`). If Playwright's own Chromium is not
installed, the check falls back to an installed Google Chrome.

Usage, from the topic folder:
    python3 <tutor skill>/scripts/check_site.py [site] [--screenshots DIR]

Defaults: site = ./site, screenshots = ./reviews/browser. Exit status 0 means
no findings, 1 means findings (printed one per line), 2 means the check could
not run (record the gate as PENDING_BROWSER, not PASS).
"""
from __future__ import annotations

import argparse
import functools
import http.server
import re
import sys
import threading
from pathlib import Path

PHONE = {"width": 360, "height": 780}
DESKTOP = {"width": 1100, "height": 900}
SETTLE_MS = 600  # after load and MathJax, let lazy images and fonts land
MATHJAX_TIMEOUT_MS = 15000
# TeX that survived into the rendered text: MathJax did not typeset it.
RAW_TEX = re.compile(r"\$\$|\\\(|\\\[|\\(?:frac|sum|sqrt|tanh|cdot|times|partial|mathbf|mathrm|left|right|qquad)\b")
OVERFLOW_TOLERANCE = 1  # px of horizontal overflow ignored (subpixel rounding)


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002 - stdlib signature
        pass


def serve(site: Path) -> tuple[http.server.ThreadingHTTPServer, str]:
    handler = functools.partial(QuietHandler, directory=str(site))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


def launch(playwright):
    try:
        return playwright.chromium.launch()
    except Exception as bundled_error:  # Playwright's Chromium missing: try installed Chrome
        try:
            return playwright.chromium.launch(channel="chrome")
        except Exception:
            raise bundled_error


PAGE_PROBE = """() => {
  const text = document.body.innerText;
  const errors = [...document.querySelectorAll('mjx-merror')].map(e => e.textContent.slice(0, 60));
  const broken = [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'));
  // The outermost element that pokes past the viewport names what makes the page scroll.
  let culprit = '';
  for (const e of document.querySelectorAll('main *')) {
    if (e.getBoundingClientRect().right <= window.innerWidth + 1) continue;
    let clipped = false;  // inside its own scroll box (tables, display math, code): not the page's fault
    for (let a = e.parentElement; a && a !== document.body; a = a.parentElement)
      if (getComputedStyle(a).overflowX !== 'visible') { clipped = true; break; }
    if (clipped) continue;
    const math = e.closest('mjx-container');
    culprit = math ? (math.hasAttribute('display') ? 'a display formula' : 'an inline formula') +
      ' (' + (math.querySelector('mjx-assistive-mml') || math).textContent.slice(0, 40) + ')'
      : '<' + e.tagName.toLowerCase() + '> "' + e.textContent.trim().slice(0, 40) + '"';
    break;
  }
  return {text, errors, broken, culprit,
          scrollWidth: document.documentElement.scrollWidth, innerWidth: window.innerWidth};
}"""


def check_page(context, url: str, label: str, shot: Path | None) -> list[str]:
    page = context.new_page()
    problems: list[str] = []
    page.on("console", lambda m: m.type == "error" and problems.append(f"{label}: console error: {m.text[:120]}"))
    page.on("requestfailed", lambda r: problems.append(f"{label}: request failed: {r.url}"))
    page.on("response", lambda r: r.status >= 400 and problems.append(f"{label}: HTTP {r.status} for {r.url}"))
    page.goto(url, wait_until="load")
    page.evaluate(
        "t => window.MathJax && MathJax.startup && MathJax.startup.promise"
        " ? Promise.race([MathJax.startup.promise, new Promise(r => setTimeout(r, t))]) : null",
        MATHJAX_TIMEOUT_MS,
    )
    page.wait_for_timeout(SETTLE_MS)
    probe = page.evaluate(PAGE_PROBE)
    for match in sorted({m.group(0) for m in RAW_TEX.finditer(probe["text"])}):
        problems.append(f"{label}: raw TeX {match!r} shows as text - MathJax did not typeset it")
    problems += [f"{label}: MathJax error in a formula: {e}" for e in probe["errors"]]
    problems += [f"{label}: image did not load: {src}" for src in probe["broken"]]
    if probe["scrollWidth"] > probe["innerWidth"] + OVERFLOW_TOLERANCE:
        problems.append(
            f"{label}: page is {probe['scrollWidth']}px wide in a {probe['innerWidth']}px viewport"
            f" - {probe['culprit'] or 'something'} scrolls sideways"
            + ("; put a long formula on its own line as display math" if "inline formula" in probe["culprit"] else "")
        )
    if shot is not None:
        shot.parent.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(shot), full_page=True)
    page.close()
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("site", nargs="?", default="site", help="published site folder (default: ./site)")
    parser.add_argument("--screenshots", default="reviews/browser", help="where to save screenshots ('' to skip)")
    args = parser.parse_args()

    site = Path(args.site).resolve()
    if not (site / "index.html").is_file():
        print(f"check_site: no index.html in {site}; run the publisher first", file=sys.stderr)
        return 2
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("check_site: Playwright is not installed (pip install playwright;"
              " python -m playwright install chromium). Record the gate as PENDING_BROWSER.", file=sys.stderr)
        return 2

    pages = sorted(p.relative_to(site) for p in site.rglob("*.html") if "visuals" not in p.relative_to(site).parts)
    shots = Path(args.screenshots).resolve() if args.screenshots else None
    server, base = serve(site)
    findings: list[str] = []
    try:
        with sync_playwright() as playwright:
            try:
                browser = launch(playwright)
            except Exception as error:
                print(f"check_site: could not start Chromium or Chrome: {error}. Record the gate as PENDING_BROWSER.",
                      file=sys.stderr)
                return 2
            for name, viewport in (("phone", PHONE), ("desktop", DESKTOP)):
                context = browser.new_context(viewport=viewport)
                for rel in pages:
                    shot = shots / name / rel.with_suffix(".png") if shots else None
                    page_findings = check_page(context, f"{base}/{rel.as_posix()}", f"{rel} [{name}]", shot)
                    # Overflow only matters on the phone; other findings repeat at both widths.
                    findings += [f for f in page_findings if name == "phone" or "scrolls sideways" not in f]
                context.close()
            browser.close()
    finally:
        server.shutdown()

    unique = list(dict.fromkeys(re.sub(r" \[(phone|desktop)\]", "", f) for f in findings))
    for finding in unique:
        print(finding)
    where = f"; screenshots in {shots}" if shots else ""
    print(f"Summary: {len(pages)} page(s) checked at {PHONE['width']}px and {DESKTOP['width']}px,"
          f" {len(unique)} finding(s){where}.")
    return 1 if unique else 0


if __name__ == "__main__":
    sys.exit(main())
