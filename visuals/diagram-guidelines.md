# Diagram guidelines — deep-learning-fundamentals

How diagrams are built, checked, and exported in this topic. The
diagram-design skill is the baseline; this file is the project layer — the
rules we learned the hard way, made enforceable.

## Pipeline (run in this order, from the topic folder)

```sh
python visuals/build_visuals.py          # builds visuals/<slug>.html
python visuals/check_export.py --render  # validates + exports images/<slug>.svg
python publish.py                        # republishes site/
```

Never edit `images/*.svg` by hand — they are build outputs. Never edit the
slug list in `check_export.py` — it reads `BUILDERS` in `build_visuals.py`
(single source of truth; a hand-edited copy once shipped stale SVGs).

## Hard rules (all enforced by check_export.py)

1. **Text is measured, not eyeballed.** Every `<text>` is width-checked with
   real font metrics (DejaVu as the stand-in for Geist). If a string does not
   fit its box with 2px slack, shorten it or grow the box — do not nudge the
   font size below the ramp.
2. **≥12px canvas margins.** No text or rendered ink within 12px of the
   viewBox edge (`EDGE_MIN`). The `--render` gate re-checks this on actual
   Chrome pixels, because metrics can't see what a renderer merges.
3. **Label masks never touch nodes.** Masked arrow labels live on arrows, not
   over node borders.
4. **Connectors attach or avoid.** A path may not cross a node rect it does
   not start or end at.
5. **A11y contract:** `role="img"`, `aria-labelledby`, `<title>` + `<desc>`;
   the lesson text carries a "What the diagram shows" explanation and alt
   text; text alternative for charts.
6. **Type ramp:** NAME 20, SUB/TAG/LABEL 18 at a ≤640px viewBox; mono ≥13px
   on screen after the 0.75 phone scale. Never shrink below the ramp to fit
   text — shorten the text.
7. **Focal restraint:** accent color on ≤2 elements per diagram (the thing
   the learner should look at). Everything else is ink/muted.

## Design rules (checked by review, not by script)

- **One diagram, one question.** If a diagram needs a guide, split it.
- **Reveal, don't dump:** before/after and misconception/corrected pairs beat
  omnibus views; label the question the diagram answers.
- **Reuse vocabulary across lessons** (same node shape = same concept) so
  diagrams work as callbacks — e.g. the neuron anatomy layout repeats exactly
  in the perceptron diagram so the *only* visible difference is the final box.
- **Every analogy diagram states where the analogy breaks** in the lesson
  text, not in the image.
- **No runtime libraries** (D3, Cytoscape, Mermaid) in published lessons:
  static SVG explains these concepts; Mermaid is allowed only as a draft in
  `diagrams/`, never published.

## When a check fails

- `hugs canvas edge` → shorten the string or grow the viewBox height/width.
- `escapes its rect` → the string is too long for the node; shorten or widen.
- `render gate` → something metrics can't see (renderer-specific); inspect
  the region, usually a stroke or marker reaching further than computed.
- Fix the source in `build_visuals.py`, rerun the pipeline. Never patch the
  exported SVG.
