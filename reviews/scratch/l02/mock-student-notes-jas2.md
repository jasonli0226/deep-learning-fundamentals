# Mock-student scratch — Lesson 02 (fresh session; own filenames to avoid prior reviewer files)

## Checkpoint answers (written BEFORE comparing with the details block)

Q1. What does a neuron compute, and what does the activation contribute?
A neuron takes the inputs, multiplies each by a weight (how much that input
matters), adds the weighted results together with a bias (a baseline score), and
pushes that score through an activation function. The activation's job is to
shape the raw, unbounded score into the output form we want — bounded, smooth —
and crucially to keep a usable derivative so the neuron can be trained by
nudging. With a smooth activation the output is a confidence/degree, not a
verdict.

## Exercise — hand arithmetic (before running anything)

Weights w = (0.5, 0.3, 0.8), bias b = −1.5.

Email A (innocent): x = (0.0, 1.0, 0.0)
z = 0.5×0.0 + 0.3×1.0 + 0.8×0.0 + (−1.5)
  = 0 + 0.3 + 0 − 1.5 = −1.20
hard step: z ≤ 0 → 0 → "not spam"
tanh(−1.2): tanh(1.2) = (e^2.4 − 1)/(e^2.4 + 1); e^2.4 ≈ 11.0232 →
(10.0232)/(12.0232) ≈ 0.8337 → tanh(−1.2) ≈ −0.8337

Email B (borderline): x = (2.0, 1.0, 0.0)
z = 0.5×2.0 + 0.3×1.0 + 0.8×0.0 − 1.5 = 1.0 + 0.3 − 1.5 = −0.20
hard step: −0.20 ≤ 0 → 0 → "not spam" (but only just)
tanh(−0.2) ≈ −0.1974 (tanh(u) ≈ u for small u)

Prediction before running — nudge +0.1 to w1 (Δz = 0.1×x1):
- Email A: x1 = 0.0, so z is unchanged (−1.20). Hard-step output does NOT
  change. Neither activation moves.
- Email B: Δz = 0.1×2.0 = +0.2, so z: −0.20 → 0.00. Exactly at the cliff.
  Under the lesson's rule "1 if z > 0, else 0", z = 0.00 is still 0, so the
  hard-step output does not flip YET — but any further nudge (or +0.10001)
  flips it 0 → 1. tanh moves only from −0.1974 to 0.0000.

So my predicted answer to "for which email does the nudge change the hard-step
output?": strictly NEITHER — A because its z is frozen (x1 = 0), B because the
nudge lands exactly on the threshold, which the "z > 0" rule still calls 0. B
is the dangerous one: it is one hair's width from flipping.

Two sentences for the borderline email (to write in the artifact/report):
For Email B the smooth activation says "−0.197 — essentially undecided, a hair
against spam", which is honest; the hard switch says a flat "0, not spam" with
no hint that a two-tenths nudge of one weight would flip it to "spam". The
smooth output is continuous, so training can see how close the decision is and
in which direction to push; the hard switch's output carries no such gradient
information until the instant it snaps.

## Verification script results (after editing a copy — see my_verify.py)
My run: A: z −1.2000, step 0.0, tanh −0.8337; nudge: unchanged (x₁=0).
B: z −0.2000, step 0.0, tanh −0.1974; nudge +0.1: z +0.0000, step 1.0, tanh
+0.0000.
Matches the answer key's reference numbers to the shown precision EXCEPT the
hard-step after-nudge for B: key says step 0 → 0 ("z = 0.0 exactly"), my run
says step 1.0. Cause found: floating-point. B's z is −0.19999999999999996
(bias-last summation in my script) vs −0.20000000000000018 in the reference
script's summation order; z + 0.1·x₁ = +5.55e-17 in mine (z>0 → step 1) vs
−2.22e-16 in the reference (step 0). Both are "z ≈ 0"; the strict `>`
comparison makes the outcome implementation-dependent. Logged as confusion #3.

Chapter's own script `python3 code/l02_neuron.py`: output matches the lesson's
tables and sweep digit-for-digit. BUT the sweep's summary line says
"step: flat 0, then a cliff to 1" while every printed row shows step(z) = 1.0
(z never goes below +0.80 in the sweep). The cliff is described but never
shown by the script it claims to demonstrate — logged as confusion #4.

## Self-grading against the answer key's grading notes
- Hand values: match the key's tables exactly (A: −1.20, 0, −0.8337; B: −0.20,
  0, −0.1974).
- Step-2 prediction: I predicted "strictly neither flips on the first nudge;
  B is one hair's width from flipping." The key's stated wrong paths are
  (a) predicting neither flips because you missed x₁=2 doubling B's nudge, and
  (b) predicting B flips on the first nudge because you missed the strict >
  and the exact-zero landing. My answer anticipated BOTH: I explicitly
  computed Δz = 0.1×2 = +0.2 for B (avoiding (a)) and applied the strict >
  (avoiding (b)), but added the observation that B lands exactly on the cliff,
  which the key confirms and then shows the clean flip with a +0.2 nudge.
  Grade: strong pass; my "neither, but B is unstable" is the key's own
  conclusion plus the knife-edge caveat.
- Two sentences for step 4: written (see notes above) — names the flip as the
  cliff, and the smooth output as an honest "I don't know". Matches the key's
  strong answer in substance.
