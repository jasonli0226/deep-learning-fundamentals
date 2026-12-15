# Lesson 01 — Why deep learning? From hand-crafted features to learned ones

**In this topic:** [Lesson 01 — Why deep learning?](01-why-deep-learning.md) · Lesson 02 — Just enough calculus · Lesson 03 — One neuron · Lesson 04 — Layers and loss · Lesson 05 — Gradient descent · Lesson 06 — Backpropagation · Lesson 07 — Overfitting · Lesson 08 — The training loop · Lesson 09 — What's next

---

## Learning objectives

By the end of this lesson you can:

1. State the two recipes: **traditional ML** (a human designs the features; the model learns only the weights) and **deep learning** (the network learns the features and the weights together, end to end) [1][2].
2. Explain *why* the switch happened: feature engineering does not scale to raw, high-dimensional data like pixels and audio — and the cost of hand-designed features grows exactly where the tasks become most valuable [1][2].
3. Name two domains where deep learning dominates (vision, speech/translation) and two where it usually does not (small tabular datasets, tiny-data problems — classical methods often still win) [1][2].
4. Use the term **learned representation** correctly — and say what "learning" must mean for it to be possible, which is the question Lesson 02 answers.

**Prerequisites:** none beyond general software experience. This lesson has **no math and no code** — it exists so that everything after it has a *reason*.

**Time:** about 1 hour.

---

## The question this course answers

You have heard the claims: models that recognize faces, transcribe speech, translate between languages, generate text. The machinery behind all of them is **deep learning** — and despite the mystique, its core is one idea you can hold in your head:

> Stop *designing* the important intermediate steps. Let the machine *learn* them from data.

This course explains how a machine learns those steps — all the way down to the arithmetic. But before the arithmetic, you deserve the story of *why anyone wanted this*, because the story explains the shape of everything that follows.

## Key concepts

### 1. The traditional recipe: features designed, weights learned

Almost all machine learning before deep learning followed the same two-step recipe [1]:

1. **A human designs the features.** Decide what matters about each example, and write code that turns raw data into those numbers.
2. **A simple model learns the weights.** A small, well-understood algorithm (logistic regression, decision trees, gradient-boosted trees) takes those numbers and learns how much each one matters.

<div class="visual-image" data-src="../images/l01-features-shift.svg" data-alt="Two-column comparison diagram. Left column titled traditional ML, a human designs the features: raw data flows to a box tagged human labelled hand-crafted features, designed by experts, then to a box labelled simple model, learns the weights, then to a decision box. Right column titled deep learning, the network learns the features: raw data flows through two boxes tagged learned, learned layer 1 and learned layer 2, into a decision box with no feature design step. A bottom strip states the shift: hand-crafted to learned; every upstream step becomes learnable, given enough data." data-caption="Figure: the same task, two recipes. In traditional ML the boundary between human work and learning sits high; deep learning moves the boundary so that everything upstream of the decision is learned. Self-authored with diagram-design; source `visuals/l01-features-shift.html`."></div>

**What the diagram shows:** the same pipeline drawn twice. On the left, only the final weighting step is learned — everything above it is human design. On the right, the intermediate layers are part of the learned system. The single sentence version: **deep learning moves the human-designed/learned boundary from "just above the decision" down to "just above the raw data."** Text alternative: the two columns listed above.

This recipe is not stupid — it is excellent, and for many problems it is still the right choice. Our course's own running example starts here.

**The email filter, traditional edition (illustrative).** To build a spam flag the 2005 way: a human decides that suspicious words, message length, and unknown senders matter; writes code to count them; and a logistic regression learns how much each counts. The features are *designed by understanding what spam looks like*. The model only fills in the numbers [1].

### 2. Where the recipe breaks: features nobody can write

The recipe's power is human insight; its ceiling is also human insight. Two things break it:

**Raw, high-dimensional inputs.** A row of a spreadsheet has a handful of columns — a human can look at them and know which matter. A photograph has millions of pixels, and *no single pixel means anything*. What makes "a cat" is a pattern spread across thousands of pixels: edges, textures, ear shapes, whisker arrangements. Nobody can write `if`-conditions for that. The same is true for audio waveforms and free text [1][2].

Before deep learning, the vision community spent **decades** hand-engineering feature extractors — filters and descriptors like Canny edges (1986) and SIFT keypoints (2004) — to convert raw pixels into something a classifier could use [2]. It worked, sort of. But each new task meant new years of expert labor, and the ceiling stayed low.

**The cost curve points the wrong way.** Hand-designing features takes expert human time, and the tasks where machine learning is most valuable (perception, language) are exactly the tasks where features are hardest to design [1]. So as ambition grew, the traditional recipe got *more* expensive rather than better — a bad trade.

### 3. The deep-learning bet: learn the features too

