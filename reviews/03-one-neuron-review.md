# Student review — Lesson 02, One neuron, one decision

## Reviewer
- Independence: subagent (fresh agent session; did not author the chapter).
- Started with: jas coding-agent session, acting on the reviewer brief only
  (`reviews/02-one-neuron-brief.md`).
- Context given: the brief, the chapter-01 review (as the report-structure
  template), and HTTP access to the served site. The topic's Markdown lesson
  sources, `outline.md`, and earlier reviews were NOT read.
- Exercise discipline: hand arithmetic done BEFORE opening anything under
  `exercises/`; `exercises/02-answer-key.md` (rendered) and
  `exercises/solutions/l02_emails.py` were opened only after my attempt was
  complete and self-recorded.
- Scratch files (all mine, created this session):
  - `reviews/scratch/l02/mock-student-notes-jas2.md` — checkpoint answers,
    hand arithmetic, self-grading
  - `reviews/scratch/l02/my_verify.py` — my edited copy of the chapter script
    for the two exercise emails
  - `reviews/scratch/l02/artifact-one-neuron-jas2.md` — the performance
    artifact (~450 words)
- HTML reviewed over HTTP at `http://localhost:8800/lessons/02-one-neuron.html`
  (server already running; MathJax rendered normally), 2026-12-15.

## Persona and task
- Profile: developer / technical professional; comfortable Python; rusty
  calculus; vague vectors/matrices; no ML background. Self-study, 45–60 min
  sessions. No GPU; pencil-and-paper + tiny CPU scripts welcome.
- Study goal: explain how a neural network learns — single neuron through
  loss, gradient descent, backprop, training, generalisation — in own words
  with a worked numeric example, to non-specialist colleagues.
- This chapter is the primary source for success criterion 1 (what a neuron
  computes) and previews criterion 2 (loss/gradient descent).
- Prior state: completed Lesson 01 (derivative as local sensitivity, chain
  rule, tanh as an S-curve squashing into (−1,1), gradient descent
  foreshadowed).

