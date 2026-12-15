# L04 re-review — student attempt (scratch)

## Checkpoints (before reading answers)

- §1 Checkpoint: what makes XOR unrepresentable by one weighted sum?
  My answer: XOR's answer is high on the two *mixed* corners and low on the two *pure* corners. A single weighted sum + tanh responds monotonically to each input, so raising x1 raises (or lowers) the output no matter what x2 is — its decision boundary is one straight line, and no straight line separates the mixed corners from the pure ones. You need to treat the inputs as a *combination*, which one weighted sum can't express.

- §4 Checkpoint: why must the loss be smooth in the parameters?
  My answer: because training asks the nudge-question — "if I move this weight a little, which way and how urgently does the loss move?" A flat loss gives no answer (nothing changes), a discontinuous one gives an unhelpful jump. Lesson 03 demanded smooth activations for the same reason; the loss is where the nudge-question is aimed.

## Exercise, by hand

Network: z1 = 0.6x1 − 0.4x2; z2 = −0.3x1 + 0.5x2 + 0.2; h = tanh; y = 1.0·h1 + 0.8·h2 + 0.1.

**Task 1.** Guess BEFORE computing: x1 = 1.0 (clean-ish), x2 = 3.0 (long). "Long newsletter, no suspicious words" → per the lesson's story, suspicious words push up, length pushes down (for h1). I guess the prediction is **negative** (not spam). Compute:

- z1 = 0.6(1.0) − 0.4(3.0) = 0.6 − 1.2 = **−0.60**
- h1 = tanh(−0.60) = **−0.5370**
- z2 = −0.3(1.0) + 0.5(3.0) + 0.2 = −0.3 + 1.5 + 0.2 = **+1.40**
- h2 = tanh(1.40) = **+0.8854**
- y = 1.0(−0.5370) + 0.8(0.8854) + 0.1 = −0.5370 + 0.70832 + 0.1 = **+0.2713**

Surprise: my sign guess was wrong — prediction is positive. (Note to self: "long and clean" here is not clearly *not* spam; the weights were chosen for clean arithmetic, not for the story. Worth logging.)

**Task 2.** Target 0.0. Error = 0.2713 − 0.0 = +0.2713. Squared = 0.2713² = **0.07360**.
Three-example batch loss = (0.0090 + 0.0414 + 0.07360)/3 = 0.12400/3 = **0.0413**.

**Task 3.** At weight 1.1: y3 = 1.1(−0.5370) + 0.70832 + 0.1 = −0.5907 + 0.80832 = **+0.2176**.
Error = +0.2176, squared = **0.04735**, which is *smaller* than 0.07360. So for this email alone the nudge **helps** — but the script says the batch loss **rose** (+0.0031). Locally helps, batch-wise hurts.

**Task 4.** The same parameter change can move the loss in opposite directions for different examples; the batch measures their average, so a nudge that helps one example can still hurt the batch. Training on batches therefore balances competing per-example pulls, and one example's preference is not the whole story.

## Script check
python3 code/l03_network_forward.py output matches the lesson's printed excerpts line-for-line (values 1.00 / 0.7616 / 0.30 / 0.2913 / 1.0946; batch 0.0090, 0.0414, L = 0.0252; nudge table L 0.0252 → 0.0283, change +0.0031, loss rose). ✔

(Now attempting to copy script into scratch to verify email-3 numbers with exact tanh values before opening the answer key.)
