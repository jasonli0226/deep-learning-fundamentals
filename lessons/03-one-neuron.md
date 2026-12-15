# Lesson 03 — One neuron, one decision

**In this topic:** [Lesson 01 — Why deep learning?](01-why-deep-learning.md) · [Lesson 02 — Just enough calculus](02-just-enough-calculus.md) · [Lesson 03 — One neuron](03-one-neuron.md) · [Lesson 04 — Layers and loss](04-layers-and-loss.md) · Lesson 05 — Gradient descent · Lesson 06 — Backpropagation · Lesson 07 — Overfitting · Lesson 08 — The training loop · Lesson 09 — What's next

> **From Lesson 01 (v3):** Lesson 01 ended with the bet — stop hand-crafting features, let the machine learn them. Here is the smallest possible machine that can: one neuron. Its weights start as your hand-tuned points from Lesson 01; the rest of the course makes them *learnable*.

---

## Learning objectives

By the end of this lesson you can:

1. Define an artificial neuron as **weighted sum + bias → activation**, and name each part.
2. Compute a neuron's output by hand with concrete numbers, for a hard and for a smooth activation.
3. Explain why a *hard* threshold cannot learn by nudging, but a *smooth* activation can — in terms of the derivative from Lesson 02.
4. State the activation's job: turn a raw score into a useful output shape while keeping the derivative usable.

****Prerequisites:** Lesson 02 (derivative as local sensitivity; chain rule as product of slopes). Comfortable Python.

**Time:** about 1 hour.

---

## Why this lesson comes second

Lesson 02 gave you the measuring tool: the derivative, the answer to *"if I nudge this number, does the output get better or worse — and by how much?"* Now we build the thing we want to measure: the smallest machine that can make a decision. Every network in Lessons 03–07 is made of neurons, so the shape of this one small machine decides everything that follows.

## The question that motivates everything

**Scenario (illustrative):** you are building a tiny spam flag. Each email is reduced to three numbers:

- \(x_1\) — the count of suspicious words ("winner", "urgent", "click"),
- \(x_2\) — the length of the email, in hundreds of characters,
- \(x_3\) — 1 if the sender is unknown to you, 0 otherwise.

You want a machine that combines these into one decision. What is the *simplest* machine that can?

A first answer is a checklist with points: give each feature a **weight** (how much it matters), add them up, and add a **bias** — a baseline score the email gets just for showing up. If the total beats a threshold, flag it.

That machine has a name older than digital computers: the thresholded artificial neuron of McCulloch and Pitts (1943) [5]. Rosenblatt's perceptron (1958) made it *trainable* — the weights adjust from examples instead of being designed by hand [4]. One of those two ideas survives into deep learning unchanged; the other, as we will see, is the reason the field stalled for twenty years.

## Key concepts

### 1. The neuron's arithmetic

A neuron does two things, in order:

1. **Weighted sum + bias:** \(z = w_1 x_1 + w_2 x_2 + w_3 x_3 + b\). The \(w\)'s are **weights** (how much each feature matters), \(b\) is the **bias** (the baseline). These numbers are the neuron's **parameters** — the dials training will adjust.
2. **Activation:** pass \(z\) through a fixed function — call it \(\sigma(z)\) — to get the output. \(\sigma\) is just a placeholder name for "whatever activation this neuron uses"; in this lesson \(\sigma\) is \(\tanh\), and in §2 we also try the hard step.

<div class="visual-image" data-src="../images/l03-neuron-anatomy.svg" data-alt="Data-flow diagram: four input boxes on the left, x1 = 3.0 suspicious words, x2 = 2.0 length over 100, x3 = 1.0 unknown sender, and the bias b = −1.5. Each has its own arrow, labelled with its weight (×0.5, ×0.3, ×0.8, and + for the bias), into a focal box z = +1.40, w·x + b. An arrow labelled tanh leads from it to the output box, out = 0.885, a confidence." data-caption="Figure: one neuron's anatomy, with the worked example's numbers. Self-authored with diagram-design; source `visuals/l03-neuron-anatomy.html`."></div>

