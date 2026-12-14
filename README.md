# Fundamental Deep Learning: How Neural Networks Actually Learn

A research-backed learning path for technical professionals: understand deep learning from first principles — derivative, neuron, loss, gradient descent, backpropagation, overfitting — and be able to explain it to a colleague with a worked numeric example.

**Status:** Lesson 01 drafted, independently reviewed (**PASS**), backlog applied; Lessons 02–08 not yet drafted.

**License:** MIT (see [LICENSE](LICENSE)). All lesson text, diagrams, and code are original; cited sources are listed in `references/bibliography.md`.

## Who this is for

Developers and technical professionals comfortable with Python, with rusty calculus and no machine-learning background. The calculus you need (derivatives, the chain rule) is taught in Lesson 01. No GPU and no installs beyond Python + NumPy/PyTorch (CPU); every computation runs in seconds on a laptop.

The goal is **understanding and explanation**, not leaderboard results: every lesson ends with an "explain it in your own words" checkpoint and a mini teaching task.

## Lessons

| # | Lesson | Time | Status |
|---|---|---|---|
| 01 | Just enough calculus: the derivative and the chain rule | 1 h | Drafted; review PASS; backlog applied |
| 02 | One neuron, one decision | 1 h | Planned |
| 03 | Layers, activations, and the loss | 1.5 h | Planned |
| 04 | Gradient descent: learning by walking downhill | 1.5 h | Planned |
| 05 | Backpropagation: the chain rule doing the work | 2 h | Planned |
| 06 | Training, generalisation, and overfitting | 1.5 h | Planned |
| 07 | The full training loop, end to end | 2 h | Planned |
| 08 | What's next: architectures and where the fundamentals go | 0.5 h | Planned |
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

No dataset is redistributed; Lesson 07 generates its synthetic data in-script. All diagrams and charts are self-authored (sources in `visuals/`, exports in `images/`). Reviewer briefs and reports live in `reviews/` — authoring process, not student material.
