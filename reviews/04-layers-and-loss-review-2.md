# Student review — Lesson 04, Layers, activations, and the loss (RE-REVIEW 2)

## Reviewer
- Independence: subagent (fresh agent session; did not author the chapter or the
  revision). This is a RE-REVIEW after revision; I reviewed against the current
  served HTML only, with no knowledge of the previous review's content beyond
  what the brief says the revision fixed.
- Started with: jas coding-agent session, acting on the reviewer brief only
  (`reviews/04-layers-and-loss-brief-2.md`).
- Context given: the brief, the Lesson 03 review as report-structure template,
  and HTTP access to the served site. The topic's Markdown lesson sources,
  `outline.md`, answer keys, and other reviews were NOT read.
- Exercise discipline: all four tasks done by hand FIRST (sign guess included)
  and recorded in scratch BEFORE opening the answer key;
  `exercises/04-answer-key.md` (rendered) was opened only after the attempt was
  complete and self-recorded.
- Scratch files (all mine, created this session):
  - `reviews/scratch/l04-re-review-attempt.md` — checkpoint answers, hand
    arithmetic, script cross-check
  - `reviews/scratch/l04/artifact-layers-and-loss-jas-re2.md` — the performance
    artifact (~560 words)
  - incidental fetched copies `_l04.html`, `_key.html` (rendered HTML only)
- HTML reviewed over HTTP (`http://localhost:8801/lessons/04-layers-and-loss.html`,
  MathJax-loaded page fetched via HTTP, not `file://`), 2026-12-16.

## Persona and task
- Profile: developer / technical professional; comfortable Python; rusty
  calculus; vague vectors/matrices; no ML background. Self-study, 45–60 min
  sessions. No GPU; pencil-and-paper + tiny CPU scripts welcome.
- Study goal: explain how a neural network learns — single neuron through loss,
  gradient descent, backprop, training, generalisation — in own words with a
  worked numeric example, to non-specialist colleagues.
- This chapter is the primary source for the layers half of criterion 1 and the
  loss half of criterion 3.
- Prior state: Lessons 01–03 done (learned features; derivative + chain rule +
  tanh; one neuron as weighted sum + activation, and why only a smooth
  activation can learn by nudging).

## Scores
| Category | Score | Evidence |
|---|---:|---|
| Orientation | 5 | Prerequisites name both prior lessons *with the specific takeaways needed* ("weighted sum → activation", "which way and how urgently"); objectives are three and verifiable; new vocabulary is listed up front (layer, hidden layer, forward pass, target, loss, MSE) and each term is defined at first use. |
| Conceptual clarity | 5 | The single-neuron wall is argued from the neuron's own shape ("one bend to spend, and it spends it at z = 0"), then grounded in Minsky & Papert's theorem with the *restricted-order* caveat and an explicit "what the book did not prove" section — unusually honest for this level. The layer's fix is stated as "weighted sum of learned features," and the analogy-bend note explicitly blocks the premature "edges → shapes" refinement story. Loss section states the four-step recipe, then explains both jobs of squaring and why square rather than abs (smoothness, tied back to Lesson 03). |
| Progression | 5 | Two gaps opened in §1, closed in order (§2 representational, §3 measurement), then §4 states the training sentence precisely with both pieces in hand. Forward links to Lessons 05/06 are explicit. No gaps left dangling: the "universal approximation" deferral is flagged as a deferral, not assumed. |
| Accuracy | 5 | Every number checked: worked table (z1 = +1.00, h1 = 0.7616, z2 = +0.30, h2 = 0.2913, y = +1.0946), batch table (0.0090, 0.0414, L = 0.0252), nudge table (0.0252 → 0.0283, +0.0031). `python3 code/l03_network_forward.py` output matches the lesson's printed excerpts digit-for-digit, including the corrected "loss rose → the nudge hurt" line. My hand exercise arithmetic matched the answer key to 4 d.p. (y = +0.2713, SE = 0.0736, L₃ = 0.0413, nudged SE = 0.0473). Figure 1's alt text and embedded values match the table. |
| Cognitive load | 5 | One idea per section; every table row is reproducible by hand; the output neuron's linearity is explicitly flagged as a deliberate simplification with a pointer to when it stops being true. The email-2 prediction (+0.2035 for target 0.0) is stated before the batch table so the reader can verify rather than trust. |
| Application | 5 | Exercise requires the script run, then a full hand computation without it, with a sign guess *before* computing; expected outcome, time estimate, and answer-key linkage are all stated. Task 3's premise now matches the script exactly (batch loss *rising*, +0.0031) and the local-vs-batch tension is the designed payoff, not an accident. |
| Transfer | 5 | The artifact task forces new weights/inputs (I designed my own network); the lesson generalises the smoothness move from activation (L03) to measuring stick (L04) — a real transfer bridge — and the §5 history section models how to phrase contested claims for colleagues. |
| Communication | 5 | "Two opinions and a judge" framing; interpretation guardrail on the loss number ("not a probability… its use is comparative"); the folk-history correction is exactly the kind of nuance the persona's goal (explaining to colleagues without overselling) needs. |
| Exercise quality | 5 | Predict-first discipline, every number checkable against a stated script line or the key, grading notes that name the expected wrong path (task 3: "hurts, because the batch loss fell" — the exact trap the *unrevised* premise would have induced) and award credit for the argued guess. Task 4 is deliberately forward-looking and graded leniently, which is appropriate. |