**What the diagram shows:** the three features enter on the left with the feature meanings as sublabels; the weights and bias combine them into the score \(z = +1.40\); the activation turns the score into the output. Text alternative: the worked example below computes the same numbers.

### 2. Worked example — one email, by hand

With weights \(w = (0.5,\ 0.3,\ 0.8)\), bias \(b = -1.5\), and the email \((x_1, x_2, x_3) = (3.0,\ 2.0,\ 1.0)\):

| Step | Computation | Value |
|---|---|---|
| Suspicious words | 0.5 × 3.0 | 1.50 |
| Length | 0.3 × 2.0 | 0.60 |
| Unknown sender | 0.8 × 1.0 | 0.80 |
| Bias | + (−1.5) | −1.50 |
| **Score** | \(z = 1.50 + 0.60 + 0.80 − 1.50\) | **+1.40** |

Everything so far is a straight line through the parameters — the bias is just one more term. The decision happens in the activation. Two candidate activations:

- **Hard threshold (the McCulloch–Pitts / perceptron switch [4][5]):** output 1 if \(z > 0\), else 0. Here: \(z = +1.40 > 0\), so **verdict: spam**.
- **Smooth activation (\(\tanh\)):** output \(\tanh(1.40) = +0.885\) — spam *with confidence* 0.885. (As Lesson 02 said: an S-shaped curve that squashes any input into \((-1, 1)\).)

Both "decide" the same way here. The difference is what happens when you try to *train* them.

### 3. The complication: a hard switch cannot learn by nudging

Training means nudging a weight and asking Lesson 02's question: *did the output get better, and by how much?* Watch what each activation answers. Nudge \(w_1\) by \(+0.1\):

| Activation | Before | After | Change |
|---|---|---|---|
| hard step | 1.0 | 1.0 | 0 — **nothing** |
| \(\tanh\) | 0.8854 | 0.9354 | +0.0501 — **a little** |

That last row is Lesson 02's derivative, *measured* instead of computed: +0.0501 per +0.1 of weight is the slope of the output with respect to \(w_1\) — "which way, and how urgently." The hard switch's row has no such number to report.

```text
One email through the same weights, two activations:
  z = 0.5*3.0 + 0.3*2.0 + 0.8*1.0 + (-1.5) = +1.40
  hard step(z)   = 1.0   (verdict: spam or not)
  smooth tanh(z) = +0.8854   (confidence, between -1 and 1)

Nudge w1 by +0.1:
  z goes +1.40 -> +1.70   (change: +0.3000)
  hard step:   1.0 -> 1.0   (+0.0: all-or-nothing, or nothing at all)
  smooth tanh: +0.8854 -> +0.9354   (change: +0.0501: a little, every time)

Sweep w1 from -0.6 to +1.0 (output shown for both activations):
    w1        z   step(z)   tanh(z)
 -0.60    -1.90       0.0   -0.9562
 -0.40    -1.30       0.0   -0.8617
 -0.20    -0.70       0.0   -0.6044
  0.00    -0.10       0.0   -0.0997
  0.20    +0.50       1.0   +0.4621
  0.40    +1.10       1.0   +0.8005
  0.60    +1.70       1.0   +0.9354
  0.80    +2.30       1.0   +0.9801
  1.00    +2.90       1.0   +0.9940
  -> step: flat 0 for z < 0, a cliff at z = 0, flat 1 for z > 0.
     tanh: a smooth rise through the same range.
  -> Only the smooth curve gives a usable derivative almost everywhere.
```

(`code/l03_neuron.py`; Python 3.12, standard library only; runs in well under a second; run `python code/l03_neuron.py` from the topic folder.)

The hard switch's output is **flat almost everywhere** — nudging a weight changes nothing, so the derivative is 0 and there is no "which way, how urgently" signal — **except at one exact point**, where the output snaps from 0 to 1, which is not a nudge at all. A learner cannot follow a slope that is zero everywhere and, at the cliff, as steep as a vertical jump — no finite "how much per step" answer exists there (Lesson 02's tangent never becomes vertical on a smooth curve). The perceptron's own learning rule worked around this by design tricks, but the fix is structural: make the switch smooth [1][2].

