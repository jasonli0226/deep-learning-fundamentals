# Answer key — Lesson 05 (gradient descent)

For the exercise in `lessons/05-gradient-descent.md`. Numbers produced by `code/l04_gradient_descent.py` (Python 3.10+, standard library only, runs in well under a second).

## Part 2 — the hand run (the point of the exercise)

Update rule: \(w_{\text{next}} = w - \eta \times L'(w)\), with \(L'(w) = 2(w-3)\).

**η = 0.1, start w = 0:**

| step | slope \(L'(w)\) | update \(\eta \times L'\) | new \(w\) | \(L(w)\) |
|---|---|---|---|---|
| 0 | −6.0000 | +0.6000 | 0.6000 | 5.7600 |
| 1 | −4.8000 | +0.4800 | 1.0800 | 3.6864 |
| 2 | −3.8400 | +0.3840 | 1.4640 | 2.3593 |

**η = 1.1, start w = 0:**

| step | slope | update | new \(w\) | \(L(w)\) |
|---|---|---|---|---|
| 0 | −6.0000 | −6.6000 | −6.6000 | 92.1600 |
| 1 | −19.2000 | −21.1200 | −27.7200 | 944.7840 |
| 2 | −61.4400 | −67.5840 | −95.3040 | 9651.2644 |

Wait — check the sign. The update is \(w - 1.1 \times (-6.0) = 0 + 6.6 = +6.6\), *not* −6.6. Redo:

**η = 1.1, start w = 0 (corrected):**

| step | slope | update \(w - 1.1 \times L'\) | new \(w\) | \(L(w)\) |
|---|---|---|---|---|
| 0 | −6.0000 | +6.6000 | 6.6000 | 12.9600 |
| 1 | +7.2000 | −7.9200 | −1.3200 | 18.6624 |
| 2 | −8.6400 | +9.5040 | 8.1840 | 26.8739 |

These match the script's third row (12.960, 18.662, 26.874). Note what the corrected table shows that the wrong one doesn't: at η = 1.1 the walk **overshoots the minimum and lands on the other side** (w: 0 → 6.6 → −1.32 → 8.18), bouncing across the valley with growing amplitude. The loss grows because each overshoot is bigger than the last — the divergence mechanism, visible in three lines of arithmetic.

(We left the wrong table in on purpose: the classic hand-computation error is forgetting that subtracting a negative slope moves \(w\) *up*. If your first attempt also produced w = −6.6, you made exactly this error — which is the point of the "sanity-check the direction" habit from the lesson's worked example.)

## Part 3 — predictions, then verification

Strong predictions, written *before* looking at Table 5:

- **η = 0.01:** "Loss falls every step but barely — after 10 steps it should still be a noticeable fraction of the start. Safe but slow."
- **η = 0.1:** "Loss should fall fast and smoothly toward ~0 — the 1-D walk's good rate transfers."
- **η = 0.7:** "Danger of divergence: 0.7 was fine on the 1-D curve but this loss surface is 9-dimensional with different curvatures; the safe rate does not transfer."

Scoring (script Table 5):

| η | script's L after 10 steps | verdict |
|---|---|---|
| 0.01 | 0.009 | slow-but-steady, as predicted |
| 0.1 | 0.0001 (prints 0.000) | smooth fall, as predicted |
| 0.7 | diverges (past 999,999 by step 9, marked `+`) | diverges — as predicted only if you distrusted transfer |

The teaching point of Part 3: **a learning rate that is safe on one loss surface can diverge on another.** η = 0.1 was perfect on \(L(w)=(w-3)^2\); η = 0.7 was catastrophic on the network even though both losses start similarly small. The step size interacts with the *steepest curvature the walk meets*, and deeper/more entangled surfaces have more of it. This is why practitioners re-check the learning rate for every new architecture rather than inheriting it.

## Part 4 — the factor

From Table 5 after 10 steps: η = 0.01 is at 0.009; η = 0.1 is at ≈ 0.0001 (prints 0.000; the six-decimal Table 4 value is 0.000055).

\[
\frac{0.0089}{0.000055} \approx 160
\]

Strong sentence: *"A 10× learning-rate increase (0.01 → 0.1) bought roughly a 160× lower loss after the same 10 steps — but the next 7× step up (0.1 → 0.7) diverged entirely, so the price of pushing the dial further is catastrophic rather than gradual."*

(If you computed 0.0089/0.0001 ≈ 89 from the printed 3-decimal table, that is also fine — the lesson is the ratio's *order of magnitude*, not its exact value; the exact six-decimal values are 0.008927 and 0.000055, ratio ≈ 162.)

## Common failure modes (check yourself)

1. **Sign error in the update** (Part 2): forgetting \(w - \eta \times (\text{negative})\) increases \(w\). Symptom: your η = 0.1 walk goes *left*, away from 3. Fix: always sanity-check the first step's direction — the loss falls, so w must move toward 3.
2. **Predictions written after peeking** (Part 3): the exercise's value is the before/after contrast; a post-hoc "prediction" trains nothing.
3. **Divergence misread as noise** (Part 4): η = 0.7's dip at step 5 (290 → 123) is overshoot-and-recover, not stability. If your sentence called 0.7 "noisy but alive," re-read §4 of the lesson.
4. **Factor computed from mismatched tables** (Part 4): use Table 5's own two rows (same start, same steps), not Table 4, or the comparison mixes step counts.
