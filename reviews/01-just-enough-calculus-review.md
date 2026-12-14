# Student review

## Reviewer
- Independence: subagent (fresh agent session; did not author the chapter)
- Started with: jas coding-agent session, acting on the reviewer brief only
- Context given: `reviews/01-just-enough-calculus-brief.md` and
  `skills/tutor/references/learner-review.md` (Mock-student protocol). The
  topic's Markdown lesson sources, `exercises/solutions/`,
  `exercises/01-answer-key.md`, outline.md, and earlier reviews were NOT read;
  the answer key was opened only after the exercise attempt was complete.
- HTML reviewed: `http://localhost:8800/lessons/01-just-enough-calculus.html`
  (`site/lessons/01-just-enough-calculus.html`, served with
  `python3 -m http.server -d site 8800` because MathJax is CDN-backed), on
  2026-12-15.

## Persona and task
- Profile: developer / technical professional; comfortable Python; rusty
  calculus; vague vectors/matrices; no ML background. Self-study, 45–60 min
  sessions. No GPU; pencil-and-paper + tiny CPU scripts welcome.
- Explicit facts: study goal is to explain how a neural network learns —
  single neuron through loss, gradient descent, backprop, training,
  generalisation — in own words with a worked numeric example, to
  non-specialist colleagues (whiteboard/conversation).
- Inferences: the persona will meet `tanh` as a black box unless told
  otherwise; will want to *run* code, not just read its output.
- Performance task: 300–500-word explanation of the derivative and why
  multiplying pipeline slopes works, for a non-specialist, with one
  self-computed numeric example, honest about one limitation.
- Success criteria: this chapter claims to supply the calculus base for
  criteria 1–3 (neuron computation; loss + gradient descent; chain rule for
  backprop) and nothing for criterion 4.

## Scores
| Category | Score | Evidence |
|---|---:|---|
| Orientation | 5 | Objectives, prerequisites ("no calculus assumed — this lesson *is* the calculus"), time estimate, and topic map all stated up front; "why this lesson comes first" ties it to Lessons 04/05/07. |
| Conceptual clarity | 4 | Derivative-as-sensitivity is defined in words first, then notation; secant→tangent shown numerically and in a figure with alt text; chain rule built as "scaling a scaling." Only gap: `tanh` is used without ever being described (no graph, range, or "a squashing function, like a smooth sigmoid"). |
| Progression | 4 | Clean arc: motivation → definition → power rule → numeric check → chain rule → walk-the-slope → analogy → checkpoint → exercise. One forward-reference: the square rule `d/dw u² = 2u·u′` is stated in §2 before the chain rule exists in §4, so the `u′` factor is unexplained when first seen. |
| Accuracy | 5 | All arithmetic checks out: secant table matches `code/l01_derivative.py` output exactly (ran the script; identical); chain-rule numbers 3 × 0.000494 = 0.001481 verified; walking table matches. Answer-key reference output matches my independent run digit-for-digit. |
| Cognitive load | 4 | One new idea per section; the fog analogy and its explicit break-points reduce load. The `u′`-before-chain-rule wrinkle and the undefined `tanh` are the only load spikes. |
| Application | 5 | The exercise is runnable, has a hand-check prediction step, three runs with distinct observable outcomes, and my independent output matched the reference exactly. |
| Transfer | 4 | "Derivative is local" and "small slopes multiply into smaller ones" generalize beyond the lesson's own example; the artifact task forces a *new* example (mine: `(3w+1)²`), which worked. |
| Communication | 4 | Checkpoint's "no 'slope' allowed" constraint directly rehearses the colleague-explanation goal; teaching-task item asks the learner to teach a colleague. Would be 5 with `tanh` given one plain sentence. |
| Exercise quality | 5 | Clear inputs (function, start point, three η values), stated runtime (Python 3.12, stdlib, <1 s), observable success criteria, instructive wrong path (sign error) named in grading notes. |

