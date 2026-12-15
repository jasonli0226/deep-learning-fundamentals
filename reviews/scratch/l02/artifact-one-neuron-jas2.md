# What a neuron computes, and why smoothness makes it trainable

*(Mock-student performance artifact, Lesson 02. ~450 words. Audience: a colleague
with no ML background. Numbers are my own, not the lesson's.)*

Imagine we filter meeting invites. Each invite becomes three numbers: x₁, how
many buzzwords it contains; x₂, its length in hundreds of characters; x₃, 1 if
the sender is outside your team, else 0. A neuron is the smallest machine that
can turn those numbers into one decision. It does two things, in order.

First, a weighted sum plus a bias: z = w₁x₁ + w₂x₂ + w₃x₃ + b. Each weight says
how much that feature matters; the bias is a baseline score the invite gets just
for existing. The weights and bias are the neuron's *parameters* — the dials we
will later let training adjust. The inputs are not parameters; they come from
the data.

Second, the score passes through an *activation function* to become the output.
A naive version is a hard threshold: output 1 if z > 0, else 0 — a light switch.
Here is my worked example, with my own numbers. Weights w = (0.4, 0.2, 0.7),
bias b = −1.3. An invite with x = (2, 1.5, 1):

- buzzwords: 0.4 × 2 = 0.8
- length: 0.2 × 1.5 = 0.3
- outsider: 0.7 × 1 = 0.7
- bias: + (−1.3) = −1.3
- z = 0.8 + 0.3 + 0.7 − 1.3 = **+0.50**

The hard switch says: 0.50 > 0, so "accept, 100% certain". The smooth activation
tanh instead gives tanh(0.50) = 0.4621: "lean accept, 46% of the way". A second
invite with x = (1, 0, 0) gives z = 0.4 − 1.3 = −1.10, hard output 0, tanh =
−0.8005: a confident reject. Same weights, two personalities.

Now the trainability question. Suppose the invite was wrongly accepted and we
want to fix the neuron by *nudging* w₁. From Lesson 01, the derivative answers
"if I nudge this, how much does the output move?" With the hard switch,
nudging w₁ by +0.1 moves z from 0.50 to 0.70, but the output stays 1 — the
derivative is 0, so there is no signal saying "turn it down, by this much."
Only if a nudge dragged z *across* zero would the verdict snap from 1 to 0 with
nothing in between. A slope that is zero almost everywhere and a cliff once is
not something you can walk down. tanh answers every nudge: z → 0.70 gives
tanh = 0.6044, a gentle, proportional change. That usable slope is what
gradient descent (a later lesson) needs as fuel.

The honest trade-off: the hard switch gave a crisp verdict, and the smooth
neuron gives only a confidence that something downstream must interpret. Also,
tanh is nearly flat for large |z|, so very lopsided invites learn slowly — and
modern networks often use ReLU instead, which trades perfect smoothness for
cheap, non-vanishing gradients. What actually matters is not the S-shape but
having a usable derivative almost everywhere.
