# Lesson 02 — Just enough calculus: the derivative and the chain rule

**In this topic:** [Lesson 01 — Why deep learning?](01-why-deep-learning.md) · [Lesson 02 — Just enough calculus](02-just-enough-calculus.md) · [Lesson 03 — One neuron](03-one-neuron.md) · [Lesson 04 — Layers and loss](04-layers-and-loss.md) · Lesson 05 — Gradient descent · Lesson 06 — Backpropagation · Lesson 07 — Overfitting · Lesson 08 — The training loop · Lesson 09 — What's next

> **Why this lesson is here (v3):** Lesson 01 ended with the machine's central question — "if I nudge this parameter, does the output get better or worse, and by how much?" This lesson is the 350-year-old answer. You are learning it as the tool the machine itself uses, not as an abstract math hurdle.

---

## Learning objectives

By the end of this lesson you can:

1. Compute the derivative of a simple function like \(f(w) = 3w^2\) using the power rule, and check it numerically.
2. Explain the derivative as *how fast the output changes when the input changes, right now* — in words, not notation.
3. Apply the chain rule to a two-step function and explain why multiplying the two steps' slopes gives the whole pipeline's slope.
4. Say why derivatives are what make learning-by-nudging possible at all.

**Prerequisites:** comfortable Python; high-school algebra (multiplying out brackets, rearranging an equation). No calculus assumed — this lesson *is* the calculus.

**Time:** about 1 hour.

---

## Why this lesson comes first

Training a neural network is, mechanically, millions of repetitions of one question:

> *If I nudge this number a little, does the output get better or worse — and by how much?*

The "number" is a network parameter. The "output" is a loss (how wrong the network is). The answer to the question is a **derivative**. Everything in this topic — gradient descent ([Lesson 05](05-gradient-descent.md)), backpropagation (Lesson 06), the training loop (Lesson 08) — is machinery for asking that question about millions of numbers at once and acting on the answers. So we spend one hour rebuilding exactly the calculus we need, and nothing more.

## The question that motivates everything

**Scenario (illustrative):** you are tuning a thermostat. The room's discomfort is some function \(D\) of the temperature setting \(w\). You do not know the formula for \(D\), but you can *measure* it — the room feels a certain way at every setting.

You want the setting that minimizes discomfort. One strategy: try \(w\), then \(w + 0.1\), then \(w + 0.2\), … and see which direction makes things better. It works, but it is slow, and it answers "which direction?" without "how hard should I push?" — a nudge of 0.1 when the fix needs 5 is a long walk; a nudge of 5 when the fix needs 0.1 overshoots.

What you want is a dial that tells you, **at the current setting, in one measurement**, which direction things get worse and how steeply. That dial is the derivative.

## Key concepts

### 1. The derivative: how fast, right now

**Definition.** The **derivative** of a function \(f\) at a point \(w\), written \(f'(w)\), answers: *if I increase the input by a tiny amount, how many times that tiny amount does the output change?*

Concretely, take two points and compute the slope between them:

\[
\frac{f(w + h) - f(w)}{h}
\]

This is a **secant** slope: the rise over the run between \(w\) and \(w + h\). It is an *estimate* of the derivative. The estimate gets better as \(h\) shrinks, and the value it approaches as \(h \to 0\) **is** the derivative:

\[
f'(w) = \lim_{h \to 0} \frac{f(w+h) - f(w)}{h}
\]

<div class="visual-image" data-src="../images/l02-derivative-slope.svg" data-alt="Line chart of the curve f of w equals 3 w squared over w from 0 to 4. Two dashed secant segments start at the highlighted point w = 1.5, with steps h = 0.5 and h = 0.1, and hug the curve increasingly closely; the solid tangent line through the same point is the limit they approach. A legend in the upper left names the point (w = 1.5, slope 9), the tangent and the secants." data-caption="Figure: secants through w = 1.5 with shrinking h approach the tangent, whose slope 9 is the derivative. Self-authored with diagram-design; source `visuals/l02-derivative-slope.html`."></div>

**What the chart shows:** the curve \(f(w) = 3w^2\). From the point \(w = 1.5\) (filled dot), two dashed secants are drawn — one with step \(h = 0.5\), one with \(h = 0.1\). The smaller step's line hugs the curve more tightly. The solid line is the **tangent**: the limit those secants approach. Its slope, 9, is \(f'(1.5)\). Text alternative: the numbers are in the table below.

