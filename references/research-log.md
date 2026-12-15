# Research log — deep-learning-fundamentals

## 2026-12-15 — Lesson 01 pre-draft research pass

- **[1] Goodfellow Ch. 1 → verified for Lesson 01's claims.** Fetched `contents/intro.html` (official free HTML, 2026-12-15). Confirmed the needed passages: the cesarean/MRI example showing predictions "depend on the representation"; "many artificial intelligence tasks can be solved by designing the right set of features to extract for that task, then providing these features to a simple machine learning algorithm"; "one solution ... is to use machine learning to discover not only the mapping from representation to output but also the representation itself. This approach is known as representation learning"; "learned representations often result in much better performance than can be obtained with hand-designed representations"; "manually designing features for a complex task requires a great deal of human time and effort; it can take decades for an entire community of researchers"; deep learning "enables the computer to build complex concepts out of simpler concepts" (edges → contours → parts → objects in Fig. 1.2's description). Lesson 01 paraphrases these; the "edges → parts → objects" folklore framing is labeled as such in the lesson.
- **[2] d2l.ai Ch. 1 → verified for Lesson 01's claims.** Fetched `chapter_introduction/index.html` (2026-12-15). Confirmed: the 1995–2005 period when neural networks "largely lost out to kernel methods, decision trees, and graphical models"; the data/compute/GPU reversal; AlexNet 2012 cutting ImageNet top-5 error "from roughly 26% to 15%" with "learned filters trained directly on pixels outperform[ing] decades of hand-engineered vision pipelines"; end-to-end representation learning as the essence ("spending years hand-crafting domain-specific feature extractors, such as Canny edge detectors or SIFT descriptors ... Deep learning replaces the entire pipeline"); the humility passages (long tail, "neither magic nor incipiently sentient"). The scaling-laws material in Ch. 1 is **not** used in Lesson 01 (deferred; Lesson 09 may reference it).
- Note: the trees-vs-neural-nets claim in Lesson 01 §4 is sourced to [2] Ch. 1's "lost out to ... decision trees" historical statement plus the general when-to-use framing; a stronger tabular-specific citation (e.g., Grinsztajn et al. 2022, "Why do tree-based models still outperform deep learning on tabular data?") exists but was **not** added this session — flagged as an optional strengthening for the Lesson 01 review rather than silently cited.

## 2026-12-15 — Lesson 02 pre-draft research pass

- **[4] Rosenblatt 1958 → verified (V).** Primary PDF (23 pp.) fetched from the Internet Archive snapshot (2026-03-07) of the UPenn copy after the live host returned 403 and common mirrors 404'd. Title page, author (Cornell Aeronautical Laboratory), and the probabilistic-model / weight-adjustment content confirmed. Note for future fetches: archive.org rate-limits aggressively (429); long backoff (5+ min) between attempts is needed.
- **[5] McCulloch & Pitts 1943 → verified (V).** CMU mirror PDF text-extracted; confirmed the all-or-none law and neuron thresholds ("At any instant a neuron has some threshold").
- Lesson 02 drafted against these plus [1][2]. No other P-items block Lesson 02; [12] (Hornik) is next, needed before Lesson 03.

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
- [6] Minsky & Papert 1969 → **verified (V) 2026-12-15, second pass.** d2l.ai Ch. 4 index page fetched directly and confirmed: "no single linear layer can compute the exclusive-OR (XOR) of two bits, the limitation Marvin Minsky and Seymour Papert highlighted in 1969 for Frank Rosenblatt's single-layer perceptron." The book itself is closed-access; verified instead through Wikipedia's *Perceptrons (book)* article (fetched 2026-12-15), which reproduces the theorem proofs and numbers them: **the XOR/parity limitation is Theorem 3.1.1 (Ch. 3), "the parity function has order |R|"** under conjunctive localness — XOR is the 2-bit special case of parity. Correction of a common mis-citation: the "Chapter 11, Linearly Non-Separable Predicates" attribution is wrong for this book (Ch. 11 is learning; Ch. 12 is linear separation; the thirteen-chapter structure is confirmed in the article). Lesson phrasing caveats: the book does not claim multilayer networks are impossible (it acknowledges McCulloch–Pitts universality, 1972 printing p. 232); the AI-winter causality story is a later interpretation — phrase as "contributed to (per later historical accounts)". Editions: 1969 1st, 1972 corrected 2nd printing, 1988 expanded (prologue/epilogue only). Bibliography updated [6] → V.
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
- L02: ~~locate and verify Rosenblatt 1958 [4]; text-confirm McCulloch & Pitts 1943 [5]~~ — both verified 2026-12-15 (see entry above); done.
- L03: fetch Hornik et al. 1989 [12] for the universal-approximation sentence (or teach it as unproven intuition and cite [1] only).
- L05: no open items — [3] confirmed; PyTorch autograd verified locally when the script is written.
- L06: none open; overfitting/regularisation claims carried by [1][2][8].
- L07: verify init-loss ≈ −log(1/n_classes) claim empirically with the script itself (it is a derivable fact: softmax at uniform init) and record the measured value in the lesson's expected output.
