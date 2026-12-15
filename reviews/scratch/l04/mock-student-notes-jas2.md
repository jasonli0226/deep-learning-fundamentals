# Lesson 04 scratch notes — mock student (jas2)

Reading order followed: lesson start → §1 → checkpoint 1 (answered before end-answers)
→ §2 worked example (recomputed by hand) → §3 loss table (recomputed by hand)
→ §4 → checkpoint 2 (answered before end-answers) → §5 → summary → self-check
(attempted all 4 before opening the details block) → exercise (all 4 tasks by
hand BEFORE opening exercises/04-answer-key).

## Checkpoint answers written BEFORE reading the end-of-lesson answers

**Checkpoint §1 (what makes XOR unrepresentable by one weighted sum?):**
My answer: one weighted sum + tanh responds monotonically to each input — turning
a weight up moves the output the same way for ALL input values, and the single
bend is at one fixed place (z = 0). So it can only carve one straight boundary:
"high when x1 big AND x2 big" style regions. XOR needs high at (0,1) and (1,0)
but low at (0,0) and (1,1) — the answer depends on the *combination* (whether
the inputs disagree), which no single weighted sum can express because you can't
make x1 matter positively in one corner and negatively in another with one set
of weights.

**Checkpoint §2 (why must the loss be smooth in the parameters?):**
My answer: because training is literally "nudge a parameter, see which way and
how urgently the loss moved" (Lesson 02/03 machinery). If the loss were flat in
some direction, the nudge gives no information (like the step function: derivative
zero almost everywhere); if it were discontinuous, a tiny nudge could jump the
loss unpredictably, so a small measured change wouldn't tell you about nearby
weights. Smoothness is what makes "which way and how urgently" a well-posed,
measurable question — same property we demanded of the activation.

## Worked example, recomputed by hand (before running the script)

x1 = 3.0, x2 = 2.0
- z1 = 0.6×3.0 − 0.4×2.0 = 1.8 − 0.8 = +1.00 ✓ (lesson: +1.00)
- h1 = tanh(1.00) = +0.7616 ✓
- z2 = −0.3×3.0 + 0.5×2.0 + 0.2 = −0.9 + 1.0 + 0.2 = +0.30 ✓
- h2 = tanh(0.30) = +0.2913 ✓
- y = 1.0×0.7616 + 0.8×0.2913 + 0.1 = 0.7616 + 0.23304 + 0.1 = +1.0946 ✓

## Loss table, recomputed by hand

Email 2: x1 = 0, x2 = 1
- z1 = 0 − 0.4 = −0.40 → h1 = tanh(−0.4) = −0.3799
- z2 = 0 + 0.5 + 0.2 = 0.70 → h2 = tanh(0.7) = +0.6044
- y = 1.0×(−0.3799) + 0.8×0.6044 + 0.1 = −0.3799 + 0.48352 + 0.1 = +0.2036
  (lesson prints +0.2035 — rounding, fine)
- error = 0.0946 → sq 0.008949 → 0.0090 ✓
- error = 0.2035 → sq 0.041412 → 0.0414 ✓
- MSE = (0.0090 + 0.0414)/2 = 0.0252 ✓

## Self-check attempts (before opening the details block)

1. Not a contradiction: each hidden neuron gets its own weights, so each computes
   its own reading of the same inputs. Disagreement is the mechanism — the output
   neuron then weighs the two readings (1.0 vs 0.8). The extra expressiveness
   lives exactly in the two readings being different.
2. Raw errors: Email 1's +0.0946 is SMALLER than Email 2's +0.2035 (the question's
   "which error is larger in raw terms" → Email 2's). Squaring makes both
   non-negative on one scale so they can be averaged; without that, a +0.2 and a
   −0.2 could cancel to a zero mean while the model is wrong twice.
3. Both the lesson's §4 code block and the script say the upward nudge (1.0 →
   1.1) made the batch loss RISE (+0.0031). So naively the downward nudge would
   help. But the exercise's task 3 says "the nudge table shows the loss falling
   when the h1-output weight rises" — that contradicts the script. And the
   self-check answer 3 says the script measures the upward nudge as a *fall* of
   0.0050 — also contradicting the script's actual +0.0031 rise. I trust the
   script (run it): the upward nudge makes the batch loss RISE. HOLDING final
   judgement until the answer key — the tension between "helps Email 3 locally"
   and "hurts the batch" still needs computing, and I've done that in Task 3
   below.
