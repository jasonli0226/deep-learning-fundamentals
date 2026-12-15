# Lesson 05 — Gradient descent: learning by walking downhill

**In this topic:** [Lesson 01 — Why deep learning?](01-why-deep-learning.md) · [Lesson 02 — Just enough calculus](02-just-enough-calculus.md) · [Lesson 03 — One neuron](03-one-neuron.md) · [Lesson 04 — Layers and loss](04-layers-and-loss.md) · Lesson 05 — Gradient descent · Lesson 06 — Backpropagation · Lesson 07 — Overfitting · Lesson 08 — The training loop · Lesson 09 — What's next

> **Where we are:** Lessons 03–04 built the machine (a two-hidden-neuron network) and taught it to measure its own wrongness (the loss). Lesson 04 ended with one measured number — the sensitivity of the loss to a nudge of one parameter. This lesson completes that promise: one such number for **every** parameter, a rule for using them all at once, and the first real training run of the course.

---

## Learning objectives

By the end of this lesson you can:

1. Define the **gradient** in plain language: one number per parameter, each answering "if I nudge *this* parameter, does the loss go up or down — and how urgently?"
2. State the **update rule** \(w \leftarrow w - \eta \, \nabla L\), and explain what each part does without invoking any new notation.
3. Predict, then verify, what a **learning rate** that is too small, about right, and too large does to the loss curve.
4. Distinguish **computing the gradient** (finding the slopes) from **taking the step** (the update rule) — the two halves of training that Lesson 06 and the optimizer split between them.

**New vocabulary:** gradient, learning rate (η), update rule, local minimum, diverge.

**Prerequisites:** Lessons 02–04 (derivative, chain rule, the two-hidden-neuron network, the loss).

**Time:** about 1.5 hours.

---

## 1. The question this lesson answers

The network of Lesson 04 is complete in a strange way: it can compute an answer (forward pass), it can measure how wrong the answer is (the loss), and it can even answer the sensitivity question for *one* parameter at a time — Lesson 04 nudged the output weight on \(h_1\) by +0.1 and watched the loss rise by 0.0031.

But a network with nine parameters that can only ask about them one nudge at a time still cannot learn, for two reasons:

- **Speed.** Nudge-and-measure costs one *forward pass per parameter per step*. Real networks have millions of parameters; "try everything and see" is not a plan.
- **Direction.** Even knowing each parameter's sensitivity separately doesn't say what to *do* when some nudges would help and others would hurt. We need a rule that turns nine numbers into one coherent move.

The rule is almost 180 years old — Cauchy proposed it in 1847 for solving simultaneous equations [15] — and it is the beating heart of the whole field: **gradient descent**. Everything else in this course — backpropagation (Lesson 06), the training loop (Lesson 08) — exists to feed it.

### Start with one parameter

Everything generalizes, so begin with a loss that depends on a single parameter \(w\):

\[
L(w) = (w - 3)^2
\]

The minimum is at \(w = 3\) (loss 0). Lesson 02's derivative tells us the slope anywhere: \(L'(w) = 2(w-3)\). At \(w = 0\) the slope is −6: the loss is *falling* as \(w\) increases, steeply. So the sensible move is *increase* \(w\) — go **against** the slope's sign, by an amount proportional to how steep it is:

\[
w_{\text{next}} = w - \eta \times L'(w)
\]

That is the entire update rule. The \(\eta\) (Greek eta, pronounced "ay-ta") is the **learning rate**: how bold the stride is. With \(\eta = 0.1\) from \(w = 0\):