> **Sidebar — the perceptron learning rule (Rosenblatt, 1958 [4]).** Despite the cliff, the perceptron *could* learn: after each mistake, nudge each weight up or down in the direction that would have made the answer right, by a fixed amount. It works when the two classes can be separated by a straight line — then the rule provably stops making mistakes. It fails otherwise, and even when it works it never produces a "confidence," only a verdict. Lesson 04's XOR limit [2][6] breaks that straight-line assumption, and [Lesson 05](05-gradient-descent.md) replaces the fixed nudge with a gradient-informed step. So the rule is the historical seed of gradient descent, not its equal.

<div class="visual-image" data-src="../images/l03-perceptron-anatomy.svg" data-alt="Data-flow diagram of the perceptron, laid out exactly like the neuron diagram: x1 = 3.0 suspicious words, x2 = 2.0 email length, x3 = 1.0 unknown sender and the bias b = −1.5 each send an arrow labelled with its weight (×0.5, ×0.3, ×0.8, +) into z = +1.40, w·x + b. An arrow labelled step leads to the output box, out = 1, a verdict: spam. Only the final step differs from the neuron: a hard threshold instead of a smooth activation." data-caption="Figure: the perceptron — features, weighted sum, bias, hard threshold, verdict. Self-authored with diagram-design; source `visuals/l03-perceptron-anatomy.html`."></div>

**What the diagram shows:** the perceptron is exactly the weighted-sum-plus-bias machine we built by hand above; the only difference from the modern neuron is the final box — a hard threshold (verdict) instead of a smooth activation (confidence). Text alternative: the hand computation earlier in this section.

<div class="visual-image" data-src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/330-PSA-80-60_%28USN_710739%29_%2820897323365%29.jpg/960px-330-PSA-80-60_%28USN_710739%29_%2820897323365%29.jpg" data-alt="Black-and-white 1960 press photograph of the Mark I Perceptron: a large electromechanical machine in a metal cabinet at Cornell Aeronautical Laboratory, with rows of motor-driven potentiometer dials, patch panels, and a control desk where an operator works; a second person stands beside the machine." data-caption="The Mark I Perceptron — the machine behind the diagram above. Rosenblatt's team built it at Cornell Aeronautical Laboratory around 1958–1960; each &quot;weight&quot; was a motor-driven potentiometer adjusted by the machine itself during training. Photo: National Museum of the U.S. Navy, public domain, via Wikimedia Commons — source in the bibliography [13]."></div>


<div class="visual-image" data-src="../images/l03-hard-vs-smooth.svg" data-alt="Two side-by-side line charts of output against the score z. Left, titled hard: step(z), a flat line at output 0 that jumps vertically to output 1 at z = 0, then flat again, annotated flat, then a cliff. Right, titled smooth: tanh(z), an S-curve rising smoothly from −1 to 1, annotated a slope everywhere. Under each curve a short dashed arrow nudges z from 1.4 to 2.0." data-caption="Figure: hard threshold vs smooth activation. Self-authored with diagram-design; source `visuals/l03-hard-vs-smooth.html`."></div>

**What the charts show:** the same score axis \(z\) under each activation. The left output is 0 or 1 — a cliff, no slope in between. The right rises smoothly, so a nudge in \(z\) has a proportional effect at every point near the bend. Text alternative: the table and sweep output above.

### 4. The activation's job

State it precisely: the activation turns an unbounded score into a **useful output shape** (a bounded confidence, a probability-like response) **while preserving the derivative** — the property the whole training scheme of Lessons 05–06 depends on [1][2]. Smoothness is not aesthetic; it is the fuel line for learning. Lesson 04 keeps this constraint and stacks neurons; Lesson 06's backpropagation is nothing but the chain rule pushing derivatives backward through these smooth pieces.

## Analogy: a dimmer switch, not a light switch

