# Fundamental Deep Learning: How Neural Networks Actually Learn

A research-backed learning path for technical professionals: understand deep learning from first principles — derivative, neuron, loss, gradient descent, backpropagation, overfitting — and be able to explain it to a colleague with a worked numeric example.

**Status:** Outline v3 (motivation-first). Lessons 02–05 drafted and independently reviewed (**PASS** each; 03–04 after one revision round each; 05 passed first review, backlog applied); Lessons 06–09 not yet drafted.

**License:** MIT (see [LICENSE](LICENSE)). All lesson text, diagrams, and code are original; cited sources are listed in `references/bibliography.md`.

## Who this is for

Developers and technical professionals comfortable with Python, with rusty calculus and no machine-learning background. Lesson 01 explains why deep learning exists, with no math. The calculus you need (derivatives, the chain rule) is taught in Lesson 02 as the tool the machine itself uses. No GPU and no installs beyond Python + NumPy/PyTorch (CPU); every computation runs in seconds on a laptop.

The goal is **understanding and explanation**, not leaderboard results: every lesson ends with an "explain it in your own words" checkpoint and a mini teaching task.

## Lessons

| # | Lesson | Time | Status |
|---|---|---|---|
| 01 | [Why deep learning? From hand-crafted features to learned ones](lessons/01-why-deep-learning.md) | 1 h | Drafted; awaiting independent review |
| 02 | [Just enough calculus: the derivative and the chain rule](lessons/02-just-enough-calculus.md) | 1.5 h | Drafted; review PASS; backlog applied |
| 03 | [One neuron, one decision](lessons/03-one-neuron.md) | 1 h | Drafted; review PASS; fixes applied |
| 04 | [Layers, activations, and the loss](lessons/04-layers-and-loss.md) | 1.5 h | Drafted; review PASS (after 1 revision) |
| 05 | [Gradient descent: learning by walking downhill](lessons/05-gradient-descent.md) | 1.5 h | Drafted; review PASS; backlog applied |
| 06 | Backpropagation: the chain rule doing the work | 2 h | Planned |
| 07 | Training, generalisation, and overfitting | 1.5 h | Planned |
| 08 | The full training loop, end to end | 2 h | Planned |
| 09 | What's next: architectures and where the fundamentals go | 0.5 h | Planned |
| — | Capstone: the explainer (performance task) | 1.5 h | Planned |

## Materials

- [Outline](outline.md) — learner profile, study goal, lesson plan, misconceptions, capstone rubric.
- [Ontology](ontology.yml) — concepts, prerequisites, misconceptions, coverage.
- [Bibliography](references/bibliography.md) and [research log](references/research-log.md).

## Regenerating the HTML

```bash
python publish.py              # writes site/; serve with: python -m http.server -d site 8000
```

The lesson pages use MathJax from a CDN, so serve `site/` over HTTP rather than opening the files directly.

## Data and licensing

No dataset is redistributed; Lesson 08 generates its synthetic data in-script. All diagrams and charts are self-authored (sources in `visuals/`, exports in `images/`), plus one public-domain historical photograph (Lesson 03, credited in the bibliography). Reviewer briefs and reports live in `reviews/` — authoring process, not student material.