## Confusion log
1. Location: Key concepts §2, square rule `\(\tfrac{d}{dw}u^2 = 2u\,u'\)`.
   - Expected understanding: a rule I can apply mechanically after §2.
   - Observed problem: the `u′` factor appears before the chain rule is
     taught; I had to take it on faith for two sections.
   - Likely misconception: thinking `d/dw u² = 2u` and the `u′` is a typo —
     which would give the wrong exercise answer if `u` were anything but `w`.
   - Suggested revision: one sentence ("the extra `u′` is the chain rule
     arriving early — §4 explains it") or defer the square rule to §4.
2. Location: Key concepts §4, first use of `tanh(3w)`.
   - Expected understanding: what the outer function is before I must
     differentiate it.
   - Observed problem: `tanh` is never described — no formula, graph, range,
     or one-line "squashing curve" characterization. The derivative
     `1 − tanh²` is asserted as standard and verified numerically, but the
     function itself is a black box.
   - Likely misconception: treating `tanh` as arbitrary notation rather than
     an S-shaped curve that goes flat for large `u` (which is precisely why
     the outer slope is tiny at `u = 4.5` — the flattening is the point).
   - Suggested revision: one sentence + pointer to a figure of `tanh`, e.g.
     "tanh is an S-shaped curve that squashes any input into (−1, 1) and is
     almost flat once |u| is large."
3. Location: Exercise step 1, "Copy the walking loop from
   `code/l01_derivative.py`".
   - Expected understanding: the loop source is available to copy.
   - Observed problem: the chapter shows only the script's *output tables*;
     the loop's source never appears. I wrote the loop from the §5 formula
     `w_next = w − 0.1·f′(w)` instead, which worked, but the instruction
     points at code the student cannot see.
   - Likely misconception: student believes they missed a code listing.
   - Suggested revision: either show the 6-line loop in the lesson or reword
     to "write the loop from the update rule in §5."
4. Location: Checkpoint 1 answer (`<details>`).
   - Expected understanding: confirmation my answer was complete.
   - Observed problem: none — my answer matched the "strong answer" on both
     sensitivity and urgency. No issue; logged as a positive signal.

## Student-produced artifact
Written before scoring, at `reviews/scratch/artifact-derivative-explanation.md`
(≈500 words): derivative as "output change per tiny dial turn, measured at one
exact setting"; pipeline example with two multiplier stages (3 and 0.2)
showing 0.1 → 0.3 → 0.06, i.e. 3 × 0.2; self-computed worked example on
`output(w) = (3w+1)²` at `w = 2`: inner multiplier 3, outer multiplier `2u = 14`,
product 42, verified by secant measurement (42.09 at h = 0.01 → 42.0009 at
h = 0.0001, script-checked); limitations: locality (multipliers change with
the setting) and millions of dials at once. Self-assessment against criteria:
followable by a non-calculus colleague (yes — no unexplained jargon);
arithmetic correct (script-verified); jargon defined; one limitation stated
(locality) — meets the brief.

## Study goal progress
- Criterion 1 (neuron computes / non-linearity): advanced indirectly —
  `tanh`'s flatness and the chain rule groundwork are here, but the neuron
  itself is Lesson 02–03.
- Criterion 2 (loss + gradient descent): advanced — "derivative = which way
  and how urgently" plus the descent-vs-climb sign rule and the η trade-off
  give the vocabulary; full treatment is Lessons 03–04.
- Criterion 3 (backprop by hand; backprop ≠ gradient descent): groundwork
  laid — the chain rule as product of stage slopes and the explicit
  "applied backward through a network it becomes backpropagation (Lesson 05)"
  pointer. The distinction itself is later.
- Criterion 4 (generalisation): not addressed here, as the outline intends.

## Misconceptions and unanswered questions
- My own residual question, answerable in later chapters: *why* is `tanh`
  used as an activation at all, given it crushes large inputs to nothing?
  The lesson seeds this ("small slopes multiply into smaller ones") but a
  student could leave thinking `tanh` is a strange arbitrary choice.
- No unresolved questions about the derivative, power rule, chain rule, or
  the descent update remained after the chapter + exercise.

## Confidence and limitations
High confidence on arithmetic, code, and exercise fidelity (all independently
executed and matched). I am role-playing the persona as a working developer,
so "rusty calculus" is simulated, not lived; a real rusty learner may hit
harder friction at the limit notation (`lim h→0`), which the lesson mitigates
by anchoring everything in measurable secant slopes first. MathJax rendering
was verified by HTTP serving, not a screenshot of a real browser window.

## Gate decision
- **PASS** — the learner can state the chapter's purpose and prerequisites,
  completed the exercise with an output identical to the reference, produced
  an accurate transfer artifact, and all claims, code, figures, and links
  passed checks over HTTP; the three logged frictions (undefined `tanh`,
  early `u′`, "copy the loop" pointer) are clarity improvements, not
  accuracy, prerequisite, rendering, or exercise defects.

## Improvement backlog
| Priority | Finding | Rationale | Suggested revision | Re-review required? |
|---|---|---|---|---|
| Medium | `tanh` never described | Flattening of `tanh` is the very reason the outer slope is tiny; an undefined function hides the mechanism | One-sentence description + small figure of the S-curve in §4 | No — does not change objectives or core explanation |
| Low | Square rule stated before chain rule | `u′` factor unexplained at first sight | Forward-reference sentence or move the rule to §4 | No |
| Low | "Copy the walking loop from `code/l01_derivative.py`" but the loop is never shown | Student may think they missed a listing | Show the loop or reword to "write the loop from §5's update rule" | No |
| Low | No student-visible note that the exercise's `exercises/l01_descent_log.py` lives at the topic root, while the reviewer must scratch elsewhere | Brief-level, not student-facing | N/A (brief artifact) | No |

## Recommendation
- Proceed to next chapter (Lesson 02), with the three backlog items folded
  into a routine content pass; no re-review required for them.