## Scores
| Category | Score | Evidence |
|---|---:|---|
| Orientation | 5 | Objectives (4, all verifiable), prerequisites (Lesson 01 named with its content), time (~1 h), and "why this lesson comes second" all up front; forward links to Lessons 03–05 are explicit. |
| Conceptual clarity | 5 | Neuron = weighted sum + bias → activation, each part named; derivative-0-almost-everywhere vs. snap-at-one-point argued from the actual nudge/sweep numbers; the dimmer analogy is given AND its break-points stated ("what matters is not dimmer-like shape but a usable derivative almost everywhere"). tanh's Lesson-01 description is recalled at first use. |
| Progression | 4 | Clean arc: motivating scenario → arithmetic → worked example → two activations → why the hard switch can't learn → the activation's job → analogy/trade-off → checkpoint → exercise → summary → next step. One wrinkle: the nudge table (§3) presents the change "+0.0501" without noting that 0.0501/0.1 ≈ 0.5 is the derivative, i.e. Lesson 01's "how urgently" is implicit, not named. |
| Accuracy | 5 | Every number I checked is right: z = +1.40, tanh values (0.8854, 0.9354, sweep column, 0.9837 in the answers), exercise values (−1.20/−0.8337; −0.20/−0.1974). `code/l02_neuron.py` output matches the lesson's tables digit-for-digit. History claims (McCulloch–Pitts 1943, Rosenblatt 1958, the "stalled twenty years" framing) match the cited references' standard account. |
| Cognitive load | 5 | One idea per section; tables carry the arithmetic; the checkpoint asks for a 60-second spoken answer before the details block; the exercise's hand-check hint gives a safe on-ramp. No jargon used before definition ("bias", "parameters", "activation" all defined at first use). |
| Application | 5 | Exercise is runnable with stated runtime (Python 3.10+/3.12, stdlib, well under 1 s — true), has a predict-first step, and observable success criteria that my run met. My independent verification script matched the answer key's reference numbers to shown precision (one knife-edge case, see confusion #3 — floating point, not authoring error). |
| Transfer | 4 | The lesson generalises ("what matters is a usable derivative almost everywhere", ReLU pointer, trade-off framing), and the artifact task forced new numbers, which worked. Held back from 5: transfer to *layers* is deferred entirely to the next-lesson pointer; a student may finish unsure why one neuron alone is insufficient (the lesson states "draws one straight-line boundary" without a concrete failing case). |
| Communication | 5 | Checkpoint rehearses the colleague-explanation goal directly (60-second spoken answer, then teach-a-colleague task with a comprehension check for the colleague's answer). Trade-offs are stated as trades, not oversell. |
| Exercise quality | 5 | Clear inputs, hand-check values given in the lesson itself, a predict-then-verify structure, grading notes that name two specific wrong paths (both of which I had to actively reason past — good distractor design), and a separate reference script with its measured output. |

## Confusion log
1. Location: §2 worked example, table + prose.
   - Expected understanding: follow the arithmetic and both activations.
   - Observed problem: none — first full read produced no forced inference.
     The step table's "Bias + (−1.5) → −1.50" row could read as if the bias
     value itself were −1.50 *of* something; a micro-nit only.
   - Logged as a positive signal.
2. Location: §3, the nudge table ("hard step 1.0 → 1.0, change 0"; "tanh
   0.8854 → 0.9354, change +0.0501").
   - Expected understanding: connect the +0.0501 to Lesson 01's derivative
     ("which way, how urgently").
   - Observed problem: the connection is left implicit; I had to make the
     inference that 0.0501 per 0.1 of nudge ≈ the local slope (tanh′(1.4) ≈
     0.5, so 0.1 × 0.5 ≈ 0.05). A student rusty on Lesson 01 may just see
     "tanh moved a little" and miss that this number *is* the derivative the
     whole scheme runs on.
   - Likely misconception: treating the change column as trivia rather than
     as the measurable derivative.
   - Suggested revision: one sentence after the table: "that +0.0501 per 0.1
     of nudge is the derivative from Lesson 01, measured instead of
     computed."
3. Location: Exercise, step 3 verification (and the answer key's reference
   numbers).
   - Expected understanding: my run reproduces the reference numbers.
   - Observed problem: my edited copy printed step = 1.0 for Email B's nudged
     z where the answer key says 0 (strict rule "1 if z > 0"). Both z values
     are "0.00" to the printed precision; the real values are +5.55e-17
     (mine, bias-last summation) vs −2.22e-16 (reference script's summation
     order). Same maths, opposite hard-step output. The lesson's own sweep
     table uses the exact-zero case too, so the knife edge is central, not
     incidental.
   - Likely misconception: a student hit by this concludes they got the
     exercise *wrong*, when the discrepancy is floating-point summation
     order meeting a strict inequality exactly at the cliff.
   - Suggested revision: one sentence in the exercise or answer key: "if your
     nudged B prints step = 1.0 instead of 0, you are exactly on the cliff —
     floating-point summation order decides which side of the strict `>` the
     last bits land on; the tanh number (+0.0000) is the meaningful one."
4. Location: `code/l02_neuron.py`, sweep section (§3's figure alternative).
   - Expected understanding: the sweep demonstrates "flat 0, then a cliff
     to 1".
   - Observed problem: the summary line says "step: flat 0, then a cliff to
     1" but every row of the printed sweep shows step(z) = 1.0 (z ranges
     +0.80 to +2.00; the cliff is never inside the swept range). The lesson's
     figure text alternative ("the table and sweep output above") therefore
     promises a demonstration the output doesn't contain. I verified the
     cliff exists (z < 0 → 0; my Email A), but a student reading only the
     script output never sees step = 0.
   - Likely misconception: "the step function's output is always 1 in this
     regime; the cliff is a fable."
   - Suggested revision: extend the sweep range down to z < 0 (e.g. w₁ from
     0.0 or 0.1), or change the summary line to "here z stays positive, so
     step stays 1 — the cliff sits at z = 0, below this sweep."
5. Location: §4 trade-off → Checkpoint transition.
   - Expected understanding: smooth segue.
   - Observed problem: minor — "Lesson 03's loss, Lesson 04's threshold or
     comparison" appears before any statement that the *loss* is the thing
     that will replace the verdict as the training signal. The sentence is
     comprehensible but presumes the reader has already accepted that
     "something must interpret the confidence". Not blocking.

## Student-produced artifact
Written before scoring, at `reviews/scratch/l02/artifact-one-neuron-jas2.md`
(~450 words): "what a neuron computes, and why smoothness makes it trainable"
for a non-specialist colleague. Meeting-invite scenario; my own numbers —
weights (0.4, 0.2, 0.7), bias −1.3, email (2, 1.5, 1) → z = 0.8 + 0.3 + 0.7 −
1.3 = +0.50, step = 1 ("certain"), tanh = 0.4621; a second invite (1, 0, 0) →
z = −1.10, step 0, tanh = −0.8005; nudge w₁ +0.1 → z = 0.70, tanh = 0.6044
(all script-verified with `python3 -c`). Honest limitation: tanh is nearly
flat for large |z| so lopsided cases learn slowly, plus the ReLU trade and the
"confidence needs a downstream interpreter" cost. Self-assessment: followable
by a non-ML colleague (no undefined jargon — weighted sum, bias, parameters,
activation all defined in-text); arithmetic correct (verified); limitation
stated. Meets the brief's criteria.

## Study goal progress
- Criterion 1 (what a neuron computes / why layers can represent non-linear
  functions): the neuron half — ADVANCED strongly. I can now define and
  compute the neuron, both activations, and the trainability argument, and my
  artifact demonstrates the explanation to a colleague. The non-linearity /
  layers half is explicitly Lesson 03.
- Criterion 2 (loss + gradient descent): previewed only, as designed — the
  lesson names the dependency ("the property the whole training scheme of
  Lessons 04–05 depends on") and the trade-off section sets up the loss as
  the interpreter of the confidence. No loss definition yet, matching the
  outline's intent.
- Criterion 3 (backprop by hand): groundwork only — "Lesson 05's
  backpropagation is nothing but the chain rule pushing derivatives backward
  through these smooth pieces" is a clear pointer; nothing derived here, as
  intended.
- Criterion 4 (overfitting/generalisation): not addressed, as intended.

## Misconceptions and unanswered questions
- Residual question (later chapters answer it): *where does the number that
  says "better or worse" come from?* The lesson says the loss will interpret
  the confidence but never shows even a placeholder of what "better" means
  numerically. A student could leave Lesson 02 able to run the neuron but
  unable to say what training is steering *toward*. The next-lesson pointer
  ("introduces the number that makes training possible to steer") manages
  this expectation correctly, so this is a note, not a defect.
- Residual question: why tanh and not plain sigmoid (0,1)? The lesson
  acknowledges ReLU but never says why tanh specifically is chosen for the
  teaching example (symmetry around 0 is the likely reason). Minor; the
  argument does not depend on the choice.
- One prior misconception corrected by this chapter: after Lesson 01 I could
  have believed "a derivative near zero is bad" universally; this lesson
  shows the flatness of tanh *far from the bend* is benign while the flatness
  of the step *everywhere* is fatal — "usable derivative almost everywhere"
  is the precise criterion, not "steep is good".

## Confidence and limitations
High confidence on arithmetic, code fidelity, and exercise fairness — all
independently executed (`code/l02_neuron.py`, my edited copy, and the
reference solution; the floating-point discrepancy was diagnosed by inspecting
the actual float values, and both summation orders are reasonable). I am
role-playing the persona: "rusty calculus" is simulated. The persona's stated
vague vectors/matrices knowledge is not stressed by this chapter (no matrices
appear), so that risk is untested here and will surface in Lesson 03.
Rendering verified over HTTP with MathJax loaded; both figure SVGs return 200
and carry detailed alt text + captions + prose text alternatives. I did not
verify the figures' *visual* correctness pixel-by-pixel (I checked the alt
text against the sweep data, which is consistent). A real browser screenshot
review was not performed.

## Gate decision
- **PASS** — the chapter delivers its objective: I can now define a neuron,
  compute it by hand for hard and smooth activations, and explain — with my
  own worked example — why the hard switch is untrainable and the smooth one
  is. Exercise attempted blind, matched the reference to shown precision, and
  the two named wrong paths were genuinely avoided only by doing the
  arithmetic carefully (good exercise design). Both figures render with alt
  text, captions, and prose alternatives over HTTP. The four logged findings
  (implicit derivative link in the nudge table, the floating-point knife edge
  at z = 0, the sweep's summary line describing a cliff its own table never
  shows, and the minor transition into the checkpoint) are clarity/robustness
  improvements, not accuracy, prerequisite, exercise, or rendering defects.

## Improvement backlog
| Priority | Finding | Rationale | Suggested revision | Re-review required? |
|---|---|---|---|---|
| High | `code/l02_neuron.py` sweep summary says "step: flat 0, then a cliff to 1" while every sweep row prints step = 1.0 | The lesson's figure alternative points to this output as its text version; the cliff the argument depends on is never shown by the artefact claiming to demonstrate it, inviting the misconception that the step is always 1 here | Sweep from w₁ = 0.1 (z goes negative → step 0 appears) or reword the summary line to say the swept range stays above the cliff | No — script/figure-alternative wording fix |
| High | Email-B nudged step flips to 1.0 in some summation orders (mine) but 0.0 in the reference's, both at printed z = +0.00 | Strict `>` at the exact cliff + floating-point makes the exercise's "verify" step implementation-dependent; a student will believe they got it wrong | One sentence in the exercise/answer key naming the knife edge and pointing to the tanh number as the meaningful one | No |
| Medium | Nudge table's "+0.0501" is never linked to "this is the derivative, measured" | Lesson 01's whole point was the derivative as which-way/how-urgently; the connection is the bridge between the two lessons and is left implicit | One sentence after the nudge table naming the quotient as the measured derivative | No |
| Low | §4 trade-off sentence presumes the reader has accepted "something downstream must interpret the confidence" | Minor forward-promise before the loss exists | Reorder to end on "Lesson 03 will supply the interpreter — the loss" | No |
| Low | §2 table's bias row could read as if −1.50 were a value of the bias "contribution" rather than the bias itself | Micro-nit; the worked line disambiguates | Optional wording tweak | No |

## Recommendation
- Proceed to Lesson 03, folding the two High items (sweep range/wording, and
  the floating-point knife-edge note) into a routine content pass; no
  re-review required for any backlog item.

**Gate decision: PASS** — objectives delivered and verified end-to-end; the
logged findings are clarity/robustness fixes, none of which block the
learner.
