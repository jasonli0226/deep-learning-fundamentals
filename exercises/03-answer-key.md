# Lesson 02 — Answer key

Back to [Lesson 02](../lessons/02-just-enough-calculus.md).

## Exercise: follow the derivative down

Reference solution: `exercises/solutions/l02_descent_log.py` (Python 3.10+, standard library only, well under one second).

```bash
python exercises/solutions/l02_descent_log.py
```

**Reference output** (measured 2026-12-15 with Python 3.12):

```text
eta = 0.1
step           w        L(w)       L'(w)
   0      0.0000      9.0000     -6.0000
   1      0.6000      5.7600     -4.8000
   2      1.0800      3.6864     -3.8400
   3      1.4640      2.3593     -3.0720
   4      1.7712      1.5099     -2.4576
   5      2.0170      0.9664     -1.9661
   6      2.2136      0.6185     -1.5729
   7      2.3709      0.3958     -1.2583
   8      2.4967      0.2533     -1.0066
   9      2.5973      0.1621     -0.8053
  10      2.6779      0.1038     -0.6442

eta = 1.1
step           w        L(w)       L'(w)
   0      0.0000      9.0000     -6.0000
   1      6.6000     12.9600      7.2000
   2     -1.3200     18.6624     -8.6400
   3      8.1840     26.8739     10.3680
   4     -3.2208     38.6984    -12.4416
   5     10.4650     55.7256     14.9299
   6     -5.9580     80.2449    -17.9159
   7     13.7495    115.5527     21.4991
   8     -9.8995    166.3958    -25.7989
   9     18.4793    239.6100     30.9587
  10    -15.5752    345.0384    -37.1504

eta = 0.01
step           w        L(w)       L'(w)
   0      0.0000      9.0000     -6.0000
   1      0.0600      8.6436     -5.8800
   2      0.1188      8.3013     -5.7624
   3      0.1764      7.9726     -5.6472
   4      0.2329      7.6569     -5.5342
   5      0.2882      7.3537     -5.4235
   6      0.3425      7.0625     -5.3151
   7      0.3956      6.7828     -5.2088
   8      0.4477      6.5142     -5.1046
   9      0.4988      6.2562     -5.0025
  10      0.5488      6.0085     -4.9024
```

## Interpretation (reference sentences)

- **η = 0.1:** \(w\) climbs smoothly from 0 toward 3 and \(L\) falls from 9 to 0.10 after 10 steps; the fixed step size means progress slows as the slope flattens near the minimum. Sensible: steady, stable.
- **η = 1.1:** each step overshoots the minimum and lands *farther out* on the other side; \(w\) oscillates with growing amplitude (\(0 \to 6.6 \to -1.32 \to 8.18 \dots\)) and \(L\) *increases* (9 → 345). The step size is larger than the curvature can absorb, so descent becomes divergence.
- **η = 0.01:** same direction, no overshoot, but after 10 steps \(w\) has only reached 0.55 and \(L\) is still 6.01 — a third of the way from 9 to 0 after 10 steps. Stable but slow: the step size controls both speed and stability, and the exercise makes the trade-off visible in numbers.

> **A warning about the script's verdict for Email B:** after the nudge, the script prints \(z = +0.00\) but `step = 0.0`. The exact value of \(z\) is \(-0.1 + 0.5\times0.1\) in floating point, which lands a hair below zero and only *prints* as +0.00 — and at this knife edge the strict \(z > 0\) test makes the verdict hypersensitive: a different summation order can land a hair above zero and print `step = 1.0` at the same displayed \(z\). Don't chase that digit — the meaningful comparison at the cliff is \(\tanh\), which moves smoothly through \(-0.1974 \to +0.0000\)-ish. This hypersensitivity *is* the point: at the cliff, tiny causes flip the verdict, and nothing in between exists.

## Grading notes

| Criterion | Meets it when |
|---|---|
| Hand check | The learner predicted \(w_1 = 0 - 0.1\times(-6) = 0.6\) and \(w_2 = 0.6 - 0.1\times(-4.8) = 1.08\) before running. |
| Correct signs | The update is \(w \leftarrow w - \eta L'(w)\). A learner who *adds* will see the η=0.1 run diverge — that is the most instructive wrong answer; have them print the sign of \(L'\). |
| η = 1.1 diagnosis | States overshoot/oscillation with growing amplitude, not just "diverges." |
| Interpretation | Each sentence connects the *observed* endpoint to the step size's role, per the lesson's Lesson-05 preview. |
| Common mistake | Reporting only the final \(w\) without the \(L\) column; the loss column is what makes the divergence visible. |
