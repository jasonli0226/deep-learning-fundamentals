# Why one neuron is not enough — and how "wrong" becomes one number
*(Performance artifact for Lesson 04, written for a non-specialist colleague.
Chosen format: a two-hidden-neuron network of my own design, with a loss
computed over a two-example batch. All numbers computed by hand and verified
against a small Python check.)*

Imagine we flag spam, but this time the pattern really is two-faced: a *little*
suspicious language means spam, but a *lot* of it means it's a legitimate
marketing newsletter. No single score line can capture that — one straight
boundary either flags all suspicious email or none. That's the wall Minsky &
Papert proved for one-layer perceptrons: with one weighted sum, turning a weight
up pushes the output the *same* way for every input, and the single bend sits at
one fixed spot, so the answer can only depend on each input alone — never on the
*combination* ("is this word count unusual *for this length?*"). XOR is the
smallest such case.

The fix is a **layer**: two neurons that each read the same raw inputs but keep
their own weights, so they can form *opposite* opinions. A third neuron then
weighs those two opinions. Each hidden neuron has its own bend, so the
combination of them can bend more than once — the function the network expresses
is no longer one weighted sum of raw inputs.

My tiny network (tanh squashes each score into −1…+1):

- h1: z1 = 0.9·x1 − 0.2·x2 − 0.3   (words up, length down)
- h2: z2 = −0.4·x1 + 0.7·x2 + 0.1   (length up, words down)
- y = 0.9·h1 − 0.6·h2 − 0.05

Two training emails: **A** (x1 = 2, x2 = 1, known spam, target 1.0) and **B**
(x1 = 0, x2 = 3, long newsletter, target 0.0).

- Email A: z1 = 1.8 − 0.2 − 0.3 = 1.30 → h1 = tanh(1.30) = 0.8617;
  z2 = −0.8 + 0.7 + 0.1 = 0.00 → h2 = 0.0000;
  y = 0.9×0.8617 − 0.05 = **+0.7256**.
- Email B: z1 = 0 − 0.6 − 0.3 = −0.90 → h1 = −0.7163;
  z2 = 0 + 2.1 + 0.1 = 2.20 → h2 = 0.9757;
  y = 0.9×(−0.7163) − 0.6×0.9757 − 0.05 = **−1.2801**.

Now "how wrong" becomes **one number**, the loss. For each email: error =
prediction − target, square it, then average over the batch (mean squared
error). A's error is −0.2744, squared 0.0753; B's error is −1.2801, squared
1.6387. MSE = (0.0753 + 1.6387)/2 = **0.8570**.

Why square and average? Signs: A is under, B is under here, but an over-prediction
of +0.2 and an under of −0.2 would cancel to a "perfect" average while wrong
twice. Squaring makes every error positive so they can be fairly averaged. And
squaring is *smooth*: a tiny change in any weight moves the loss by a tiny,
predictable amount — which is exactly what "nudge a dial and see which way, and
how urgently, the number moved" needs (a hard cliff would give no answer almost
everywhere, and a jump would give a misleading one). It's also *comparable*: one
number per model, so two settings can be ranked. B's squared error is ~22× A's
(its raw error is only ~4.7× bigger) — squaring makes big mistakes *dominate*,
which is usually what you want, though it's a choice: one wild outlier can
hijack the whole loss.

Honest limitation, made concrete: nudge h1's output weight 0.9 → 1.0. A
improves (0.7256 → 0.8117, closer to its target 1.0; squared error 0.0753 →
0.0354) but B worsens (−1.2801 → −1.3517; squared 1.6387 → 1.8271). Batch MSE
**rises**: 0.8570 → 0.9313 (+0.0743). One dial, opposite effects on different
examples — training on batches steers by the *average*, so what helps one email
can be the wrong move overall. That tension is precisely what a gradient
summarizes, and it's the next lesson's business.

*(~560 words)*
