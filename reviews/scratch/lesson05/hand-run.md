# Scratch: hand-run of the 1-D walk (exercise part 2), written before opening the answer key

Update rule: w_next = w − η × L′(w), with L(w) = (w−3)² and L′(w) = 2(w−3).

## η = 0.1, start w = 0

| step | w | L(w) | slope | update η×slope |
|---|---|---|---|---|
| 0 | 0.0000 | 9.0000 | −6.0000 | +0.6000 |
| 1 | 0.6000 | 5.7600 | −4.8000 | +0.4800 |
| 2 | 1.0800 | 3.6864 | −3.8400 | +0.3840 |
| 3 | 1.4640 | 2.3593 | −3.0720 | (+0.3072) |

All four w values match the lesson's §1 table exactly (0.0000, 0.6000, 1.0800, 1.4640) and the slopes match too.

## η = 1.1, start w = 0

| step | w | L(w) | slope | update w − 1.1×slope |
|---|---|---|---|---|
| 0 | 0.0000 | 9.0000 | −6.0000 | +6.6000 |
| 1 | 6.6000 | 12.9600 | +7.2000 | −7.9200 |
| 2 | −1.3200 | 18.6624 | −8.6400 | +9.5040 |

Loss after step 1 = 12.96 ✓ (matches the lesson's exercise text "12.96 after step 1" and Table 2's row).
The walk overshoots past the minimum (0 → 6.6 → −1.32 → 8.18) and the loss grows: divergence in three lines.

## Exercise part 4 — the factor

Table 5 after 10 steps: η = 0.01 row ends at 0.010 (printed 3-decimal; the lesson says "still 6.0" on the 1-D curve but on the network 0.010); η = 0.1 row ends at 0.000 printed, whose six-decimal value from Table 4 is 0.000055.

Factor = 0.0089 / 0.000055 ≈ 162 (≈ 160 per the lesson's hint). From the 3-decimal printed cells alone (0.009 / 0.0001) you'd get ≈ 90 — order of magnitude is what matters.

Sentence: "A 10× learning-rate increase (0.01 → 0.1) bought about a 160× lower loss after the same 10 steps — but the next push up the dial (0.1 → 0.7) diverged, so the price of a bolder stride is not slower progress, it is catastrophic instability."