4. Minsky & Papert's theorem is about ONE-layer, LOCAL perceptrons. A hidden layer
   breaks "one-layer": the output neuron's inputs are other neurons' outputs, so
   the computed function is a composition, not a single weighted sum of raw inputs.

## Exercise — all four tasks done by hand BEFORE the answer key

### Task 1: third email, x1 = 1.0, x2 = 3.0 (long and clean)

Sign guess BEFORE computing (the lesson asks for it): long email (x2 = 3.0, length
dominates), only mildly suspicious words (x1 = 1.0). h1 reads "suspicious up,
length down" so h1 goes negative; h2 reads "length up, suspicious down" so h2 goes
strongly positive. The output weighs h1 at 1.0 and h2 at 0.8, plus bias +0.1.
Hmm — h1 will be around tanh(0.6 − 1.2) = tanh(−0.6) ≈ −0.54, h2 ≈ tanh(−0.3+1.5+0.2)
= tanh(1.4) ≈ 0.88. y ≈ −0.54 + 0.71 + 0.1 ≈ +0.27. My guess: POSITIVE (small),
which for a clean email against target 0 is the wrong side, but it is what the
weights give.

By hand:
- z1 = 0.6×1.0 − 0.4×3.0 = 0.6 − 1.2 = −0.60
- h1 = tanh(−0.60) = −0.5370
- z2 = −0.3×1.0 + 0.5×3.0 + 0.2 = −0.3 + 1.5 + 0.2 = +1.40
- h2 = tanh(1.40) = +0.8854
- y = 1.0×(−0.5370) + 0.8×0.8854 + 0.1 = −0.5370 + 0.70832 + 0.1 = +0.2713
  → prediction POSITIVE (+0.2713), as guessed.

### Task 2: squared error and three-example batch loss

Target 0.0, prediction +0.2713 → error = +0.2713, squared = 0.073604 → 0.0736.
Batch loss = (0.008949 + 0.041412 + 0.073604)/3 = 0.123965/3 = 0.041322 → 0.0413.

### Task 3: third email only, weight on h1 at 1.0 vs 1.1

At 1.1: y' = 1.1×(−0.5370) + 0.8×0.8854 + 0.1 = −0.5907 + 0.70832 + 0.1 = +0.2176.
Squared error: 1.0 → 0.0736; 1.1 → 0.047349 → 0.0473.
The nudge LOWERS this email's squared error (0.0736 → 0.0473): the nudge HELPS
locally. (Makes sense: the prediction is too high, and h1 is negative, so raising
h1's weight pulls the prediction down toward 0.)

### Task 4: one sentence on the tension

The nudge helps this email but hurts the batch total, which foreshadows that
training on batches steers by the average effect — no single example's interest
decides the direction, so individual examples can be sacrificed to the batch
average. (After the answer key: this is the expected core, and I had it; the
key adds that *two of three* examples locally improve while the batch still
rises because Email 1's worsening dominates — a sharper version than mine.)

## Self-grading against the answer key (opened only now)

- Task 1: full marks pattern — argued guess BEFORE computing (I guessed
  positive, argued from the weights), computed +0.2713 = key's exact value,
  reconciliation given (h1's negative opinion lost to h2 + bias). Key says
  either sign is fine if argued. FULL CREDIT.
- Task 2: 0.0736 and 0.0413 both match the key to 4 d.p. (my 0.041322). FULL.
  Note: the key's grading-notes bullet mentions accepting "0.0619 with
  intermediate 0.1858/3" — those numbers match NOTHING in the key's own
  reference values (they look like leftovers from an older version of the
  exercise); a student carrying 2 d.p. would be confused by that bullet.
- Task 3: mine matches the key exactly (0.0736 → 0.0473, helps locally). FULL.
  But the exercise's premise sentence and self-check answer 3 contradict the
  actual nudge direction (see confusion log #2/#3).
- Task 4: mine captures the average-vs-individual point the key's grading note
  accepts ("the average can move against an individual example / batches
  decide"). Key adds the "two of three improve" detail. FULL CREDIT.

Overall: 4/4 tasks correct; exercise achievable blind in ~20–25 min.
