# Lesson 04 — Answer Key

**Exercise:** "Read the loss like a trainer" (`lessons/04-layers-and-loss.md`).
Reference script: `code/l03_network_forward.py` (standard library only; run from the topic folder).

## Reference values from the script

Batch already in the script: Email 1 \((x_1, x_2) = (3.0, 2.0)\), target 1.0; Email 2 \((0.0, 1.0)\), target 0.0. The script's own output is the source of truth for these:

- Email 1: \(y = +1.0946\), squared error 0.0090
- Email 2: \(y = +0.2035\), squared error 0.0414
- Two-example batch loss: \(L = 0.0252\)
- Nudge (output weight on \(h_1\), \(1.0 \to 1.1\)): \(L\) rises to 0.0283, a change of +0.0031 (the nudge hurts on this batch).

## Task 1 — forward pass for Email 3, \((x_1, x_2) = (1.0, 3.0)\)

Guess first: the email is *long and clean* — low on suspicious words, high on length. \(h_1\)'s reading (words up, length down) should be pushed *down* by the length term; \(h_2\)'s reading (length up) should be pushed *up*. Since the output weighs \(h_1\) more heavily (1.0 vs 0.8), expect a **negative** prediction.

| step | computation | value |
|---|---|---|
| \(z_1\) | \(0.6 \times 1.0 - 0.4 \times 3.0\) | \(-0.60\) |
| \(h_1\) | \(\tanh(-0.60)\) | \(-0.5370\) |
| \(z_2\) | \(-0.3 \times 1.0 + 0.5 \times 3.0 + 0.2\) | \(+1.40\) |
| \(h_2\) | \(\tanh(1.40)\) | \(+0.8854\) |
| \(y\) | \(1.0 \times (-0.5370) + 0.8 \times 0.8854 + 0.1\) | **\(+0.2713\)** |

The guess was wrong in sign: \(y = +0.2713\) is *positive*. \(h_1\)'s negative opinion lost to \(h_2\)'s positive one plus the output bias. A good student guess can be either sign — the point of task 1 is that the guess must be *argued from the weights*, not felt.

## Task 2 — squared error and the three-example batch loss

Target 0.0, prediction \(+0.2713\): error \(= +0.2713\), squared error \(= 0.2713^2 = \mathbf{0.0736}\) (4 d.p.).

Three-example batch:

$$L_3 = \frac{0.0090 + 0.0414 + 0.0736}{3} = \frac{0.1240}{3} = \mathbf{0.0413}$$

Check with the script: temporarily add `((1.0, 3.0, 0.0))` to the `batch` list and confirm \(L \approx 0.0413\). Note the loss got *better* when the third email was added (Email 3 is well predicted) — the batch loss is a property of the batch, not a score that should improve with batch size.

## Task 3 — local effect of the nudge on Email 3

At weight 1.0: \(y = 0.2713\), target 0.0, squared error **0.0736**. At weight 1.1 the prediction becomes

$$y = 1.1 \times (-0.5370) + 0.8 \times 0.8854 + 0.1 = -0.5907 + 0.7083 + 0.1 = +0.2176$$

so the squared error is \(0.2176^2 = \mathbf{0.0473}\).

**Locally the nudge helps** — squared error drops from 0.0736 to 0.0473. Email 2 and Email 3 both want \(h_1\)'s opinion weighted *lower*; only Email 1 (the actual spam, which \(h_1\) reads correctly) wants it higher, and its vote wins the batch total.

## Task 4 — the tension

The batch loss *rises* under the nudge (+0.0031) even though two of the three individual examples *locally improve* under the same nudge (Email 2: 0.0414 to 0.0274; Email 3: 0.0736 to 0.0473): Email 1's worsening dominates the average. Training on a batch optimizes the *average*, not each example, so a step that helps most examples can still be the wrong step overall — and vice versa. (Foreshadowing: this is why training runs many passes over the data, and why batch composition — Lesson 05's stochasticity — matters rather than being an implementation detail.)

## Grading notes

- Task 1: full credit requires the argued sign guess *before* the computation and an explicit reconciliation if the guess was wrong. A bare correct number without the guess is half credit — the guessing step is the "read the loss like a trainer" skill.
- Task 2: accept 0.0413 with 4 d.p. of intermediate values (0.1240/3); a student who carries 2 d.p. throughout gets 0.041 — fine, flag nothing.
- Task 3: the expected wrong answer is "hurts, because the batch loss fell." That answer is *inconsistent with the computed numbers* and earns little credit; the right move is to compute locally and notice the disagreement.
- Task 4: any sentence to the effect of "the average can move against an individual example / batches decide, not examples" earns full credit. This question is deliberately forward-looking; precision is not expected.