**Think of it like this:** the hard threshold is a light switch — click, on or off, nothing between. The smooth activation is a dimmer: turning the knob moves the brightness a little, every time, in the direction you turn it.

**Where the analogy stops:** a dimmer's curve is fixed by the person who built it; a neuron's "dimmer curve" is *learned* — training shapes how the inputs map to the score. And modern networks mostly do not use a sigmoid-shaped dimmer at all: the default is **ReLU**, flat below zero then a straight ramp — a deliberate trade of smoothness for cheap gradients, revisited in Lesson 09's pointers [2]. The precise model: what matters is not "dimmer-like shape" but *a usable derivative almost everywhere*.

## Trade-off: you give up the verdict

The step function gave crisp certainty: *spam, or not.* The smooth neuron speaks in confidences: +0.885. To make training possible, the network's output is now a continuous quantity — and something downstream must interpret it. Lesson 04 supplies the interpreter: the loss, the number that turns "wrong" into a quantity training can measure. This is the first of several trades where learning machinery buys capability at the cost of direct interpretability.

## Checkpoint — explain it in your own words

Answer aloud, without notes, as if to a colleague:

1. **What does a neuron compute, and what does the activation contribute?** (60 seconds.)

<details>
<summary>Check yourself</summary>
<p>Strong answer: "A neuron takes each input, multiplies it by a weight saying how much that input matters, adds the results plus a bias, and passes that score through an activation function. The activation shapes the score into the output we want — bounded, comparable, interpretable — while keeping a usable derivative so the neuron can be trained by nudging." If you said "it decides spam or not," add the confidence part: with a smooth activation the output is a degree, not a verdict.</p>
</details>

2. **Teaching task:** draw the neuron from the worked example on paper (three inputs, weights, bias, activation) and narrate it to a colleague in under 60 seconds. Then ask them: "why would the hard-threshold version be untrainable?" If they answer "the nudge does nothing, or it flips everything," they understood you.

## Self-check questions

1. Recompute \(z\) for the worked example if the bias were \(-0.5\) instead of \(-1.5\). Does the hard-step verdict change?
2. In the sweep table, the step function's output is 1.0 for every \(w_1\) from \(+0.20\) onward (after the cliff at \(z = 0\)) — what does \(\tanh\)'s continued rise tell you that the step's flat line cannot?
3. What, precisely, does "the derivative is 0 almost everywhere" imply about the hard switch as a *learner*?
4. What are the neuron's **parameters**, and which numbers in the worked example are *not* parameters?
5. Why does the smooth activation's bounded output (\(-1, 1\)) matter, given the trade-off section?

<details>
<summary>Answers</summary>
<p>1. \(z = 1.50 + 0.60 + 0.80 - 0.50 = +2.40\); still \(> 0\), so the verdict is unchanged — but the margin and the smooth output (\(\tanh(2.40) = 0.9837\)) change, which is what training works on.</p>
<p>2. From \(w_1 = +0.20\) on, \(z\) is already positive, so the step stays "on"; \(\tanh\) keeps responding to every increase in \(z\).</p>
<p>3. Almost every weight nudge produces no change in the output at all — no signal about which way or how urgently to move (the derivative is 0) — except at the single flip point, where the change is not gradual. Lesson 02's learning-by-nudging cannot get a grip.</p>
<p>4. The parameters are the three weights and the bias — \(w_1, w_2, w_3, b\). The inputs \(x_1, x_2, x_3\) come from the data, not from the model.</p>
<p>5. The bound keeps outputs comparable across scores (no output of "a million") and makes the response saturate smoothly instead of exploding — while the slope near \(z = 0\) stays large enough to learn from.</p>
</details>

## Exercise — two emails, two activations

**Task:**

1. Using the weights \(w = (0.5, 0.3, 0.8)\) and bias \(b = -1.5\) from the lesson, compute \(z\), the hard-step output, and \(\tanh(z)\) **by hand** for two new emails:
   - **Email A (obviously innocent):** \((x_1, x_2, x_3) = (0.0,\ 1.0,\ 0.0)\).
   - **Email B (borderline):** \((x_1, x_2, x_3) = (2.0,\ 1.0,\ 0.0)\).