### 2. Computing it: the power rule

For powers of \(w\), the rule is mechanical: **bring the exponent down and reduce it by one.**

\[
f(w) = 3w^2 \quad\Rightarrow\quad f'(w) = 3 \cdot 2\,w^{2-1} = 6w
\]

At \(w = 1.5\): \(f'(1.5) = 6 \times 1.5 = 9\). Two more rules we will need:

- **Constant multiple:** \((c \cdot f)' = c \cdot f'\) — a constant multiplier just rides along.
- **Square:** \(\tfrac{d}{dw} u^2 = 2u \cdot u'\) — used for every squared loss in this topic. The trailing \(u'\) factor is the chain rule arriving early: if \(u\) is itself a function of \(w\), the outer slope \(2u\) must still be multiplied by how fast \(u\) changes. When \(u\) *is* \(w\), \(u' = 1\) and the rule reduces to the familiar \(2w\). Section 4 makes this general and explains why the product appears.

### 3. Checking it numerically

Formulas can be misremembered; a slope measurement cannot. `code/l02_derivative.py` computes the secant slope at \(w = 1.5\) for shrinking \(h\) and compares it to the formula's 9:

```text
f(w) = 3w^2 at w = 1.5  (exact derivative f'(w) = 6w = 9)
           h         slope   error vs exact
     0.10000      9.300000      0.300000000
     0.01000      9.030000      0.030000000
     0.00100      9.003000      0.003000000
     0.00010      9.000300      0.000300000
     0.00001      9.000030      0.000030000
       exact      9.000000
```

Each tenfold shrink of \(h\) shrinks the error tenfold: the secant slope is marching toward 9. This numeric check is also how you can *verify by hand* — pick \(h = 0.01\), compute \(\frac{f(1.51) - f(1.5)}{0.01}\) with a calculator, and see 9.03. The derivative is not a trick of notation; it is a measurable slope.

### 4. The chain rule: a pipeline of small steps

Real learning pipelines are not single functions — a nudge to \(w\) passes through *several* functions before it reaches the output. For this lesson, a two-step pipeline is enough:

\[
g(w) = \tanh(3w)
\]

The outer function here is \(\tanh\) (pronounced "tan-h"): an **S-shaped curve that squashes any input into the range \((-1, 1)\)** — strongly positive inputs land just under 1, strongly negative ones just above −1, and the curve is almost flat once the input is far from zero. That flattening is not a defect; it is exactly why the pipeline's slope below is so small. (In Lesson 03, \(\tanh\) reappears in its real role: an *activation function* that turns a neuron's score into a smooth, learnable response.)

A nudge to \(w\) first moves the inner quantity \(u = 3w\); the move in \(u\) then moves the output \(\tanh(u)\). The **chain rule** says the whole pipeline's slope is the **product** of the steps' slopes:

\[
g'(w) = \underbrace{\frac{d\tanh}{du}\Big|_{u = 3w}}_{\text{outer slope}} \times \underbrace{\frac{du}{dw}}_{\text{inner slope}} = \big(1 - \tanh^2 u\big) \times 3
\]

(The derivative of \(\tanh\) is \(1 - \tanh^2 u\) — a standard result; the script verifies it numerically rather than asking you to trust it.)

<div class="visual-image" data-src="../images/l02-chain-rule-steps.svg" data-alt="Data-flow diagram with three stacked boxes: nudge w by 0.1, the input you control; u = 3w = 4.5, inner step, u moves 0.3; tanh(u) = 0.9998, outer step, output moves about 0.000148. A fourth highlighted box states the output slope 0.001481 equals 3 times 0.000494, the chain rule." data-caption="Figure: the chain rule on a two-step pipeline, with the numbers of the worked example. Self-authored with diagram-design; source `visuals/l02-chain-rule-steps.html`."></div>

**What the diagram shows:** the nudge travels down the pipeline. The inner step amplifies it ×3 (\(0.1 \to 0.3\)); the outer step \(\tanh\), evaluated at \(u = 4.5\), is nearly flat there, so it transmits only about \(0.000494\times\) of what it receives (\(0.3 \to 0.000148\)). Multiply: \(3 \times 0.000494 = 0.001481\) — the output moves 0.001481 per unit of input nudge. **That product is the chain rule.** Text alternative: this paragraph and the worked example below.

### 5. Following the derivative is learning in miniature

The script's last table walks *up* the curve \(f(w) = 3w^2\) from \(w = 1.5\), taking steps of \(0.1 \times\) the slope:

```text
Following the derivative uphill on f(w) = 3w^2 from w = 1.5, step 0.1:
step           w        f(w)        slope
   0      1.5000      6.7500       9.0000
   1      2.4000     17.2800      14.4000
   2      3.8400     44.2368      23.0400
   3      6.1440    113.2462      36.8640
   4      9.8304    289.9103      58.9824
   5     15.7286    742.1703      94.3718
  ->  the slope grows as w grows: walking WITH the derivative
```

Walk **with** the slope and the function climbs; walk **against** it — this is what training does to a loss — and it descends. This tiny loop is the whole idea of gradient descent, which [Lesson 05](05-gradient-descent.md) develops properly. Here it is in one line of arithmetic: \(w_{\text{next}} = w - 0.1 \times f'(w)\).

## Worked example — the chain rule, by hand

Compute \(g'(1.5)\) for \(g(w) = \tanh(3w)\), by hand:

| Step | Computation | Value |
|---|---|---|
| Inner quantity | u = 3 × 1.5 | 4.5 |
| Output | tanh(4.5) | 0.99975 |
| Inner slope | du/dw | 3 |
| Outer slope | 1 − tanh²(4.5) | 0.000494 |
| **Chain rule** | 3 × 0.000494 | **0.001481** |

(The math appears as plain text here to keep the table narrow on a phone; the same expressions are typeset in the key-concepts sections above.)

Verify numerically (third table of the script's output): secant slopes converge to 0.001481 as \(h\) shrinks. Two things to notice:

- **Small slopes multiply into smaller ones.** The near-flat outer step crushed a ×3 amplification down to almost nothing. In Lesson 06 this exact mechanism — products of many small slopes — is why deep networks can be hard to train.
- **The derivative is local.** At \(w = 0\) the same function has slope 3, not 0.0015. A derivative is a statement about *right here*, and it expires the moment the parameters change.

## Analogy: walking downhill in fog

**Think of it like this:** you stand on a hillside in thick fog. You cannot see the valley floor. But you can feel the slope under your feet, and that is enough to make progress: step in the steepest downhill direction, feel again, step again. The derivative is the feeling of the slope; the step size is how bold your stride is.

**Where the analogy stops:** the hillside is 2-dimensional; a real network's loss is a function of *millions* of parameters at once — a landscape no picture can show. The fog here is literal; in [Lesson 05](05-gradient-descent.md) it becomes *sampling noise* (each step's slope is estimated from a small batch, not the whole dataset). And the fog-walker can walk into a dip that is not the lowest point in the valley — networks really do this, and Lesson 07 shows why it is not always the disaster it sounds like.

## Checkpoint — explain it in your own words

Answer aloud, without notes, as if to a colleague:

1. **What is a derivative, and what is it for?** (60 seconds, no "slope" allowed.)

<details>
<summary>Check yourself</summary>
<p>Strong answer: "The derivative measures how sensitive a function's output is to a tiny change in its input, evaluated at one specific input value. It is for knowing which direction to move and how urgently — before changing anything, you can predict the effect of a small change." If you used only "steepness," say the sensitivity part aloud too: the number answers "output change per unit of input change, right here."</p>
</details>

2. **Teaching task:** draw the two-step pipeline (nudge → \(u = 3w\) → \(\tanh\)) on paper for a colleague and explain in under 90 seconds why the two slopes *multiply*. Then ask them: "if the outer step were even flatter, what happens to the product?" If they answer "it shrinks toward zero," they understood you.

## Self-check questions

1. Compute \(f'(2)\) for \(f(w) = 3w^2\).
2. What does the script's shrinking-\(h\) table demonstrate beyond the formula?
3. For \(g(w) = \tanh(3w)\): which step is the inner one, and what is its slope?
4. In the pipeline at \(u = 4.5\), why is the overall slope so small?
5. What does "the derivative is local" mean, and why does it matter for training?
6. The script walks *uphill*; training walks *downhill*. What, precisely, is different?

<details>
<summary>Answers</summary>
<p>1. \(6 \times 2 = 12\).</p>
<p>2. That the derivative is a *measurable* quantity, not just a formula: secant slopes converge to the formula's value as \(h\) shrinks.</p>
<p>3. The inner step is \(u = 3w\); its slope is 3.</p>
<p>4. \(\tanh\) is nearly flat at \(u = 4.5\) (its slope there is about 0.0005), and the chain rule multiplies that by the inner slope 3.</p>
<p>5. It describes the sensitivity at one point only; after any parameter update the slope is different, so it must be recomputed. That is why training recomputes gradients every step.</p>
<p>6. Only the sign/direction: \(w_{\text{next}} = w + \eta f'(w)\) climbs, \(w - \eta f'(w)\) descends. Training subtracts because it *minimizes* a loss.</p>
</details>

## Exercise — follow the derivative down

**Task:**

1. Create `exercises/l02_descent_log.py`. **Write the walking loop from the update rule in section 5** (\(w_{\text{next}} = w - 0.1 \times f'(w)\)) — no listing to copy from; it is three lines inside a `for` loop — but (a) walk **downhill** on the *loss* \(L(w) = (w - 3)^2\) starting from \(w = 0\), and (b) **log every step**: step number, \(w\), \(L(w)\), and \(L'(w)\).
2. Run it with step size \(\eta = 0.1\) for 10 steps. Then run again with \(\eta = 1.1\) and \(\eta = 0.01\).
3. For each of the three runs, write one sentence: where does \(w\) end up, and what did the step size do to the journey?

**Hand check first:** \(L'(w) = 2(w-3)\). At \(w = 0\): \(L' = -6\). Predict the first two values of \(w\) before running.

**Observable success criteria:** the log shows \(L\) decreasing toward 0 for \(\eta = 0.1\) (final \(w\) near 3); for \(\eta = 1.1\) the values of \(w\) oscillate with growing amplitude (diverging); for \(\eta = 0.01\) the values approach 3 but have barely moved after 10 steps. Your sentences state the trade-off: step size controls both speed and stability.

A worked solution and reference numbers are in the [answer key](../exercises/03-answer-key.md) (it is titled "Lesson 02" — the file keeps its original name; Lesson 03's key lives in the same file). Attempt the exercise before opening it.

## Summary

- The **derivative** \(f'(w)\) is the output-change-per-input-change at one point — a measurable slope, not just a formula [1].
- **Power rule:** bring the exponent down, reduce by one. **Square rule:** \(\frac{d}{dw}u^2 = 2u\,u'\).
- The **chain rule**: a pipeline's slope is the *product* of its steps' slopes [1]. Applied backward through a network, it becomes backpropagation (Lesson 06).
- Small slopes multiply into smaller ones — foreshadowing both \(\tanh\)'s flatness and deep networks' training difficulty.
- Walking *with* the slope climbs; walking *against* it descends. Training a network is the descent version, done on a loss, millions of times.

## Next step

You can now measure sensitivity. [Lesson 03](03-one-neuron.md) builds the thing whose sensitivity we will measure: a single artificial neuron — what it computes, and why the *smoothness* of its activation function is the difference between a machine that can learn and a machine that cannot.

## References

Numbers refer to the [bibliography](../references/bibliography.md).

- [1] Goodfellow, Bengio & Courville (2016), *Deep Learning*, MIT Press — free official HTML; derivatives and the chain rule are standard calculus, stated here as used in Ch. 8's gradient-based optimization.

**Visuals:** both diagrams are self-authored with the diagram-design skill (sources in `visuals/`, exports in `images/`).