| step | \(w\) | \(L(w)\) | slope \(L'(w)\) |
|---|---|---|---|
| 0 | 0.0000 | 9.0000 | −6.0000 |
| 1 | 0.6000 | 5.7600 | −4.8000 |
| 2 | 1.0800 | 3.6864 | −3.8400 |
| 3 | 1.4640 | 2.3593 | −3.0720 |
| 4 | 1.7712 | 1.5099 | −2.4576 |
| 5 | 2.0170 | 0.9664 | −1.9661 |
| 6 | 2.2136 | 0.6185 | −1.5729 |

Two things to notice, because both generalize:

- **The loss falls every step** — the walk works.
- **The steps shrink as the slope flattens.** Near the minimum the slope is small, so the update \(\eta \times \text{slope}\) is small: the walk slows down as it arrives. Gradient descent has a built-in cruise control.

<div class="visual-image" data-src="../images/l05-descent-curve.svg" data-alt="Line chart of the loss curve L of w equals w minus 3, squared, over w from minus 0.4 to 6.2, with the minimum at w = 3 marked. Four accent dots at w = 0, 0.6, 1.08 and 1.46 mark the first descent steps from w = 0 with learning rate 0.1. Between consecutive dots a dashed horizontal segment shows the sideways move (learning rate times slope) and a short vertical arrow drops to the next point on the curve. The first move is annotated: slope minus 6, move minus 0.6. The dots climb the curve toward the minimum and get closer together." data-caption="Figure: gradient descent on one parameter — each step moves against the slope by η × slope, then drops onto the curve. Self-authored with diagram-design; source `visuals/build_visuals.py`."></div>

**What the chart shows:** the loss curve with the first four steps drawn on it. Each step's horizontal run is \(\eta \times\) slope (step 1: \(0.1 \times -6 = -0.6\)), and the vertical arrow is the drop onto the curve at the new \(w\). The gaps shrink: near the minimum, smaller slopes mean smaller steps. Text alternative: the table above.

### The same walk, three learning rates

Same curve, same start, three different \(\eta\) values — the loss after each of 10 steps:

| η | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.01** | 9.000 | 8.644 | 8.301 | 7.973 | 7.657 | 7.354 | 7.062 | 6.783 | 6.514 | 6.256 | 6.008 |
| **0.1** | 9.000 | 5.760 | 3.686 | 2.359 | 1.510 | 0.966 | 0.618 | 0.396 | 0.253 | 0.162 | 0.104 |
| **1.1** | 9.000 | 12.960 | 18.662 | 26.874 | 38.698 | 55.726 | 80.245 | 115.553 | 166.396 | 239.610 | 345.038 |

- **Too small (0.01):** real progress, but after 10 steps the loss is still 6.0 — the walker is tiptoeing.
- **About right (0.1):** steady fall toward zero.
- **Too large (1.1):** the loss *grows* without bound — each step overshoots the minimum so badly that it lands farther from the bottom than before, and the overshoot compounds. The walk **diverges**.

This trade-off is not a corner case; it is *the* knob practitioners tune more than any other [1][2]. Goodfellow et al. put it exactly: a too-large learning rate produces "violent oscillations, with the cost function often increasing significantly," while too small means "learning proceeds slowly" and can stall at a high cost [1]. And note it is a genuine trade: step size controls **speed** and **stability** at once. There is no universally right value — which is why Lesson 08's training loop will treat the learning rate as an explicit, visible choice.

## 2. From one slope to the gradient

Now back to the real network. Its loss depends on **nine** parameters, and the sensitivity question applies to each one independently:

> *If I nudge this parameter (holding the other eight still), does the loss go up or down — and how urgently?*

Nine parameters, nine answers. The vector holding all of them is the **gradient** of the loss, written \(\nabla L\) ("grad L"; the nabla symbol is decoration — the content is just "all the slopes at once").

Lesson 04 measured one row of that vector by nudging the output weight on \(h_1\) and re-running the forward pass. Here is the completed table — every parameter nudged by +0.1, loss re-measured each time (from `code/l04_gradient_descent.py`, Table 3):

| parameter | before | after | L before | L after | change |
|---|---|---|---|---|---|
| w(x1→h1) | +0.60 | +0.70 | 0.0252 | 0.0397 | **+0.0145** |
| w(x2→h1) | −0.40 | −0.30 | 0.0252 | 0.0566 | **+0.0314** |
| b(h1) | +0.00 | +0.10 | 0.0252 | 0.0516 | **+0.0264** |
| w(x1→h2) | −0.30 | −0.20 | 0.0252 | 0.0631 | **+0.0379** |
| w(x2→h2) | +0.50 | +0.60 | 0.0252 | 0.0583 | **+0.0331** |
| b(h2) | +0.20 | +0.30 | 0.0252 | 0.0453 | **+0.0201** |
| out-w(h1) | +1.00 | +1.10 | 0.0252 | 0.0283 | **+0.0031** |
| out-w(h2) | +0.80 | +0.90 | 0.0252 | 0.0425 | **+0.0173** |
| out-b | +0.10 | +0.20 | 0.0252 | 0.0650 | **+0.0398** |

Read the last column as the lesson's punchline: **at the current parameter values, every one of these nudges hurts.** All nine changes are positive — which means all nine gradients are positive, which means the update rule says: nudge all nine *downward* — that is, subtract \(\eta \times\) slope, so a parameter that is already negative (like w(x2→h1) at −0.40) becomes more negative still. The direction is not a guess; it is what the measurements say.

(Magnitudes matter too: the output bias's +0.0398 is ten times the out-w(h1) change of +0.0031. The gradient doesn't just point, it prioritizes — steeper directions get moved harder, because the update is \(\eta \times\) slope, not a fixed nudge.)

One honesty note before we use these numbers: the table above *measures* each slope with a +0.1 nudge — a finite-difference estimate, exactly like Lesson 02's secant slopes. It works at this scale (9 parameters, tiny network). It does not scale, and Lesson 06's entire purpose is to replace this measuring with the chain rule. (The code script's descent uses the same nudge-and-measure idea, but with a two-sided nudge of ±0.000001 — a far more accurate slope estimate; the worked example below reconciles the two.) What never changes is the *meaning* of the numbers: one sensitivity per parameter.

## 3. The update rule, on all nine at once

The 1-D rule generalizes word for word:

> **Move every parameter a little, in the direction that lowers the loss, by an amount proportional to how urgently the loss responds to it.**

In symbols — the only line of notation this course asks you to memorize:

\[
w \leftarrow w - \eta \, \nabla L
\]

Read it aloud: *"w becomes w minus eta times grad L."* Each part earns its place:

- **\(w\)** — one parameter (in practice: every parameter, each with its own gradient entry).
- **\(\eta\)** — the learning rate: how bold the stride is (Section 1's trade-off).
- **\(\nabla L\)** — the gradient: the per-parameter sensitivity of the loss *right here*.
- **the minus sign** — descent. The gradient points the way the loss *rises*; learning steps against it.

Applying it to the network at the Lesson 04 initial values with \(\eta = 0.1\):

| step | loss |
|---|---|
| 0 | 0.025194 |
| 1 | 0.008875 |
| 2 | 0.004568 |
| 3 | 0.002534 |
| 4 | 0.001449 |
| 5 | 0.000836 |
| 6 | 0.000483 |
| 10 | 0.000055 |

The loss falls by more than a factor of 450 in ten steps. **This is training.** Not a metaphor, not a simplified toy: the same loop, with better gradients (Lesson 06) and more data (Lesson 08), is what trains every network in production today. The only thing "toy" here is the size.

And the learning-rate trade-off transfers unchanged from one parameter to nine — same network, same start, three rates (script Table 5):

| η | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **0.01** | 0.025 | 0.022 | 0.019 | 0.017 | 0.015 | 0.013 | 0.012 | 0.011 | 0.010 | 0.010 |
| **0.1** | 0.025 | 0.009 | 0.005 | 0.003 | 0.001 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 |
| **0.7** | 0.025 | 0.875 | 3.958 | 36.169 | 290.098 | 123.263 | 1259.901 | 12899.073 | 132084.192 | diverges |

Notice the η = 0.7 row is *not monotone* (290 → 123 at step 5): the walk is overshooting the minimum, briefly landing closer by luck, then compounding worse. That flicker before the blow-up is what real diverging runs look like — a loss curve that bounces and then takes off is a learning-rate warning sign you will learn to recognize in Lesson 08. (The script prints its huge losses capped at 999,999 with a `+` marker once the true value passes it — the diverging walk never comes back.)

<div class="visual-image" data-src="../images/l05-lr-compare.svg" data-alt="Line chart, loss divided by starting loss on a log scale from 0.01 to 100,000, against training step 0 to 9, for the Lesson 04 network at three learning rates. All three series start at ratio 1. The lr 0.01 line falls gently to about 0.4 by step 9; the lr 0.1 line, highlighted in the accent color, falls steeply to about 0.004; the lr 0.7 line rises past 5,000 with an arrowhead marking that it keeps rising off the top of the chart. A caption strip below reads: one dial, three walks — step size sets speed and stability." data-caption="Figure: the learning rate decides the walk — loss (relative to start) for three learning rates on the real network. Self-authored with diagram-design; source `visuals/build_visuals.py`."></div>

**What the chart shows:** the same three runs, plotted as loss-relative-to-start on a log scale (the diverging run leaves any linear axis within two steps). The flat-footed 0.01 walk has made only 2.5× of progress by step 9; the 0.1 walk is down ~250×; the 0.7 walk has exploded past 5,000× and is still climbing (arrowhead). Text alternative: the table above and the script's Table 5.

## 4. The boundary: where descent can go wrong

Two honest caveats, both visible in the script's output.

### The learning rate, again — now with a failure mode that has a name

Too large does not merely "train badly." It **diverges**: parameters are flung so far that the loss grows every step and never returns. Too small is less dramatic but just real: the run looks alive (loss falls every step!) and is still effectively nowhere after 10 steps. A loss curve that falls glacially is a *too-small learning rate* diagnosis; one that bounces then explodes is *too large*.

### Descent is local: the nearest dip wins

The fog-walking analogy from Lesson 02 made one quiet promise: you follow the slope *under your feet*. That means gradient descent walks into **whatever dip is nearest to where it starts** — a **local minimum** — with no guarantee that dip is the deepest one available.

Does that bite in practice? Run the same descent twelve times from twelve different random starting points (script Table 6, seed fixed for reproducibility). After 80 steps each:

```text
  init  1: loss after 80 steps = 0.0000     init  7: loss after 80 steps = 0.2335
  init  2: loss after 80 steps = 0.0000     init  8: loss after 80 steps = 0.0000
  init  3: loss after 80 steps = 0.2395     init  9: loss after 80 steps = 0.0000
  init  4: loss after 80 steps = 0.0000     init 10: loss after 80 steps = 0.0000
  init  5: loss after 80 steps = 0.0000     init 11: loss after 80 steps = 0.0000
  init  6: loss after 80 steps = 0.0000     init 12: loss after 80 steps = 0.0000
```

Two of twelve walks are still far from zero after 80 steps: each fell into its own nearest dip, and two dips are slow, flat basins that need many more steps to crawl out of. On this tiny problem, patience (or a restart) fixes it — but on real networks, some dips hold permanently, and the standard mitigations are **random restarts** (run several walks, keep the best) and **better initialization** (start the walk somewhere sensible — Lesson 08's loop will initialize deliberately, not at zero) [1].

> **Keep this in perspective.** Local minima are a real property of the algorithm, not a reason to distrust the whole enterprise. Researchers studying why descent works so well on deep networks found that in high dimensions the *saddle points* — places where the slope is flat in every direction but which are not minima at all — vastly outnumber the true minima, and that plain gradient descent passes through most of them [14]. Goodfellow et al. summarize the modern view: for large networks, most local minima have low loss, and finding the true global minimum is not important [1]. The concern returns only when a model's loss plateaus mysteriously high — a diagnosis you are now equipped to consider.

**Checkpoint:** in one sentence each — *what is the gradient, and what is the learning rate?* *(Strong answers at the end of the lesson.)*

## 5. The two halves of training — the vocabulary Lesson 06 needs

Here is the distinction the course's next lesson turns on, stated now so it has somewhere to live:

- **Computing the gradient** — *who's to blame, and by how much?* Finding every parameter's sensitivity to the loss. This lesson did it by nudging and measuring, which does not scale.
- **Taking the step** — *what do we do about it?* The update rule \(w \leftarrow w - \eta \nabla L\). Cheap, simple, and fully specified as of this lesson.

**Gradient descent is the second half.** It assumes the gradients are handed to it and acts on them. The unsolved problem — how to get nine gradients, or nine million, without nine million forward passes — is **backpropagation**, and it is all of Lesson 06. Frameworks keep the split visible: in PyTorch, `loss.backward()` computes gradients; `optimizer.step()` takes the step [10]. (Lesson 08 makes that concrete.)

Keep the two apart and the rest of the course is tidy: Lesson 06 fills the first half; Lesson 08 assembles both halves into the loop you will write yourself.

## Analogy: the fog walk, with a stride dial

**Think of it like this:** Lesson 02's fog walk now has equipment. The gradient is the slope you feel under your feet — but extended: at every point you stand on, you feel *nine* slopes at once, one per direction the terrain has. The learning rate is a **stride dial**: a bold stride descends fast but can throw you over the ridge into a worse valley (η = 0.7); a timid shuffle is safe and slow (η = 0.01). The update rule is the stride itself: against each felt slope, proportional to its steepness.

**Where the analogy breaks:** (1) A hillside is 2-D; the network's loss landscape is 9-dimensional here and million-dimensional in real networks — there are directions the "hillside" metaphor cannot show, and the fog-walker's *intuition* for "the steepest way down" is exactly right but exactly unvisualizable. (2) The walker eventually *stands still* at a dip; gradient descent on a real network keeps taking small steps in flat regions too, and (3) the walker can see the valley they've fallen into, while the network can only ever measure the slope *right here* — it has no way to know a better dip exists elsewhere. When the analogy has done its job — direction = against the felt slope, size = the dial — drop it and keep the arithmetic.

## Worked example — one full training step, by hand

Do this once with a pencil and the whole idea stops being abstract. One parameter of the network — the output bias `out-b`, value 0.10 — and one question: *what does one descent step do to it?*

From the nudge table: nudging `out-b` by +0.1 changed the loss by +0.0398, so the slope of the loss with respect to this parameter is approximately

\[
\frac{\Delta L}{\Delta w} \approx \frac{+0.0398}{+0.1} = +0.398
\]

(We can do better than "approximately" with algebra — Lesson 06's job — but the measured slope is the same quantity, honestly estimated. Here it is *exactly* computable by hand, which is why this parameter is the worked example: with the loss \(L = \tfrac{1}{2}\!\left[(y_1 - 1)^2 + (y_2 - 0)^2\right]\) and both predictions containing the bias term directly, the slope works out to

\[
(y_1 - 1) + (y_2 - 0) = +0.0946 + 0.2035 = +0.2981.
\]

The +0.1 nudge *over*-estimates it slightly — the loss curves upward in this parameter (Lesson 02's convex case), so the secant slope between two points lies above the true tangent; the estimate improves as the nudge shrinks, exactly as Lesson 02's secants did.)

Now the update, with \(\eta = 0.1\):

\[
\text{out-b} \leftarrow 0.10 - 0.1 \times 0.2981 = 0.10 - 0.0298 = 0.0702
\]

Sanity-check the *direction* before admiring the arithmetic: the bias is currently **+0.10**, and both predictions came out **too high** (y₁ = 1.0946 vs target 1.0; y₂ = 0.2035 vs target 0.0). A smaller bias pulls *both* predictions down. The update lowered the bias: 0.10 → 0.0702. ✓ Descent moved the parameter in exactly the direction the error story says it should go. That direction-check — "did it move the way the errors say it should?" — is a habit worth building now; it is how practitioners catch wrong gradients in Lesson 06.

The real step does this for **all nine parameters at once**, and the batch loss fell from 0.0252 to 0.0089 in that one step (script Table 4, step 1) — the other eight parameters took their share of the blame in the same move.

## Checkpoint — explain it in your own words

Answer aloud, without notes, as if to a colleague:

1. **What is the gradient, and what is the learning rate?** (60 seconds, no symbols needed.)

<details>
<summary>Check yourself</summary>
<p>Strong answer: "The gradient is the collection of per-parameter sensitivities of the loss — one number per parameter, each saying whether nudging that parameter up would raise the loss and by how much, all measured at the current values. The learning rate is the step-size multiplier: what fraction of each gradient we apply per update. Together: move every parameter a little against its own gradient, scaled by the learning rate." If you said "the gradient is a slope," add the *one per parameter* part — the vector idea is the point.</p>
</details>

2. **Teaching task:** draw the 1-D loss curve (a parabola) on paper, mark a starting point left of the minimum, draw the arrow for one descent step, and narrate the update rule to a colleague in under 90 seconds. Then ask: "what happens to the arrow as we get close to the bottom?" If they answer "it shrinks, because the slope shrinks," they understood the cruise control.

## Self-check questions

1. In the nudge table, all nine changes are positive. What does the update rule therefore do to all nine parameters, and why is "all in the same direction" not suspicious?
2. The η = 0.7 row of the learning-rate table dips at step 5 (290 → 123) before exploding. Why is a *dip* in a diverging loss curve still a bad sign?
3. The script measures each gradient with a +0.1 nudge. The worked example found the exact slope of `out-b` is +0.2981 but the nudge gives +0.398. Which estimate does the update rule want, and why is the cruder one usable for now?
4. Two of the twelve random restarts were still far from zero after 80 steps. What would you try first if a real training run behaved that way, and what does the outcome on this toy problem (they escape with more steps) suggest about how alarming it is?
5. Which half of training does `optimizer.step()` in PyTorch correspond to, and what does `loss.backward()` do? (One phrase each is enough; Lesson 08 details it.)

<details>
<summary>Answers</summary>
<p>1. Every parameter moves *down* (against a positive gradient). It is not suspicious: all nine gradients being positive is just what the measurements say at this particular parameter setting — the loss is currently *below* target on both emails, so every parameter that inflates the predictions is (locally) harmful. After a few steps the signs will differ; the rule handles that automatically.</p>
<p>2. The dip means the walk is overshooting: it landed closer to the minimum by luck on one step, then took a still-larger step from there. Overshoot + compounding is the divergence mechanism; a monotone *rise* is simply the same thing without the lucky landing. Treat any non-monotone growth as a too-large learning rate.</p>
<p>3. The exact one — the update rule wants the true instantaneous slope. The +0.1 nudge over-estimates it because the loss curves upward here, so the secant slope lies above the tangent (Lesson 02's convex case). It is usable for now because the direction is right and the error shrinks with smaller nudges; Lesson 06 replaces the measurement with exact computation.</p>
<p>4. First: raise the learning rate or train longer and watch the curve — slow-flat-basin behavior is often patience-fixable. The toy outcome (both slow walks escape by step ~240) suggests caution before diagnosing a hard local minimum: confirm the loss has genuinely plateaued and the gradient is genuinely tiny before blaming the dip.</p>
<p>5. `optimizer.step()` takes the step — gradient descent, the update rule. `loss.backward()` computes the gradients — the part Lesson 06 teaches.</p>
</details>

## Exercise — train it yourself, then break it on purpose

**Task:**

1. Run `python code/l04_gradient_descent.py` from the topic folder. Find the *Descent on the real network* table and confirm the loss trajectory matches §3's table.
2. **By hand, on paper:** run three steps of gradient descent on \(L(w) = (w-3)^2\) from \(w = 0\) with \(\eta = 0.1\) — exactly the table in §1 — and verify your \(w\) values against it. Then repeat with \(\eta = 1.1\) for three steps and confirm the loss grows (12.96 after step 1).
3. **Predict, then verify:** before running, predict what each of \(\eta = 0.01,\ 0.1,\ 0.7\) does on the network (one sentence each). (§3 already showed you these runs; base each prediction on *why* — speed, stability — not on memory of the numbers.) Run the script's Table 5 and score your predictions.
4. **The knob, quantified:** from Table 5, by what factor is the η = 0.1 run's loss smaller than the η = 0.01 run's after 10 steps? Write one sentence of the form "a 10× learning-rate change bought a ___× improvement in speed here" — and note what price the larger rate paid (check η = 0.7's row for the failure mode).

**Observable success criteria:** your hand-run values match the table to 4 decimal places; three prediction sentences exist *before* you look at Table 5; the factor in part 4 is grounded in the script's printed numbers (≈ 160, from 0.0089 / 0.000055); and each of the three sentences in part 3 names speed, stability, or both.

A worked solution and reference numbers are in the [answer key](../exercises/05-answer-key.md). Attempt the exercise before opening it.

## Summary

- The **gradient** is one sensitivity number per parameter, all measured at the current values: the loss's response to nudging each parameter individually [1][2].
- The **update rule** \(w \leftarrow w - \eta \nabla L\) moves every parameter a little against its own gradient; the **learning rate** η sets the stride [1][2].
- The learning rate is a genuine trade-off — too small never arrives, too large diverges — and it is the same trade on one parameter and on nine [1][2].
- Descent is **local**: it falls into the nearest dip. Restarts and better initialization are the standard mitigations; on small problems patience often suffices [1].
- Training has two halves: **computing the gradient** (this lesson measured it; Lesson 06 computes it properly) and **taking the step** (this lesson's update rule, used unchanged for the rest of the course).

## Next step

One gap remains, and it is the gap that mattered in 1986 and still matters: the nudge-and-measure trick for gradients costs one forward pass per parameter — hopeless for real networks. Lesson 06 replaces it with the chain rule run backward through the network: **backpropagation**, the algorithm that computes every gradient in one sweep. You already own every concept it needs. *(Lesson 06 is in drafting — its breadcrumb above will link here as soon as it is published.)*

## Answers to in-text checkpoints

- **§4:** *Gradient:* one sensitivity number per parameter, measured at the current values — "nudge this up: does the loss rise, and how fast?" *Learning rate:* the step-size multiplier — how much of that gradient to apply per update; it trades speed against stability.

## References

Numbers refer to the [bibliography](../references/bibliography.md).

- [1] Goodfellow, Bengio & Courville (2016), *Deep Learning*, MIT Press — free official HTML; gradient-descent-based learning (Ch. 5), optimization and learning rates (Ch. 8, §8.3.1: too-large → oscillations/increasing cost, too-small → slow learning), local minima and saddle points in practice (Ch. 8, §8.2).
- [2] Zhang, Lipton, Li & Smola, *Dive into Deep Learning* (interactive edition, PyTorch, 2026) — minibatch SGD and learning-rate choice (Ch. 9).
- [10] PyTorch — `torch.optim.SGD` semantics (update θ ← θ − lr·grad) and the backward/step split; see bibliography.
- [14] Dauphin, Pascanu, Gulcehre, Cho, Ganguli & Bengio (2014), "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization," *NeurIPS* — saddle points, not local minima, are the main obstacle in high-dimensional loss surfaces; entry in `references/bibliography.md`.
- [15] Cauchy (1847) — the 1847 origin of the gradient-descent method; entry in `references/bibliography.md`.

**Visuals:** both diagrams self-authored with the diagram-design skill (sources in `visuals/build_visuals.py`, exports in `images/`); all numbers traceable to `code/l04_gradient_descent.py`.