2. **Predict before running:** for which of the two emails does a nudge of \(+0.1\) to \(w_1\) change the *hard-step* output? (Hint: which email's \(z\) is near 0?)
3. Verify with the script: edit `FEATURES` and `WEIGHTS` in `code/l03_neuron.py` (or add a call) and run it for both emails. Compare the hard-step flip behaviour with your prediction and the smooth outputs with your hand values.
4. Write two sentences: for the borderline email, what does the smooth activation say that the hard switch cannot?

<details>
<summary><strong>Hand check first</strong> — click only after you have computed z by hand (spoilers)</summary>

For Email A, \(z = 0.3 \times 1.0 - 1.5 = -1.2\). Predict \(\tanh(-1.2)\) roughly: \(\tanh(-1) \approx -0.76\), so expect something near \(-0.83\). For Email B, \(z = 0.5 \times 2.0 + 0.3 \times 1.0 - 1.5 = -0.20\) — very close to the cliff. Full reference numbers are in the [answer key](../exercises/03-answer-key.md).

> **A warning about the script's verdict for Email B:** after the nudge, the script prints \(z = +0.00\) but `step = 0.0`. The exact value of \(z\) is \(-0.1 + 0.5\times0.1\) in floating point, which lands a hair below zero and only *prints* as +0.00 — and at this knife edge the strict \(z > 0\) test makes the verdict hypersensitive: a different summation order can land a hair above zero and print `step = 1.0` at the same displayed \(z\). Don't chase that digit — the meaningful comparison at the cliff is \(\tanh\), which prints \(-0.0000 \to +0.0000\)-ish either way and moves smoothly. This hypersensitivity *is* the lesson's point: at the cliff, tiny causes flip the verdict, and nothing in between exists.

</details>

A worked solution and reference numbers are in the [answer key](../exercises/03-answer-key.md). Attempt the exercise before opening it.

## Summary

- A neuron computes a **weighted sum + bias**, then an **activation**: \(\text{out} = \sigma(w \cdot x + b)\) [1][2].
- The **weights and bias are the parameters** — everything training will adjust.
- The thresholded neuron is old (McCulloch–Pitts 1943 [5]; Rosenblatt's trainable perceptron 1958 [4]), but its **hard switch has no usable gradient**: nudging a weight either does nothing or flips the verdict [1][2].
- A **smooth activation** (\(\tanh\) here) keeps a derivative almost everywhere — that is what makes learning-by-nudging possible, and it is Lesson 02's chain rule that will push those derivatives backward through a network (Lesson 06).
- Trade-off: the output is now a **confidence**, not a verdict.

## Next step

One neuron draws one straight-line boundary — and some decisions are not straight lines. [Lesson 04](04-layers-and-loss.md) stacks neurons into layers, and introduces the number that makes training *possible to steer*: the loss.

## References

Numbers refer to the [bibliography](../references/bibliography.md).

- [1] Goodfellow, Bengio & Courville (2016), *Deep Learning*, MIT Press — free official HTML; neuron as affine transform + activation and the role of smoothness, Ch. 6.
- [2] Zhang, Lipton, Li & Smola, *Dive into Deep Learning* (interactive edition, PyTorch, 2026) — perceptrons, activation functions and their gradients, Ch. 4.
- [4] Rosenblatt (1958), "The perceptron: a probabilistic model…", *Psychological Review* 65(6) — the trainable thresholded neuron; probabilistic (confidence-like) storage.
- [5] McCulloch & Pitts (1943), "A logical calculus of the ideas immanent in nervous activity" — the all-or-none thresholded artificial neuron.

**Visuals:** perceptron anatomy, neuron anatomy, and hard-vs-smooth activation — all three self-authored with the diagram-design skill (sources in `visuals/`, exports in `images/`), plus one external historical photograph of the Mark I perceptron machine, public domain (National Museum of the U.S. Navy, via Wikimedia Commons [13]).
