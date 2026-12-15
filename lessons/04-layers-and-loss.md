# Lesson 04 — Layers, activations, and the loss

**In this topic:** [Lesson 01 — Why deep learning?](01-why-deep-learning.md) · [Lesson 02 — Just enough calculus](02-just-enough-calculus.md) · [Lesson 03 — One neuron](03-one-neuron.md) · Lesson 04 — Layers and loss · Lesson 05 — Gradient descent · Lesson 06 — Backpropagation · Lesson 07 — Overfitting · Lesson 08 — The training loop · Lesson 09 — What's next

**Course:** Deep Learning Fundamentals
**Prerequisites:** [Lesson 02 — Just Enough Calculus to Train](02-just-enough-calculus.md) and [Lesson 03 — One Neuron](03-one-neuron.md). You should be comfortable with a neuron as weighted sum → activation, and with "the derivative tells you which way and how urgently."

**Learning objectives.** By the end of this lesson you can:

1. Explain what a *layer* of neurons adds that a single neuron cannot do, and compute a forward pass through a two-hidden-neuron network by hand.
2. Define *loss* and compute mean squared error for a batch of two examples.
3. State the goal of training in loss terms: adjust parameters to make the loss smaller — and identify what measurement ([Lesson 05](05-gradient-descent.md)'s gradient) makes that possible.

**New vocabulary:** layer, hidden layer, forward pass, target, loss, mean squared error (MSE).

---

## 1. One neuron, one line: where the single-neuron model stops

Lesson 03 ended on a promise: the smooth neuron's confidence could be *measured* against the data, and Lesson 04 would supply the interpreter. Two gaps stand in the way, and this lesson closes them in order.

The first gap is representational. One neuron computes one weighted sum of its inputs and squashes it:

$$y = \tanh(w_1 x_1 + w_2 x_2 + b)$$

Geometrically, the neuron can only respond *monotonically* to each input — turning one weight up moves the output the same way, no matter what the other inputs are: turn \(w_1\) up and, no matter what else happens, larger \(x_1\) always pushes \(y\) in the same direction along the \(\tanh\) curve. But real patterns are not like that. "Suspicious words" might push the score up for short emails but down for long newsletters (long newsletters legitimately name pharmaceuticals). A single weighted sum cannot express "this feature matters in *combination* with that one, and differently at different magnitudes." The neuron has one bend to spend, and it spends it at \(z = 0\).

This is not a small engineering inconvenience. It is a mathematical wall, proven in the primary source of this course's history section: Minsky & Papert's *Perceptrons* proved that functions like parity — XOR is the 2-bit case — **cannot be represented by a perceptron with restricted order** (their Theorem 3.1.1, Chapter 3 [6]). XOR is the smallest possible version of the pattern problem above: two inputs where the answer depends on the *combination*, not on either input alone. No choice of weights and bias fixes that; the architecture itself is too shallow.

The textbook treatment of this wall, with worked examples, is d2l.ai Chapter 4 [2].

**Checkpoint:** what makes XOR unrepresentable by one weighted sum? *(Answer at end of lesson.)*

## 2. Layers: neurons whose inputs are other neurons' outputs

The fix is to let neurons feed each other. A **layer** is a set of neurons that all read the same inputs; a **hidden layer** is one whose outputs are not the answer but the *ingredients* of the answer. A **forward pass** is the act of pushing an input through the layers in order, each layer's outputs becoming the next layer's inputs.

Why this breaks the wall: each hidden neuron learns its own bend. Hidden neuron \(h_1\) can respond to "suspicious words" one way, \(h_2\) another way — including the *opposite* way — and the output neuron can then combine their verdicts. The combination is no longer one weighted sum of raw inputs; it is a weighted sum of *learned features*, each of which was itself a squashed weighted sum. Minsky & Papert's wall applies to one layer of local units; stack two and the composed function is no longer the function their theorem constrains [6]. (The precise statement of what depth *can* represent — the universal approximation results — is deferred to [Lesson 05](05-gradient-descent.md); for now the claim is only "strictly more than one layer," which is all XOR needs [12].)

<div class="visual-image" data-src="../images/l04-network-forward.svg" data-alt="Data-flow diagram: two input boxes on the left, x1 = 3.0 suspicious words and x2 = 2.0 length over 100. Arrows labelled with each neuron's weights (x0.6 and x-0.3 into h1; x-0.4 and x0.5 into h2) lead to two focal boxes, h1 = tanh(1.00) with subtitle z1 = 0.6x1 - 0.4x2, and h2 = tanh(0.30) with subtitle z2 = -0.3x1 + 0.5x2. Two more arrows, labelled x1.0 and x0.8, lead from the hidden boxes down to the output box y = +1.09 with subtitle 1.0*h1 + 0.8*h2 + 0.1." data-caption="Figure: forward pass of the worked example, with every intermediate value shown. Self-authored with diagram-design; source `visuals/build_visuals.py`."></div>

*Figure 1 — Forward pass of the worked example: two inputs, two hidden neurons, one output. Every arrow carries the value flowing along it, so the hand computation below can be checked against the picture. Diagram: self-authored (see `visuals/build_visuals.py`).*

### 2.1 The worked example, by hand

Keep the spam-detector framing. Inputs as in Lesson 03: \(x_1\) = suspicious-word score, \(x_2\) = length ÷ 100. The network (illustrative weights, chosen for clean arithmetic):

$$z_1 = 0.6\,x_1 - 0.4\,x_2 \qquad z_2 = -0.3\,x_1 + 0.5\,x_2 + 0.2 \qquad y = 1.0\,h_1 + 0.8\,h_2 + 0.1$$

where \(h_1 = \tanh(z_1)\) and \(h_2 = \tanh(z_2)\). (The output neuron stays linear here — a deliberate choice for this lesson; Lesson 06's classification networks will activate the output too.) For the email \(x_1 = 3.0,\ x_2 = 2.0\):

| step | computation | value |
|---|---|---|
| \(z_1\) | \(0.6 \times 3.0 - 0.4 \times 2.0\) | \(+1.00\) |
| \(h_1\) | \(\tanh(1.00)\) | \(+0.7616\) |
| \(z_2\) | \(-0.3 \times 3.0 + 0.5 \times 2.0 + 0.2\) | \(+0.30\) |
| \(h_2\) | \(\tanh(0.30)\) | \(+0.2913\) |
| \(y\) | \(1.0 \times 0.7616 + 0.8 \times 0.2913 + 0.1\) | **\(+1.0946\)** |

Notice what the hidden layer did. \(h_1\) read the email as *suspicious words up, length down* (weights \(+0.6, -0.4\)); \(h_2\) read it as *length up, suspicious words down* (\(-0.3, +0.5\)). Neither reading is "the answer" — they are two opinions, and the output neuron weighs them \(1.0\) vs \(0.8\) and adds its own bias. The lesson's script prints every intermediate value so you can check this table line by line:

```text
python code/l03_network_forward.py   (excerpt)

Forward pass for one email (x1 = 3.0, x2 = 2.0), every value shown:
  z1 = 0.6*3.0 + (-0.4)*2.0 + (0.0) = +1.00
  h1 = tanh(z1)                = +0.7616
  z2 = (-0.3)*3.0 + 0.5*2.0 + 0.2 = +0.30
  h2 = tanh(z2)                = +0.2913
  y  = 1.0*h1 + 0.8*h2 + 0.1  = +1.0946
```

The runtime and dependencies are stated in the script's docstring; it is standard-library Python, well under a second.

**Where the analogy bends:** Figure 1 looks like a circuit diagram, and the temptation is to think of layers as stages in a pipeline that *refine* the data ("edges → shapes → objects" stories). Hold that loosely at this stage. What the layers actually do here is *change which functions are expressible* — the hidden neurons redefine the coordinates the output neuron works in. The refinement story becomes earned much later; for now, "more bends available" is the honest mental model.

## 3. The loss: turning "wrong" into one number

Second gap. The network now *speaks in confidences* — \(y = +1.0946\) for an email whose true label is **spam = 1.0**. Is that good? Close? Disaster? Training needs one number per model that says *how wrong*, so that "better weights" becomes "smaller number."

That number is the **loss**. The recipe:

1. Each training example has a **target**: the answer the model *should* have produced (1.0 for spam, 0.0 for not-spam — Lesson 03's supervision, now with a numeric role).
2. For each example, measure the **error**: prediction minus target.
3. **Square** it. Squaring does two jobs: it makes errors non-negative (so over- and under-prediction don't cancel), and it punishes large errors disproportionately — being wrong by 1.0 is four times as bad as being wrong by 0.5, not twice.
4. **Average** over the batch. The mean is the single comparable number: the **mean squared error (MSE)**.

$$L = \frac{1}{n}\sum_{i=1}^{n} (y_i - t_i)^2$$

Run the batch of two emails from the script: the spammy one above (\(y = 1.0946\), target 1.0) and a short, clean one \(x_1 = 0,\ x_2 = 1\) that comes out \(y = +0.2035\) against target 0.0:

| email | prediction \(y\) | target | error | squared error |
|---|---|---|---|---|
| 1 | \(+1.0946\) | 1.0 | \(+0.0946\) | 0.0090 |
| 2 | \(+0.2035\) | 0.0 | \(+0.2035\) | 0.0414 |
| | | | **mean:** | **\(L = 0.0252\)** |

<div class="visual-image" data-src="../images/l04-loss-compare.svg" data-alt="Comparison diagram: two columns, model A and model B. Model A's rows read email 1: said 1.09, error squared 0.0090, and email 2: said 0.20, error squared 0.0414, ending in a focal box L = 0.025, mean of 0.0090 and 0.0414. Model B's rows read said 3.10, error squared 0.4421, and said 0.90, error squared 0.8100, ending in a box L = 0.626, mean of 0.4421 and 0.8100. A caption line underneath: one number per model, lower means less wrong." data-caption="Figure: two models on the same batch, reduced by MSE to one comparable number each. Self-authored with diagram-design; source `visuals/build_visuals.py`."></div>

*Figure 2 — Two models on the same batch. Model A's errors are small; model B's are large and squared, so they dominate. MSE reduces each model to one comparable number. Diagram: self-authored (see `visuals/build_visuals.py`).*

Why this particular recipe and not "just average the raw errors"? The cancellation problem is real: a model over-predicting by +0.2 on one email and under-predicting by −0.2 on another has *zero* mean error while being wrong twice. Squaring removes the sign before averaging. The choice to *square* (rather than, say, take absolute values) is not arbitrary — it is smooth everywhere, which is exactly the property Lesson 03 demanded of activations so that nudging produces a measurable response. MSE is the same smoothness move, applied to the measuring stick [2].

**Interpretation guardrail:** \(L = 0.0252\) is not a probability or a percentage of wrongness. It is a squared-error scale whose units depend on the targets. Its *use* is comparative: model A's 0.025 vs model B's 0.626 in Figure 2, or this batch's loss before vs after a weight nudge. Lower means less wrong; the absolute number means nothing on its own.

## 4. Training, stated precisely for the first time

Both pieces are now in place, so the course's central sentence can be stated exactly:

> **Training adjusts the parameters (all the weights and biases, in every layer) to make the loss smaller.**

And the engine that makes adjustment possible is the Lesson 02/03 machinery, now aimed at \(L\): nudge a parameter and ask *did the loss fall, and by how much?* The script's third table does exactly that — it bumps the output weight on \(h_1\) from \(1.0\) to \(1.1\) and re-measures the loss:

```text
Nudge the output weight on h1: 1.0 -> 1.1:
  L before: 0.0252
  L after:  0.0283
  change:   +0.0031  (loss rose -> the nudge hurt)
  -> One nudge gives one number: the measured sensitivity of the loss
     to that weight. A gradient is this, for every parameter at once.
```

The loss rose: for this batch, raising \(h_1\)'s output weight inflates Email 1's already-too-large prediction faster than it helps Email 2. One nudge, one measured sensitivity — that is all a gradient is, generalized to every parameter at once and computed by the chain rule instead of by re-running the network. [Lesson 05](05-gradient-descent.md) builds that machinery and trains this exact network for real.

**Checkpoint:** why does the loss have to be *smooth* in the parameters? *(Answer at end of lesson.)*

## 5. History, precisely stated

Because this lesson touches the famous story, the claims deserve their exact form. Minsky & Papert's *Perceptrons* (1969) proved the parity/XOR limitation **for perceptrons of restricted order** — local units reading a bounded number of inputs. The book did **not** prove multilayer networks impossible; it even acknowledges the universality of McCulloch–Pitts networks within its own pages [6]. The later folk version — "one book killed neural network funding" — is a historical interpretation, and the honest phrasing is that the book *contributed to* the era's skepticism of perceptron research, per later historical accounts. The constructive escape (layers) was always visible in the mathematics; what the field lacked was the training machinery, which is where this course goes next.

---

## Summary

- A single neuron can only bend once, so patterns that depend on **combinations** of inputs (XOR is the minimal case) are provably beyond it — Minsky & Papert's Theorem 3.1.1 [6].
- A **layer** of neurons feeding a further layer buys more bends: hidden neurons learn features, and the output neuron combines *those*, not the raw inputs.
- A **forward pass** is the ordered evaluation of those layers; every intermediate value is checkable by hand (script: `code/l03_network_forward.py`).
- The **loss** (here MSE) turns a batch of errors into one smooth, comparable number — smoothness is what makes it nudgeable.
- **Training = adjusting all parameters to reduce the loss**; the per-parameter sensitivity that guides it is [Lesson 05](05-gradient-descent.md)'s gradient.

## Self-check

1. In the worked example, \(h_1\) weights "suspicious words" +0.6 while \(h_2\) weights them −0.3. Why is this *not* a contradiction — don't the neurons disagree?
2. Email 1's squared error (0.0090) is smaller than Email 2's (0.0414) even though both predictions are "wrong." Which error is larger in raw terms, and why does squashing to a common scale matter before averaging?
3. The output \(y\) came out *above* its target (1.0946 > 1.0). If training nudges the output weight on \(h_1\) downward instead of upward, does the loss rise or fall? Which line of the script's third table answers this?
4. Minsky & Papert proved one-layer local perceptrons cannot represent XOR. Which word in that sentence does a hidden layer break, and how?

<details>
<summary>Self-check answers</summary>

1. They *should* disagree — that is the mechanism, not a bug. Each hidden neuron computes its own weighted sum of the same inputs, so each learns its own reading (its own bend). The output neuron's weights (1.0 vs 0.8) then decide how much each reading counts. Disagreement between hidden neurons is where the extra expressiveness lives.
2. Email 1's raw error (+0.0946) is smaller than Email 2's (+0.2035); the table's squared column preserves that order here, but squaring guarantees it in general for negatives and prevents cancellation when errors have opposite signs. Without a common non-negative scale, a batch's errors could average to zero while the model is wrong on every example.
3. The loss would *fall*: the script measures the upward nudge as a *rise* of +0.0031 (raising h1's output weight hurts this batch — Email 1's already-too-large prediction dominates), so the downward nudge is the symmetric improvement. The `L after` line answers it — measured, not assumed.
4. *Local, one-layer.* A hidden layer makes the output neuron's inputs other neurons' outputs, so the function is no longer a single weighted sum of raw inputs — the composition escapes the theorem's assumptions. (Note what does *not* change: nothing here contradicts the theorem itself.)

</details>

## Exercise: read the loss like a trainer

Run `python code/l03_network_forward.py` from the topic folder. Then, **without the script**, do the following on paper and check yourself against the script's tables and the [answer key](../exercises/04-answer-key.md):

1. Compute the forward pass for a third email, \(x_1 = 1.0,\ x_2 = 3.0\) (long and clean), and predict its \(y\). Before computing, guess: should the prediction be positive or negative?
2. Suppose its target is 0.0. Compute its squared error and the new three-example batch loss (add it to the two emails already in the script's batch).
3. The nudge table shows the batch loss *rising* when the \(h_1\)-output weight rises. For your third email only, does that nudge help or hurt *locally*? (Compute the email's squared error at both weights: 1.0 and 1.1.)
4. Your answer to 3 may disagree with the batch-level direction. In one sentence: what does that tension foreshadow about training on batches vs single examples?

Expected outcome: you produce \(y\), a squared error, a three-example MSE, and a one-sentence argument; every number has a matching line in the script or the answer key. Estimated time: 20–30 minutes.

---

### Answers to in-text checkpoints

- **§1:** XOR's output depends on the *combination* of inputs (exactly one of the two being on). One weighted sum produces a monotone response in each input, so its level sets are half-planes — it cannot carve "these two corners, but not those two."
- **§4:** A loss that were flat or discontinuous in a parameter would give the nudge-question no usable answer — either "nothing changes" (flat: Lesson 03's step switch) or "everything jumps" (discontinuous). Smoothness makes *which way and how urgently* a well-posed, measurable question.

## References

[2] d2l.ai Ch. 4 — see `references/bibliography.md` for full entry and verification status.
[6] Minsky, M., & Papert, S. (1969). *Perceptrons: An Introduction to Computational Geometry*. MIT Press. Theorem 3.1.1 (Ch. 3). See bibliography entry for edition details and phrasing caveats.
[12] Hornik, Stinchcombe & White (1991) — universal approximation, conditions apply; entry in `references/bibliography.md`.