Deep learning's proposal is blunt: make the intermediate features themselves **parameters of the model** and learn them from data, the same way the weights were always learned [1][2]. A deep network is a stack of simple, trainable layers; each layer transforms its input into a slightly more useful representation, and the whole stack is tuned jointly toward the final task [1].

This is the meaning of the phrase **learned representation**: an intermediate description of the data that was *discovered by training*, not designed by a person. In vision networks the lower layers reliably learn edge- and texture-like detectors, and higher layers compose them into part- and object-like detectors — the folklore summary "edges → parts → objects" is broadly right, though the learned hierarchy is messier than the slogan suggests [1][2].

<div class="visual-image" data-src="../images/l01-when-dl.svg" data-alt="Rule-of-thumb strip in two stacked bands. Top band, tagged classical ML often wins: small, structured tabular data — rows of counts, prices, sensor readings, often under about ten thousand rows; below it, gradient-boosted trees, logistic regression, and random forests — faster, cheaper, interpretable, and hard to beat here. Bottom band, tagged deep learning dominates: large or raw perceptual data — images, audio, video, free text, millions of examples; below it, nobody can hand-write the features — which pixels make a cat? Learned wins." data-caption="Figure: a rule of thumb, not a law — deep learning earns its complexity only where features cannot be hand-written or data is abundant. Self-authored with diagram-design; source `visuals/l01-when-dl.html`."></div>

**What the diagram shows:** the decision strip. Deep learning is not a universal upgrade; it is a trade. Its costs — lots of data, lots of compute, poor interpretability — buy the ability to learn features nobody could design. Where features *are* designable and data is small, classical methods are usually faster, cheaper, and easier to interpret — and often more accurate [1][2]. Text alternative: the two bands, as written above.

### 4. The honest ledger: what the bet costs

Saying "deep learning won" without the costs is marketing, not teaching. The ledger:

| | Traditional ML | Deep learning |
|---|---|---|
| Feature design | Human, per task | Learned from data [1] |
| Data appetite | Works on hundreds of rows | Usually wants thousands to millions [1][2] |
| Compute | Modest | Large (GPUs) [2] |
| Interpretability | Features are human-readable | Learned features are not [1] |
| Best territory | Small/medium tabular data | Raw perceptual data, large datasets [1][2] |

Two rows of that table are worth dwelling on. **Interpretability is a real loss:** the traditional spam filter can tell you *why* (too many suspicious words); a learned model mostly cannot. And **"not automatically better" is the misconception this course plants first** — on small tabular problems, gradient-boosted trees routinely beat neural networks, and reaching for deep learning there is a beginner's error [2]. Lesson 07 will make "bigger ≠ better" concrete with a deliberate overfitting demo.

### 5. Where the bet paid: the shift in one paragraph

The bet paid off where the old recipe was weakest. In vision, a deep network trained directly on pixels decisively outperformed decades of hand-engineered pipelines on the ImageNet benchmark in 2012 — the field's public turning point [2]. Speech, translation, and later language followed the same pattern [2]. And because the learned layers *replace* task-specific feature engineering, the same basic machinery — stacked trainable layers trained end to end — now serves all of those domains; that generality is why one course can teach "deep learning" rather than a zoo of task-specific systems [1][2]. Lesson 09 returns to this: the architectures differ, the learning machinery you will learn in Lessons 02–08 is the same.

## Analogy: the recipe-follower and the tasting chef

**The analogy.** Traditional ML is a chef who follows your written recipe: you decided what matters (the ingredients and steps), they execute and adjust seasoning. Deep learning is a chef who has tasted ten thousand dishes and infers the principles themselves — you hand them ingredients and a goal, they work out the method.

**Where it breaks.** The tasting chef *names* their principles ("acid needs balancing") — a network's learned features have no names, only numbers, which is the interpretability loss in §4. And the chef transfers knowledge culturally; a network transfers only through shared parameters and retraining [1]. Use the analogy to feel the difference between *executing a design* and *acquiring one* — then drop it.

## The cliffhanger: what "learning" has to mean

Here is the promise the rest of the course keeps. In §3 we said the features become parameters and get "learned from data." Fine — but *how does a machine learn a number from data?* There is really only one mechanism in this whole field, and it is almost embarrassingly simple:

> Measure how wrong the model currently is. Nudge every parameter a little in the direction that reduces the wrongness. Repeat, a great many times.

For that to work, the machine needs an answer to one question, about every parameter, at every step: **"if I nudge this number a little, does the wrongness get better or worse — and by exactly how much?"** That quantity has a 350-year-old name: the **derivative**. It is the entire prerequisite mathematics of this course, and it is Lesson 02.

