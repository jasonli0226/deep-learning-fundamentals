# Performance artifact — Lesson 04 re-review (scratch)

## Why one neuron is not enough, what a layer buys, and how "wrong" becomes one number

*(for a non-specialist colleague; my own worked example, not the lesson's network)*

**Artifact type chosen:** a two-hidden-neuron network of my own design (changed the weights, biases, and inputs relative to the lesson's).

### The limit of one neuron

One neuron does a single thing: multiply each input by a weight, add them up, squash the total. The catch is that this recipe has no room for *conditions*. It can say "more of signal A always pushes the score up," but it can never say "signal A pushes the score up *only when* signal B is also present." A trivial example: you get free coffee only if you are a member AND it's Tuesday. No single weighted sum can represent that rule, because no straight-line rule can separate "member+Tuesday" from "member+not-Tuesday" — the two things that score high are scattered, not adjacent. That's the XOR limitation: patterns that depend on the *combination* of inputs, not on any input alone.

### What a layer buys

A layer is a row of neurons that all look at the same inputs but each compute their own weighted sum. Their outputs become the inputs of the next neuron. That means the final neuron no longer combines raw signals — it combines *learned opinions* about the signals, and different opinions are allowed to contradict each other. Two opposite opinions plus a judge can express conditions; one opinion cannot.

### Worked example (computed by hand, then script-checked)

Inputs: x1 = words from an unknown sender (0–5), x2 = attachments (count). My network:

- h1 = tanh(0.8·x1 + 0.2·x2 − 1.0) — "unknown sender is bad"
- h2 = tanh(−0.5·x1 + 0.6·x2) — "attachments redeem it"
- y = 1.2·h1 + 0.9·h2

Take one email: x1 = 2, x2 = 2.
z1 = 1.6 + 0.4 − 1.0 = +1.00 → h1 = tanh(1.00) = **0.7616**
z2 = −1.0 + 1.2 = +0.20 → h2 = tanh(0.20) = **0.1974**
y = 1.2(0.7616) + 0.9(0.1974) = 0.9139 + 0.1777 = **+1.0916**. The model says "spam, strongly."

Notice h1 and h2 read the same email with opposite *signs* on x2: h1 treats attachments as a mild extra red flag, h2 as a redeeming feature. That disagreement is exactly what one neuron can't contain.

### How "wrong" becomes one number

True label: spam = 1.0. A second email (x1 = 0, x2 = 0) gives y = 0 (both tanh(0)) — but its true label is 1.0, so its error is −1.0.

- Email 1: error = 1.0916 − 1.0 = +0.0916, squared = **0.0084**
- Email 2: error = 0.0 − 1.0 = −1.00, squared = **1.0000**
- Mean squared error = (0.0084 + 1.0000)/2 = **0.5042**

Two jobs done: squaring kills the sign (otherwise the +0.09 and −1.00 would partially cancel and look like a small mistake), and averaging gives one comparable number per model. The number is deliberately *smooth*: a tiny change in any weight changes the loss a tiny amount, in a direction we can measure. That's why the training recipe "nudge a weight, see which way the loss moved" works at all — a hard on/off error count would give no direction.

### Honest limitation

MSE punishes big mistakes disproportionately (being wrong by 1.0 costs 4× being wrong by 0.5), which is sensible but also means one badly mislabeled example can dominate a whole batch — my Email 2 contributed 99.8% of the loss. And the loss number itself (0.5042) means nothing in isolation; it only says who's *less* wrong.
