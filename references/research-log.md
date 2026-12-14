# Research log — deep-learning-fundamentals

## 2026-12-15 — Outline-gate research pass

**Scope:** verify the primary sources needed to justify the lesson sequence and planned claims in `outline.md`. Lesson-level research continues before each lesson is drafted (as in the llm-foundations topic).

**Intake (confirmed by requester, 2026-12-15):** developer/technical professional; comfortable Python; rusty calculus, vague vectors/matrices; no ML background; goal = understand fundamentals well enough to explain to non-specialist colleagues; ~10–12 h over 3–4 weeks in 45–60 min sessions; HTML site in repo template; no GPU and no library installs; depth over breadth (architectures as a pointer lesson only); every lesson carries an "explain it in your own words" checkpoint plus a mini teaching task; capstone = written explainer (~1,500–2,500 words) with own worked backprop example + live explanation session.

### Sources checked
| Ref | Method | Result |
|---|---|---|
| [1] Goodfellow, Bengio & Courville 2016 | Fetched deeplearningbook.org (official free HTML) | Confirmed availability, TOC (Ch. 6 feedforward networks; Ch. 7 regularization; Ch. 8 optimization). Chapter-level claims to be re-checked against the specific chapters when the lesson using them is drafted. |
| [2] d2l.ai (Zhang et al., interactive edition, 2026) | Fetched index + Ch. 4 + Ch. 9.2 | Confirmed: Ch. 4 (MLP, XOR/Minsky-Papert attribution, backprop 4.3, activations 4.1, generalization 4.5, dropout 4.6); Ch. 9.1–9.2 (gradient descent landscapes, SGD/minibatch, noise ball, decreasing learning rates citing Robbins & Monro 1951); Ch. 22.3 (chain rule on computational graphs); Ch. 2.7 (weight decay). Note: edition numbering is 2026-draft; cite chapter numbers with access date. |
| [3] Rumelhart, Hinton & Williams 1986 | Fetched Nature article page | Confirmed: abstract states the procedure "repeatedly adjusts the weights... so as to minimize a measure of the difference between the actual output vector... and the desired output vector"; "internal 'hidden' units... come to represent important features"; distinction from "the perceptron-convergence procedure." DOI 10.1038/323533a0. Full text paywalled — abstract + secondary citations suffice for teaching claims; do not quote beyond the abstract. |
| [7] TensorFlow Playground | Fetched playground.tensorflow.org | Confirmed interactive MLP demo exists, open source (Apache License stated on page). Suitable as a learner-facing "play with it" pointer in Lesson 04 or 06, not as evidence for any claim. |
| [8] Karpathy 2019 training recipe | Fetched karpathy.github.io | Confirmed full text: leaky abstraction, fails silently, recipe steps (data; skeleton + baselines; overfit one batch; verify loss at init = -log(1/n_classes); regularize; tune). Used as practitioner guidance, labeled as such, never as peer-reviewed evidence. |
| [9] Robbins & Monro 1951 | Bibliographic details via [2] Ch. 9.2 | Convergence conditions for decreasing learning rates. Original paper not independently fetched; cite via [2]. |

### Sources located but pending verification (bibliography **P** items)
- [4] Rosenblatt 1958 (Psychological Review) — APA paywalled; need a checkable mirror before Lesson 02 cites it.
- [5] McCulloch & Pitts 1943 — CMU mirror serves a scanned PDF; content not yet text-confirmed. Only needed for a one-sentence historical anchor in Lesson 02.
- [6] Minsky & Papert 1969 — cited via [2] Ch. 4 for the XOR limitation; primary check pending.
- [10] PyTorch docs — API semantics to be verified locally against the installed 2.15.0+cu132 when Lessons 05 and 07 are drafted (the environment has the exact version; local verification supersedes doc fetches).
- [11] He et al. 2015 (ReLU/He init) — only needed if Lesson 02 or 03 discusses initialization; not currently planned.
- [12] Hornik et al. 1989 (universal approximation) — needed for Lesson 03's one-sentence formal anchor; fetch before drafting L03.

### Rejected / not used
- **Nielsen, *Neural Networks and Deep Learning*** (neuralnetworksanddeeplearning.com): taken down by the author in November 2026; cannot be referenced from a stable host. Recorded so a future session does not re-plan around it.
- Secondary blog explainers generally: not consulted as evidence. Karpathy's recipe [8] is the exception, used explicitly as a maintainer-authored practitioner source.
- No external images planned; all diagrams self-authored. TensorFlow Playground referenced by URL as an interactive pointer (Apache License, stated on page), never as an image embed.

### Narrative spine (topic-level, recorded in outline §5-§7)
Illustrative, explicitly labeled: the "email filter" case (L02–L06), the thermostat knob (L01), synthetic two-class data (L07). No invented scenario is presented as historical fact; the only historical claims (perceptron 1958, Minsky-Papert 1969, backprop 1986) carry real citations.

### Environment (verified 2026-12-15)
Python 3.12.13; NumPy 2.5.4; PyTorch 2.15.0+cu132 (CPU used); matplotlib 3.11.2. No GPU required by any lesson. Publisher (`publish.py`, identical to repo `scripts/publish.py`, md5 281b79e…) runs clean: 4 HTML pages from outline/README/bibliography/ontology.

### Diagram-design pipeline (confirmed from the llm-foundations topic)
`visuals/build_visuals.py` pattern (Python, project skin tokens, accessible SVG, orthogonal connectors, masked labels, 480-wide viewBox, phone-readable font ramp) → run the skill's `scripts/self_check.py` and `scripts/verify_geometry.py` from the skill directory → export SVG into `images/` → embed via `visual-image` div in lessons. The same builder approach is reused for this topic; visuals are written per lesson before that lesson's HTML review.

### Open research tasks (before drafting the affected lesson)
- L02: locate and verify Rosenblatt 1958 [4]; text-confirm McCulloch & Pitts 1943 [5] (or drop the historical anchor).
- L03: fetch Hornik et al. 1989 [12] for the universal-approximation sentence (or teach it as unproven intuition and cite [1] only).
- L05: no open items — [3] confirmed; PyTorch autograd verified locally when the script is written.
- L06: none open; overfitting/regularisation claims carried by [1][2][8].
- L07: verify init-loss ≈ −log(1/n_classes) claim empirically with the script itself (it is a derivable fact: softmax at uniform init) and record the measured value in the lesson's expected output.