(You may also know the punchline: the network's raw inputs are millions of pixels, so the wrongness depends on millions of parameters at once — the machinery for asking the question millions of times efficiently is called *backpropagation*, Lesson 06. But one thing at a time.)

## Self-check questions

1. In one sentence each: what does the *human* contribute in traditional ML, and what does the *model* learn?
2. Why is a photograph a worse fit for hand-designed features than a spreadsheet row? (Say it in terms of *pixels* and *meaning*.)
3. Name two domains where deep learning dominates and two where classical methods are usually the better first choice — and the property that separates the two groups.
4. Your teammate proposes a neural network to predict customer churn from a 2,000-row table of twelve billing columns. Using this lesson's rule of thumb, what do you say?
5. What does **learned representation** mean, and what makes the word *learned* possible at all? (Your answer's last clause should point at Lesson 02.)

<details>
<summary>Answers</summary>

1. The human designs the features (what to measure and how to encode it); the model learns only the weights (how much each feature matters) [1].
2. A spreadsheet's columns already *are* features a human chose by looking at them; a photograph's individual pixels carry almost no meaning — the meaning lives in patterns across thousands of pixels, which no human rule can capture [1].
3. Dominates: vision, speech/translation. Classical often wins: small tabular datasets, tiny-data problems. The separator: whether the informative features can be hand-designed (tabular) or must be learned from raw high-dimensional input (perceptual) [1][2].
4. Push back gently: with 2,000 rows and human-readable columns, gradient-boosted trees or logistic regression are faster, cheaper, more interpretable, and likely at least as accurate; deep learning earns its costs only when features can't be hand-designed or data is abundant [1][2].
5. An intermediate description of the data discovered by training rather than designed by a person; "learned" is possible only if there is a mechanical way to improve a number against a measured error — the derivative question of Lesson 02.
</details>

## Exercise — the feature audit (teaching task included)

Pick one machine-learning system you actually use daily (spam filter, photo search, autocomplete, recommendations). Write **five sentences** covering:

1. What raw input it consumes.
2. Two features *you* would hand-craft for it, and why those (the traditional recipe).
3. What a deep-learning version would learn instead, and from what data.
4. Which recipe you think is actually in production, and one concrete reason (cost, data volume, interpretability, accuracy).

**Teaching task:** deliver the five sentences to a colleague (or a recording) **without using the words "neural," "network," "gradient," or "layer."** If they can follow it, you have hit this course's overall goal format on day one.

**Observable success criteria:** the five sentences exist and are specific (a real system, real features, a defensible production guess); the colleague/recording version stays within the word ban; sentence 4's reason is grounded in the §4 ledger (data volume, interpretability, cost, or feature-designability), not vibes. A strong answer for a spam filter, for example: raw input = the message text and headers; hand-crafted features = suspicious-word count, sender-in-contacts; a deep version would learn word-subsequence features from millions of labeled messages; production is likely a hybrid — cheap exact rules for known-bad senders (interpretability, latency), a learned model for the long tail (data volume justifies it).

## Checkpoint (explain it in your own words)

> **"Why did deep learning take over — and when is it the wrong choice?"** (60 seconds, no notes.)

Then the teaching task: say it to a colleague **without using the words "neural," "network," "gradient," or "layer."** If they can retell the why and the when, this lesson did its job.

---

## Summary

- Traditional ML: humans design **features**, models learn **weights** [1]. Excellent for small, structured data.
- The recipe breaks on **raw, high-dimensional inputs** (pixels, audio, text) where meaningful features cannot be written by hand [1][2].
- Deep learning's bet: make the features **learned parameters** — a stack of trainable layers tuned end to end; **learned representation** = intermediate structure discovered by training [1][2].
- The bet costs **data, compute, and interpretability**, and is the *wrong* tool for small tabular problems — where classical methods often still win [1][2]. "Bigger is automatically better" is a misconception, planted here and disproven in Lesson 07.
- Learning features requires a mechanical answer to "which way do I nudge each parameter?" — the **derivative**, which is Lesson 02.

## References

Numbers refer to the [bibliography](../references/bibliography.md).

- [1] Goodfellow, Bengio & Courville (2016), *Deep Learning*, MIT Press — free official HTML; Ch. 1 (the representation-choice problem, representation learning, "many AI tasks can be solved by designing the right set of features"), Ch. 15 (representation learning's rationale and costs).
- [2] Zhang, Lipton, Li & Smola, *Dive into Deep Learning* (interactive edition, 2026) — Ch. 1 "The Road to Deep Learning" and "The Essence of Deep Learning": the 1995–2005 period when neural nets lost out, the data/compute reversal, AlexNet 2012 vs. hand-engineered pipelines, end-to-end representation learning, and the humility notes (long tail, not magic). Cite chapter names with the 2026-12-15 access date.

**Visuals:** both diagrams are self-authored with the diagram-design skill (sources in `visuals/`, exports in `images/`). No external images in this lesson.