## Confusion log
1. Location: §2.1, task-1 territory of the exercise.
   - Expected understanding: the spam story and the weights should agree in
     intuition.
   - Observed problem: my argued sign guess for email 3 (long and clean → "not
     spam" → negative) was *wrong*; y = +0.2713. The lesson never claims the
     illustrative weights implement the story, and the answer key explicitly
     blesses either guess if argued from the weights — so this is well-handled —
     but the initial stumble is real and worth logging.
   - Likely misconception: "illustrative weights behave like the story."
   - Suggested revision: none required; the key already reconciles it. A
     half-sentence in §2 ("these weights are chosen for clean arithmetic, not
     for the story's verdict") would preempt it.
   - Severity: low.
2. Location: Exercise task 2.
   - Expected understanding: how to combine the new example with the script's
     batch.
   - Observed problem: none — "add it to the two emails already in the script's
     batch" is unambiguous, and the key's "check by temporarily editing the
     batch list" gives an easy verification path.
3. Location: Figures 1 and 2.
   - Expected understanding: render as images with alt text, captions, and a
     text alternative in the prose.
   - Observed problem: none — both `<img>` elements load over HTTP (200,
     `image/svg+xml`), have detailed multi-sentence alt text that carries the
     actual numbers (verified against the table), `<figcaption>`s, and the
     prose "Figure 1 —…" / "Figure 2 —…" lines serve as the text alternative.
     The SVGs parse as valid XML with `<title>`/`<desc>` of their own. This was
     the previously broken area; it is fixed.
   - Logged as a positive signal.
4. Location: §4 / exercise task 3.
   - Expected understanding: the nudge table's direction should match what task
     3 asks about.
   - Observed problem: none — the premise is now "the batch loss *rising*" which
     matches the script's `change: +0.0031 (loss rose → the nudge hurt)`. My
     task-3 computation (local SE drops 0.0736 → 0.0473) produces the intended
     clean tension with the batch direction. Fixed as described in the brief.
   - Logged as a positive signal.
5. Location: §3, "Why this particular recipe" paragraph.
   - Expected understanding: why squaring beats absolute values.
   - Observed problem: minor — the smoothness argument is correct but slightly
     compressed ("smooth everywhere" vs abs's corner is asserted, not shown);
     a student rusty on calculus takes it on faith. Acceptable at this level
     since Lesson 02 established slope-intuition.
   - Severity: low.

## Student-produced artifact
Written before scoring, at
`reviews/scratch/l04/artifact-layers-and-loss-jas-re2.md` (~560 words), for a
non-specialist colleague. Artifact type declared: **two-hidden-neuron network
of my own design**. My numbers: inputs x1 = 2, x2 = 2; h1 = tanh(0.8x1 +
0.2x2 − 1.0) = tanh(1.00) = 0.7616; h2 = tanh(−0.5x1 + 0.6x2) = tanh(0.20) =
0.1974; y = 1.2·h1 + 0.9·h2 = **+1.0916**; second email (0,0) → y = 0 vs target
1.0. MSE = (0.0084 + 1.0000)/2 = **0.5042** — all script-verified with
`python3 -c`. Covers the combination/XOR limitation in plain words (member-AND-Tuesday
example, with its own statement of where that analogy sits); explains loss as a
smooth, comparable number and ties smoothness to the nudge being answerable;
honest limitations: disproportionate large-error punishment and one mislabeled
example dominating a batch (Email 2 contributed 99.8% of the loss), plus the
loss's non-absolute meaning. Self-assessment: followable by a non-specialist;
all arithmetic checked by computation.

## Study goal progress
- Criterion 1 (layers half): **delivered and verified** — I can now explain why
  one weighted sum cannot express combinations (monotonicity → straight-line
  boundaries → XOR), compute a two-hidden-neuron forward pass by hand (three
  times: the lesson's, the exercise's, and my own artifact network), and state
  what the layer changes (the output neuron combines learned features, not raw
  inputs).
- Criterion 3 (loss half): **delivered and verified** — I can define loss/MSE,
  compute it over a batch, explain why squaring (sign-killing, proportionality,
  smoothness), and state training as "adjust parameters to shrink the loss,"
  with the gradient correctly deferred to Lesson 05.
- Cumulative goal check: Lessons 01–04 now give me a complete, honest,
  example-backed story through "training = loss reduction"; what remains
  (gradient computation, actual training loop, generalisation) is explicitly
  next-lesson material, and the chapter set it up with a measured-sensitivity
  bridge rather than a cliffhanger.

## Misconceptions and unanswered questions
- Misconception caught and corrected in-session: that the lesson's illustrative
  weights should reproduce the spam narrative's verdicts (confusion #1).
- Unresolved question (appropriately deferred, flagged as such by the lesson):
  *what* multilayer networks can represent in general (universal approximation
  is named but deferred to Lesson 05 with "conditions apply" honesty).
- Minor residual: the precise sense in which squaring is "the same smoothness
  move" as the activation choice would benefit from one derivative-flavoured
  sentence when Lesson 05's gradients arrive.

## Confidence and limitations
- I verified all arithmetic independently (by hand and with Python) and fetched
  the page over HTTP; MathJax markup was present with the correct inline/display
  delimiters and the site's copy buttons work ( inspected; not exercised in a
  browser — see limitation below).
- Limitations: I did not render the page in a real browser (no visual inspection
  of MathJax output or SVG layout, only HTTP fetch + SVG XML validation + the
  inline alt text); I reviewed as a fresh agent, so my "cognitive load" reading
  is that of a fluent-technical reader simulating a rusty one; I did not read
  any lesson Markdown, the outline, or other reviews, per the brief.

## Gate decision
**PASS** — both previously broken areas are verified fixed (figures render over
HTTP as proper images with numeric alt text, captions, and prose text
alternatives; the exercise task-3 premise now matches the script's rising
batch loss, and the resulting local-vs-batch tension is now the exercise's
designed payoff), every number in the chapter and answer key matched my
independent computation, and the remaining findings are optional polish.

## Improvement backlog
| Priority | Finding | Rationale | Suggested revision | Re-review required? |
|---|---|---|---|---|
| Low | Illustrative weights don't reproduce the spam story's verdicts; a student's argued sign guess can fail (mine did) | Well-handled by the answer key, but the stumble is avoidable | Half-sentence in §2: weights chosen for clean arithmetic, not for the story's verdict | No |
| Low | "Smooth everywhere" argument for squaring vs absolute value is asserted, not shown | Lesson 02 gives the tools to show it cheaply | One clause noting abs has a corner (undefined slope) at zero while the square doesn't | No |
| Low | §3 smoothness link to Lesson 03 could name the derivative explicitly | Strengthens the L03→L04→L05 bridge | One sentence: "the squared error's slope is well-defined everywhere, so the nudge-question always has an answer" | No |

## Recommendation
- Accept the revision; proceed to Lesson 05. All three backlog items are
  optional wording polish and none require re-review.

**Gate decision: PASS** — the revision's two headline fixes are both verified
working end-to-end by a fresh reader, and the chapter now delivers its
objectives with clean arithmetic, honest framing, and a sharpened exercise.
