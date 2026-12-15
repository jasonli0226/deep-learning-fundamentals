# Outline — Fundamental Deep Learning: How Neural Networks Actually Learn

Status: **Outline v3 (motivation-first reordering; Lesson 01 is now "Why deep learning?", calculus moves to 02, later lessons shift by one), Lesson 02 published (review PASS, fixes applied), Lesson 03 drafted, in review.** Citations `[n]` refer to `references/bibliography.md`; **P** items must be verified before the lesson that uses them is drafted (see §14).
Last updated: 2026-12-15

> v3 changes (owner feedback): old Lesson 01 was calculus-first — the worst opening for a rusty-math learner (highest anxiety, no motivation). New Lesson 01 is "Why deep learning?" (no math): the hand-crafted-features → learned-features shift, where DL wins and where it doesn't. Calculus becomes Lesson 02, framed as the tool the machine needs. Later lessons renumber by one (old 02–08 → new 03–09); capstone unchanged. Published files renamed accordingly (lessons, visuals, images, code, answer keys, review files keep their review text).

> v2 changes (reviewer feedback): (1) calculus lesson gains a prerequisite self-check and a math refresher box for a rusty-math learner, 1 h → 1.5 h; (2) the neuron lesson gains a perceptron anatomy diagram, a perceptron learning-rule sidebar, and one external historical image — now **embedded and verified** (public domain Navy photo, bibliography [13]); (3) §11 external-image plan replaces the blanket "no external images."

## 1. Learner profile (confirmed at intake, 2026-12-15)

| | Detail | Basis |
|---|---|---|
| Role | Developer / technical professional; self-study | **Stated** |
| Purpose | Deep learning fundamentals for personal understanding **and explaining to others** (colleagues, informal whiteboard/conversation level) | **Stated** |
| Math | Rusty calculus; vague knowledge of vectors/matrices; no ML background | **Stated** |
| Python | Comfortable | **Stated** |
| Time | ~10–12 h total, 3–4 weeks, 45–60 min sessions, ~8 lessons | **Stated** |
| Delivery | English, HTML lesson site (repo template), no GPU/library installs required; pencil-and-paper + tiny CPU Python | **Stated** |
| Depth | A few core ideas in depth; architecture zoo (CNNs, RNNs, transformers) reduced to a "what's next" pointer | **Stated** |
| Per lesson | An "explain it in your own words" checkpoint **and** a mini teaching exercise, every lesson | **Stated** |
| Likely misconceptions | Confusing backprop with gradient descent; "the network tries out answers"; notation anxiety at backprop; bigger models are automatically better | **Stated at intake** |

**Inferred (labeled; confirm during Lesson 01 review):**
- Motivation is partly career growth; foundation for later ML work.
- Comfortable reading code but prefers runnable snippets over long notebooks.
- Enjoys analogy-first teaching but distrusts analogies that are hand-wavy — so every analogy is followed by "where it breaks" and the precise model.
- **Added in v3 (owner feedback, 2026-12-15):** a rusty-math learner needs motivation before tools — open with *why deep learning exists*, not with calculus; math arrives as the means to an end.

**Success criteria for the reviewer** (copied into §Study goal below): each lesson ends with an "explain it in your own words" checkpoint the reviewer must be able to answer **without reading notes**.

## 2. Prerequisites

Required: comfortable Python (functions, dicts, loops); high-school algebra.
Taught just-in-time, not assumed: why deep learning exists and when it beats traditional ML (Lesson 01), derivatives (Lesson 02), the chain rule and partial derivatives (Lesson 02), vectors and dot products (Lesson 03), basic probability (Lesson 03, probability of two things both happening = product; "chance, when everything else is fixed").

## 3. Promise

> In about 13 hours you will be able to explain — starting from why deep learning took over from traditional machine learning — how a neural network actually learns: from a single neuron, through loss and gradient descent, into backpropagation, and finally why a trained model can still be wrong on new data.

## 4. Study goal

**Goal:** You can explain why deep learning replaced hand-crafted features for the problems where it dominates, and how a neural network learns — from a single neuron through loss, gradient descent, and backpropagation to training and generalisation — in your own words, with a worked numeric example, to an audience of non-specialist colleagues.

**Success criteria** (reviewer-checkable):
1. Explains the shift from hand-crafted features to learned representations, and when deep learning is (and is not) the right tool, without reading notes.
2. Explains what a neuron computes and why layers/networks can represent non-linear functions, without reading notes.
3. Explains what a loss function measures and how gradient descent uses it, correctly using the terms *parameter*, *loss*, *gradient*, *learning rate*.
4. Derives backpropagation by hand on a tiny 2-neuron network with concrete numbers and explains the chain rule's role — and distinguishes backprop (gradient computation) from gradient descent (update rule).
5. Explains why a model can fail on new data (overfitting) and names at least two practical remedies, with reasoning for when each applies.

**Performance task:** A written explainer (~1,500–2,500 words), "How neural networks actually learn — and why," for a colleague audience, containing the learner's own worked numeric backprop example — plus a short live explanation session where a reviewer checks it against the criteria above.

| Criterion | Addressed by |
|---|---|
| 1 — why DL, when it wins/loses | Lesson 01; Capstone |
| 2 — neuron computation, non-linearity | Lessons 02, 03, 04 |
| 3 — loss, gradient descent vocabulary | Lessons 03, 04, 05 |
| 4 — backprop by hand, chain rule, backprop ≠ gradient descent | Lessons 02, 05, 06 |
| 5 — overfitting and remedies | Lessons 07, 08; Capstone |

## 5. Lesson sequence

Dependency order is linear; each lesson assumes all earlier ones. Times are reading + activity + exercise, matching the 45–60 min session format.

| # | Lesson | Est. time | Core question |
|---|---|---|---|
| 01 | Why deep learning? From hand-crafted features to learned ones | 1 h | Why did the field switch from hand-crafted features + traditional ML to learning the features themselves — and when is DL the wrong tool? |
| 02 | Just enough calculus: the derivative and the chain rule | 1.5 h | What does a derivative tell you, and why does the chain rule let you differentiate a pipeline of small steps? |
| 03 | One neuron, one decision | 1 h | What does a single neuron actually compute, and why is a smooth (not hard) threshold the key to learning? |
| 04 | Layers, activations, and the loss | 1.5 h | Why stack neurons, and how do we turn "wrong" into one number? |
| 05 | Gradient descent: learning by walking downhill | 1.5 h | How does a network improve its own weights, step by step? |
| 06 | Backpropagation: the chain rule doing the work | 2 h | How does the network find every parameter's blame in one pass? |
| 07 | Training, generalisation, and overfitting | 1.5 h | Why does a model that aces training still fail on new data? |
| 08 | The full training loop, end to end | 2 h | What happens, in code, on every single training step? |
| 09 | What's next: architectures and where the fundamentals go | 0.5 h | Where do CNNs, RNNs, and transformers fit on top of what you now know? |
| — | Capstone: the explainer | 1.5 h | Can you teach it back? |
| | **Total** | **≈ 13 h** | |

### Lesson details

Each lesson contains: objectives, prerequisites, intuition, analogy + its limits, key concepts, worked example, ≥2 visuals, practical activity, self-check, exercise, "explain it in your own words" checkpoint + mini teaching task, summary, references.

#### 01 — Why deep learning? From hand-crafted features to learned ones (1 h)
- **Objectives:** state the traditional ML recipe (human designs features → model learns weights) and the deep-learning recipe (the network learns the features and the weights); explain *why* the switch happened — feature engineering does not scale to raw, high-dimensional data like pixels and audio; name two domains where DL dominates (vision, speech/translation) and two where it usually does not (small tabular data, tiny datasets — gradient-boosted trees often still win); use the phrase "learned representation" correctly; connect the idea of "learning" to Lesson 02's question ("which way do I nudge?").
- **Narrative (illustrative, no math):** Our spam flag from later lessons could be built by hand — points for suspicious words, tuned by a human. That is the traditional recipe, and for tabular data it is often still the right one. Question: "why did the field abandon this for deep learning?" Initial model: keep engineering features by hand. Complication: for images and audio nobody can write the features — what sequence of rules turns pixels into "cat"? Feature engineering cost explodes exactly where the tasks get most valuable. Reveal: the deep-learning bet — stop designing the features, let stacked layers *learn* them from data: hand-crafted features → learned features → learned everything. Each layer builds slightly more abstract features from the layer below (edges → parts → objects is the standard vision folklore — label it as such, cite the visualization evidence carefully [1]). Trade-off and honesty section: DL needs lots of data and compute, is harder to interpret, and is not automatically better — on small tabular problems, classical ML frequently wins [1][2] (plants the "bigger ≠ better" misconception before it forms).
- **Analogy:** teaching by example vs. following a checklist. A chef following your written recipe (traditional ML: you designed the features) vs. a chef who has tasted thousands of dishes and infers the principles (DL: the features are learned). *Breaks:* the "tasting chef" also generalizes culturally in ways a network does not; and the network's learned "principles" are not human-readable — Lesson 04's black-box trade-off.
- **Where this course goes:** to *learn* features, the machine needs an answer to one question — "if I nudge this parameter a little, does the output get better or worse, and by how much?" That question has a 350-year-old answer: the derivative. Lesson 02 is that answer, taught as the tool the machine needs, not as a hurdle.
- **Visuals:** (a) the shift diagram: hand-crafted features → learned features → learned everything, with the spam filter shown on both sides (hand-tuned points vs. learned weights); (b) "when to use what" quadrant/decision strip: data size × data type (tabular/small → classical ML; raw perceptual/large → DL), annotated as a rule of thumb, not a law.
- **Code:** none — this lesson is deliberately math- and code-free. Optional interactive: TensorFlow Playground pointer [7] as a "you will build this intuition yourself by Lesson 08" teaser.
- **Exercise:** pick one app you use daily (spam filter, photo search, autocomplete); write 5 sentences: what features would you hand-craft for it, what would a DL system learn instead, and which do you think is in production today and why.
- **Checkpoint (explain in your own words):** "Why did deep learning take over, and when is it the wrong choice?" Teaching task: give the 60-second version to a colleague without using the words "neural", "gradient", or "network".

#### 02 — Just enough calculus (1.5 h; +0.5 h beginner on-ramp)
- **Prerequisite self-check (new):** five pencil questions at the top (multiply decimals, evaluate 3×(1.5)², read a y-vs-x plot, plug a number into a formula, follow a two-step "input → middle → output" pipeline). Any miss → do the refresher box first; the lesson text links to it inline. (Illustrative self-check only; not diagnostic beyond confidence.)
- **Math refresher box (new, "start here if rusty"):** ~10 min, just-in-time: slope of a straight line from two points ("rise over run", one worked example); function notation f(w) read as "the machine f applied to the number w" (no abstract function talk); squares and powers with decimals. No notation beyond what this lesson itself uses.
- **Objectives:** compute the derivative of a simple function; explain the derivative as "how fast the output changes when the input changes, right now"; apply the chain rule to a two-step function; explain why derivatives make learning-by-adjusting possible.
- **Narrative (illustrative):** You want to tune a knob (a learning-rate setting, a thermostat) by how bad the outcome is, not by being told the rule. Question: "if I nudge this number, does the output get better or worse, and by how much?" Initial model: try a fixed-size nudge and see. Complication: the right nudge size changes as you move — what works at the top of a hill fails near the bottom. Reveal: the derivative gives exactly the local slope. Worked resolution: differentiate a concrete function, then a two-step function (nudge → intermediate → final), which is the chain rule, which is backprop in miniature. Trade-off: derivative is local; it says nothing about the valley over the hill (transfer challenge previews Lesson 05).
- **Analogy:** walking downhill in fog: you feel the slope under your feet, not the whole valley. *Breaks:* terrain is 2-D; loss surfaces are million-dimensional; and "downhill" can lead into a local dip that is not the lowest point anywhere.
- **Visuals:** (a) slope of a curve at a point (derivative as tangent, with a shrinking-sequence inset); (b) chain rule on a two-step pipeline (nudge → intermediate → final), drawn as a data-flow diagram; (c, new) slope of a straight line first — rise over run on two labelled points, as the on-ramp the refresher box builds on (the tangent is then introduced as "the same question, asked on a curve").
- **Code:** `code/l02_derivative.py` — numeric derivative via shrinking difference h → slope converges to the true derivative; optional symbolic check. Python stdlib; <1 s.
- **Exercise:** compute, by hand, the derivative of f(w)=3w² at w=1.5 using the formal rule, then verify numerically with the provided script; write one sentence connecting "derivative = which way to nudge" to "learning = nudging weights."
- **Checkpoint (explain in your own words):** "What is a derivative, and what is it for?" Teaching task: explain it to a colleague in 60 seconds without saying "slope."

#### 03 — One neuron, one decision (1 h)
- **Objectives:** define an artificial neuron as weighted sum + bias → activation; compute a neuron's output by hand with concrete numbers; explain why a *hard* threshold (step function) cannot learn by nudging, but a *smooth* one can; state the activation's job.
- **Narrative (illustrative):** You're building a tiny spam flag: score an email with weighted features. Question: "what is the simplest machine that decides?" Initial model: a checklist with points (perceptron-style [4][5]). Complication: a hard on/off switch — change a weight a little and the output snaps from "no" to "yes"; no gradual improvement, no derivative to learn from. Reveal: make the switch smooth (sigmoid/tanh/ReLU) [2]; now nudging a weight changes the output slightly, and there is a derivative to follow. Worked resolution: compute one neuron by hand with smooth activation. Trade-off: smoothness costs the crisp certainty the step function had — the network now speaks in probabilities/confidences, not verdicts.
- **Analogy:** a dimmer switch instead of a light switch. *Breaks:* the network's "dimmer" curve is learned, not chosen by a human; and modern nets mostly use ReLU (flat then ramp), not the sigmoid dimmer.
- **Visuals:** (a) perceptron anatomy diagram (features → weighted sum → bias → threshold → verdict), with the Rosenblatt framing — this is the historical machine, drawn before the modern neuron; (b) neuron anatomy diagram (inputs → weighted sum → bias → activation → output), labelled with the concrete numbers used in the worked example, so the only visible change from (a) is the activation box; (c) hard threshold vs smooth activation side by side, annotated with "no gradient here / gradient everywhere."
- **Perceptron learning rule sidebar (new):** short, no calculus — Rosenblatt's rule adjusts a weight in the direction that reduces the error on the current example [4]. Included because it is the historical seed of Lesson 05's update rule, and because it makes the "hard threshold can't feel slopes" point land harder: the rule works *only* because the problem is linearly separable, which is exactly the assumption Lesson 04's XOR limit breaks [2][6]. Kept to a sidebar so the lesson's main line (hard → smooth) stays intact.
- **External image (verified, outline v2):** hotlinked 1960 U.S. Navy press photograph of the Mark I Perceptron (public domain; National Museum of the U.S. Navy, via Wikimedia Commons — bibliography [13], verified 2026-12-15; 960px thumb, caption attribution and alt text in the lesson). Self-authored perceptron-anatomy diagram stands alongside it.
- **Code:** `code/l03_neuron.py` — one neuron in NumPy, with step and smooth activation side by side; nudge one weight, observe output change under each.
- **Exercise:** given weights/bias/activation in a table, compute the output for two inputs by hand; predict (before running) which input flips when a weight is nudged, then verify.
- **Checkpoint:** "What does a neuron compute, and what does the activation contribute?" Teaching task: draw the neuron on paper and narrate it in 60 seconds.

#### 04 — Layers, activations, and the loss (1.5 h)
- **Objectives:** explain why a single neuron cannot represent some simple functions (XOR-style intuition) while a hidden layer can [1][2][6]; define *layer*, *hidden layer*, *network*, *parameter*, *weight*, *bias*, *loss*; compute a small network's output forward by hand; compute mean squared error for a batch of 2 predictions.
- **Narrative (illustrative):** Same spam-flag machine, now with more features and trickier cases. Question: "can one neuron ever get this right?" Initial model: add more features, keep one neuron. Complication: some boundaries are not straight lines — no single neuron's weighted sum can represent them (XOR is the classic proof [2][6]). Reveal: stack a *hidden layer*; each hidden neuron learns a feature, the output neuron combines features; with non-linear activations this reaches (in the limit) any continuous function on a compact set — the universal-approximation intuition [1][12] (Hornik et al. formal statement — **verify [12] before drafting**). Worked resolution: build the 2-hidden-neuron network forward by hand on a tiny input, then measure its wrongness with a loss. Trade-off: hidden layers give expressive power but the network is now a black box with no labels on its internal features — what the hidden neurons *mean* is learned, not designed.
- **Analogy:** a committee of specialists (each hidden neuron = one specialist's vote) feeding a decision-maker. *Breaks:* the "specialists" are not human-labelled; their features are arbitrary directions in the input space, discovered by training.
- **Visuals:** (a) a 2-layer network diagram with the exact numbers of the worked example flowing through it; (b) loss as a measuring stick: side-by-side of two models' predictions and their MSE.
- **Code:** `code/l03_network_forward.py` — NumPy forward pass on the 2-hidden-neuron toy; prints every intermediate value so the hand computation can be checked line by line.
- **Exercise:** compute the forward pass and the MSE by hand for the toy network; identify every parameter; then, with the script, flip one weight and observe how the loss moves — one sentence on what that movement *is* (preview of the gradient).
- **Checkpoint:** "What is a loss function, and why is it one number, not a checklist?" Teaching task: explain MSE to a colleague using a made-up prediction they'll recognise (e.g., "your model said 4.1, the answer was 3.0").

#### 05 — Gradient descent (1.5 h)
- **Objectives:** define *gradient* (vector of partial derivatives — one per parameter, all asking the same question: "if I nudge this one, does the loss go up or down?"); state the update rule w ← w − η·∇L and explain each part; explain the *learning rate* as step size; predict and then verify the effect of a too-large and a too-small learning rate; distinguish gradient computation (finding the slope) from weight update (taking the step) — laying the exact vocabulary Lesson 06 needs.
- **Narrative (illustrative):** Our network is built and it can measure its own wrongness. Question: "how does it actually get *better*?" Initial model: random search — try random weight settings, keep the best. Complication: with even 100 parameters, random guessing never stumbles on improvement; the space is too big. Reveal: every parameter has a derivative with respect to the loss; the vector of them all is the gradient; step *opposite* to it [1][2]. Worked resolution: hand-trace a few steps of gradient descent on a 1-parameter loss (f(w)=(w−3)², ∇L=2(w−3)), then watch the same walk on a 2-parameter surface in the code. Complication #2 (boundary): step too big → overshoot and diverge; too small → never arrive. Trade-off: gradient descent is *local* — it descends into whatever dip is nearest (local minimum), and there is no guarantee the nearest dip is the best one [1].
- **Analogy:** foggy hillwalking (Lesson 02) now made concrete: "step size = how bold your stride is." *Breaks (restate from L02, now with numbers):* valleys over the hill, and the fog means the step direction is *estimated*, not exact (preview of minibatches, Lesson 08).
- **Visuals:** (a) 1-D loss curve with the update rule annotated as "step = −η × slope" over several iterations; (b) learning-rate comparison chart (too small / right / too large) on the same curve.
- **Code:** `code/l04_gradient_descent.py` — NumPy; prints w, gradient, and loss each step for several learning rates; produces the loss-vs-step data for the chart.
- **Exercise:** by hand, run 3 steps of gradient descent on f(w)=(w−3)² from w=0 with η=0.1; then run the script with η=0.001, 0.1, 1.1 and describe in one sentence each what the learning rate is doing.
- **Checkpoint:** "In one sentence each: what is the gradient, and what is the learning rate?" Teaching task: explain the update rule to a colleague by drawing the curve and one arrow.

#### 06 — Backpropagation (2 h)
- **Objectives:** derive backpropagation by hand on a tiny 2-neuron network with concrete numbers; state the chain rule's role precisely ("the derivative of an earlier step is the product of the derivatives along every path from that step to the loss"); distinguish **backpropagation** (the algorithm that *computes* all parameter gradients efficiently, backward from the loss) from **gradient descent** (the update rule that *uses* them) [3]; connect the hand computation to what PyTorch's `loss.backward()` does.
- **Narrative (illustrative):** Lesson 05 told us what to do with gradients — but where do gradients of *every* parameter in a big network come from? Question: "the loss depends on millions of parameters — how can we possibly know each one's blame?" Initial model: nudge each parameter separately and measure the loss change (finite differences). Complication: for a million parameters that is a million forward passes per training step; the arithmetic is absurd. Reveal (Rumelhart–Hinton–Williams, 1986 [3]): the chain rule from Lesson 02 lets the network compute **every** parameter's gradient in one backward sweep, reusing intermediate results — backpropagation. Worked resolution: the full hand derivation on the 2-neuron network (numbers below in §8), then verified against PyTorch autograd. Trade-off: backprop computes gradients for the weights as they *are now* — the gradient changes after every step, so backprop must run again every step; and it requires the whole forward pass to be stored (or recomputed) — memory cost.
- **Analogy:** blame flows backwards through a factory line: the final inspector (loss) sends blame to the last station (output layer), which distributes blame to the stations that fed it, and so on to the raw materials (inputs). *Breaks:* blame is not a single number per station — it is a derivative per parameter, and stations feed multiple downstream consumers so their blame is the sum of all paths.
- **Visuals:** (a) the 2-neuron network as a computational graph, annotated with each node's value forward and each derivative backward (the exact numbers of the worked example); (b) pipeline: forward pass → loss → backward pass (gradients) → update — the four steps of one training iteration, each labelled with its answer ("what did the network say?" / "how wrong?" / "who's to blame, and by how much?" / "nudge").
- **Code:** `code/l05_backprop.py` — the same 2-neuron network in PyTorch with `loss.backward()`; prints autograd's gradients next to the hand-derived ones so the learner can verify their own arithmetic. Python + PyTorch 2.15 (CPU); <1 s.
- **Exercise:** given the network in §8 with a *different* input, derive all gradients by hand (worksheet provided), then verify with the script. Include one deliberate trap: a parameter that appears in two paths, forcing the sum over paths (the "multiple consumers" rule).
- **Checkpoint:** "Backpropagation vs gradient descent — what does each do?" Teaching task: explain the two to a colleague with the factory or fog analogy, then state where the analogy breaks.

#### 07 — Training, generalisation, and overfitting (1.5 h)
- **Objectives:** define *training set*, *validation set*, *epoch*, *batch*, *overfitting*, *underfitting*, *regularisation*; explain the training/validation split as "practice exam vs unseen exam"; interpret a train-vs-validation loss chart; name at least two remedies (more data, early stopping, smaller model, weight decay/regularisation, dropout) with reasoning for when each applies [1][2][8]; connect to the intake persona's stated misconception "bigger is automatically better."
- **Narrative (illustrative):** Our network now learns. Question: "is it *good*, or just rehearsed?" Initial model: keep training until training loss hits zero. Complication: a model that memorises the training answers perfectly can still be wrong on every new question — the practice exam vs unseen exam gap. Reveal: split the data; watch validation loss turn upward while training loss keeps falling — that divergence **is** overfitting [1][2]. Worked resolution: demonstrate the split and the diverging curves on a toy dataset (few examples, large model → guaranteed overfit); then apply one remedy (early stopping or more data) and show the gap close. Trade-off: regularisation trades training loss for validation loss — it makes the model *worse on the practice exam on purpose* to be better on the unseen one [8].
- **Analogy:** revising past papers vs a fresh paper. *Breaks:* a student revising "too specifically" can name the strategy; a network's overfitting is invisible in its weights — you diagnose it only from the two curves.
- **Visuals:** (a) train vs validation loss over epochs, annotated with the overfitting onset point; (b) decision-space view of overfitting: the same task fit too tightly (wiggly boundary chasing every training point) vs sensibly (smooth boundary) — data generated by the lesson's own script.
- **Code:** `code/l06_overfit.py` — tiny dataset (~30 points), deliberately oversized network, NumPy (no autograd needed — we re-use the closed-form gradient of a small MLP from Lesson 05's pattern, or PyTorch if simpler); records train/val loss per epoch, writes the chart data. PyTorch (CPU); <5 s.
- **Exercise:** run the script twice (with and without a fix of your choice from the remedy list); report both runs' final train/val loss and say in two sentences which run you'd ship and why.
- **Checkpoint:** "Your colleague says: 'training loss is 0.001 — ship it.' What do you ask, and why?" Teaching task: explain overfitting to a colleague without using the words "train" or "validation" until they've stated the concept.

#### 08 — The full training loop, end to end (2 h)
- **Objectives:** write, from scratch, the canonical 5-step training loop (sample a batch → forward pass → compute loss → backward pass → optimizer step) in PyTorch on a small real dataset; verify correctness the way practitioners do (loss at init ≈ −log(1/n_classes) for a softmax/classifier [8]; overfit a single tiny batch to near-zero loss); read the printed loss curve and say, in one sentence each, what an upward spike and a plateau mean and what to check.
- **Narrative (illustrative):** Every concept from Lessons 02–07 now runs together in ~15 lines of code. Question: "what happens on **one** training step, in the real world?" Initial model: "the framework does it — I just call `.fit()`." Complication: the abstraction is leaky — training fails *silently*: no exception, just a quietly worse model [8]. Reveal: the 5 steps, each of which the learner can now name and explain from Lessons 02–07; plus the practitioner's verification habits (loss at init; overfit-one-batch; watch the curve). Worked resolution: build the loop on a small dataset the script generates itself (synthetic two-class points — chosen to honor the confirmed "no installs" constraint; **labeled as synthetic in the lesson**, with a pointer to real datasets for readers who want them) [2][8][10]. Trade-off: a batch is a *sample* of the training set, so its gradient is an estimate — noisy but a thousand times cheaper; the framework does not hide this, it just moves fast.
- **Analogy:** none new — this lesson deliberately re-uses the factory (L05) and exam (L06) analogies one last time, mapped line-by-line onto the 5 code steps.
- **Visuals:** (a) the 5-step loop diagram (batch → forward → loss → backward → step, loop arrow back to batch) annotated with which earlier lesson teaches each step; (b) real loss curve from the learner's own run, annotated (init loss ≈ −log(10) ≈ 2.30; the plateau; the spike).
- **Code:** `code/l07_training_loop.py` — the full loop, heavily commented, each block labelled with its lesson. Python 3.12 + NumPy 2.5.4 + PyTorch 2.15 (CPU). The dataset is a fixed-seed synthetic classification set generated inside the script (two interleaved crescent "moons" with noise, 1,000 examples) — **synthetic, and labeled as such in the lesson**; chosen because the intake constraint is "no library installs," and a real downloadable set (e.g. Fashion-MNIST via torchvision) would break it. The loop itself is identical for any real dataset, and the lesson says so, with a pointer for readers who want a real set. Expected: train loss falls from ≈0.7 (a 2-class softmax at init) toward ≈0.1–0.2 in under a minute on CPU. Exact init-loss value derived and verified when the script is written.
- **Exercise:** modify one thing (learning rate, hidden size, or batch size), rerun, and report the change in the final loss with one sentence of reasoning grounded in the vocabulary of Lessons 05 and 07.
- **Checkpoint:** "Walk me through one training step, in order, as if I'd never seen it." Teaching task: do it aloud to a colleague (or a recording) in under 90 seconds, naming each of the 5 steps.

#### 09 — What's next (0.5 h)
- **Objectives:** place CNNs, RNNs, and transformers as *architectures* on top of the fundamentals (they change **which** parameters exist and **how** they connect — the learning machinery — loss, gradient descent, backprop, overfitting — is exactly what the learner already knows); name one canonical source for each; state one thing the fundamentals *don't* cover (why *this* architecture for *this* data; scaling laws; the empirical craft of tuning).
- **Narrative:** Closing frame. Question: "where does this fit in what I hear about daily — GPT, vision models?" Reveal: those are the same five steps applied to different connection patterns; the "attention" in transformers is a learned, data-dependent weighting — still a smooth, differentiable function trained by the machinery of Lessons 05–06. (v3 callback: Lesson 01 promised that the "learned features" bet scales — this is where vision/speech architectures appear as the payoff of that bet.)
- **Visuals:** (a) a single "same machinery, different wiring" diagram: the 5-step loop in the centre, with CNN/RNN/Transformer as different wiring diagrams feeding into it.
- **Code:** none (pointer lesson only).
- **Exercise:** write a 5-sentence answer to "my team says we should switch from our MLP to a transformer — what would actually change?" — grounded in the fundamentals, citing at least two lessons. Then one more sentence: for what kind of data would you *not* switch? (Callback to Lesson 01's when-DL-loses list.)
- **Checkpoint:** "In your own words: what do all these architectures share, and what differs?" Teaching task: say it to a colleague without notes.

#### Capstone — the explainer (performance task)
See §6. Lesson 09 must be complete first; the capstone is the final gate before the topic's final goal review.

## 6. Learner performance task (capstone)

**Task:** Write a technical explainer (1,500–2,500 words, Markdown) titled "How neural networks actually learn" for a colleague with no ML background. It must include:

1. A correct, non-jargon-first definition of: neuron, activation, loss, gradient, learning rate, backpropagation, overfitting.
2. The learner's **own worked numeric backprop example** on the 2-neuron network of §8 (numbers derived by the learner, not copied from the lesson).
3. One diagram (own or adapted from the course) of the training loop, with a prose explanation.
4. A real (not invented) example of overfitting from their own Lesson 07 or 08 run, with the train/val numbers.
5. A "what this doesn't tell you" section with ≥3 specific limitations of the fundamentals (e.g., architecture choice, local minima, non-convex loss surfaces, why *this* loss for *this* task) — **and (v3) at least one case where classical ML beats deep learning**.
6. Citations for every non-obvious claim, using the topic bibliography.

**Observable success criteria (rubric, 0–2 each):** definitional accuracy; the worked example is the learner's own (numbers, not copied); the diagram explanation is correct; the overfitting example is real and correctly interpreted; limitations are specific and honest (including the classical-ML case); a colleague can follow it without external help; citations present and correct.

**Likely misconceptions to probe in review:** backprop = gradient descent (they are different); "the network tries out answers"; "bigger is automatically better"; "training loss = the model is good"; "deep learning is always the right tool."

## 7. Recurring case (illustrative)

**"The email filter."** One toy problem — deciding whether an email is spam — runs through Lessons 01–08, growing from hand-crafted points (the traditional-ML version in Lesson 01) to one neuron to a full training loop. The numbers are invented but chosen so every hand computation is clean (small integers, decimals that terminate). **Clearly labeled as illustrative**, never as real measurement; the real, runnable measurements live in Lesson 08 (synthetic two-class data [2]) and Lesson 07 (toy data generated by the lesson script). Lesson 02 stands outside the case: it is the calculus prerequisite and uses its own simpler running example (a thermostat knob) for the same reason.

Why an email filter: features are directly interpretable (count of suspicious words, length, sender), so the learner can *reason about* what a weight means — the fastest route to the "explain it to a colleague" goal, which requires the learner to translate numbers into meaning. **v3 bonus:** the same case now opens the course as the *traditional-ML* example (hand-tuned points) and is then taken over by learning — the outline's thesis in one running example. It is abandoned for Lesson 08, where synthetic data replaces the toy — and the lesson says so explicitly.

## 8. Worked numeric example (backprop, Lessons 02/06, hand-derived)

A 2-neuron network with one input, one hidden neuron, one output neuron, one target. Every number is chosen so the arithmetic stays in a learner's working memory. This example is the backbone of Lesson 06's exercise and the capstone's requirement 2.

```
Parameters:  w1 = 1.0 (input→hidden weight)
             b1 = 0.0 (hidden bias)
             w2 = 1.0 (hidden→output weight)
Input:       x = 2.0
Target:      y = 1.0
Hidden:      h = tanh(w1·x + b1) = tanh(2.0) = 0.9640
Output:      ŷ = w2·h = 1.9640
Loss:        L = (ŷ − y)² = (0.9640)² = 0.9293
```

Chain rule, one path per parameter, four derivatives:

```
∂L/∂ŷ = 2(ŷ − y) = 1.9280
∂ŷ/∂w2 = h = 0.9640
∂ŷ/∂h  = w2 = 1.0
∂h/∂w1 = x·(1 − h²) = 2.0 × (1 − 0.9293) = 0.1414
∂h/∂b1 = 1 − h² = 0.0707

∂L/∂w2 = ∂L/∂ŷ × ∂ŷ/∂w2 = 1.9280 × 0.9640 = 1.8586
∂L/∂w1 = ∂L/∂ŷ × ∂ŷ/∂h  × ∂h/∂w1 = 1.9280 × 1.0 × 0.1414 = 0.2726
∂L/∂b1 = ∂L/∂ŷ × ∂ŷ/∂h  × ∂h/∂b1 = 1.9280 × 1.0 × 0.0707 = 0.1363
```

One gradient-descent step (η = 0.1) then gives the updated parameters:
```
w1 ← 1.0 − 0.1 × 0.2726 = 0.9727
b1 ← 0.0 − 0.1 × 0.1363 = −0.0136
w2 ← 1.0 − 0.1 × 1.8586 = 0.8141
```

(The learner re-derives this with a different input in the Lesson 06 exercise, and again from scratch in the capstone; the script `code/l06_backprop.py` prints PyTorch autograd's gradients for comparison. Code files keep their existing `l0N_` names where already written — l02_derivative.py, l03_neuron.py — and gain their new numbers only as later lessons are drafted; renaming published files mid-course would break links.)

## 9. Concept dependencies (ontology)

Canonical structured file: `ontology.yml`. Concepts, definitions, prerequisites, and lesson coverage are there; the graph below is the derived sketch for the outline's own use.

```
(dl-exists-why) ───────────┐  learned-representation ─┐
                           │                          │
derivative ─► chain-rule ──┤                          │
vectors ───────────────────┤                          │
                           ▼                          ▼
neuron ─► activation ─► hidden-layer ─► network ─► loss
                                                │
                                                ▼
                                            gradient ─► gradient-descent ─► learning-rate
                                                ▲
backpropagation ────────────────────────────────┘ (computes; do not confuse with)
                          │
training-set ─► validation-set ─► overfitting ─► regularisation ─► remedies
                          │
batch ─► epoch ───────────┘
                          ▼
                  full-training-loop ─► (architectures: CNN / RNN / Transformer — pointer only)
```

(`dl-exists-why` and `learned-representation` are the two new Lesson 01 concepts; they feed everything downstream as the motivational frame and are added to `ontology.yml` when Lesson 01 is drafted.)

## 10. Misconceptions to target

| Misconception | Lesson | Correction strategy |
|---|---|---|
| "The network tries out answers / looks things up" | 03, 05, 08 | Make the arithmetic the star: the network *is* a fixed formula; learning is only the formula's parameters changing. |
| Confusing backpropagation with gradient descent | 05, 06 | Two different questions: "who's to blame?" (backprop computes) vs "what do we do about it?" (descent acts). Diagram + exercise forces the distinction. |
| Notation anxiety at backprop | 02, 06 | Every derivative is introduced as a concrete question about a concrete number before any ∂ symbol is shown; the 2-neuron example keeps working memory load low. |
| "Bigger models are automatically better" | 01, 07, capstone | Planted in Lesson 01 (classical ML wins on small tabular data); the Lesson 07 oversized-network demo makes a bigger model *worse* on unseen data, on purpose. |
| "Training loss = the model is good" | 07, capstone | Train/val divergence shown, not just stated; capstone requires a real example from the learner's own run. |
| "Backprop is magic / the framework does it" | 06, 08 | The hand derivation comes first; the framework's autograd is introduced *as a check*, not as a replacement. |
| "Deep learning is always the right tool" (added v3) | 01, 09, capstone | Lesson 01's when-it-doesn't-win section; capstone explainer must include one case where classical ML is the better choice. |

## 11. Planned evidence summary

Verified this session (see `references/bibliography.md`): [1][2][3][4][5][7][8][9], [10] PyTorch docs (2.15 pages, 2026-12-15), [11] He et al. (arXiv abstract), [12] Hornik et al. (Crossref; theorem conditions caveated — squashing activation, compact sets; ReLU not covered by 1989 theorem), and [13] (Mark I perceptron photograph — public domain, license/URL/access date verified 2026-12-15; embedded in Lesson 03). Pending: [6] Minsky & Papert remains **P** (book not fetchable; XOR section unverified; AI-winter causality is a later interpretation — phrase accordingly in Lesson 04). Local PyTorch behavior check still planned before Lessons 06/08 publish. **Lesson 01 also cites [1][2] for the DL-vs-classical claims** (Goodfellow Ch. 5 on the history/motivation; d2l.ai Ch. 1 on where DL excels); a per-claim check happens when Lesson 01 is drafted.

Sources deliberately **not** used: Nielsen's *Neural Networks and Deep Learning* (taken down by its author in Nov 2026 — see bibliography notes). Secondary blog explainers are not consulted as evidence; Karpathy's recipe [8] is used as a maintainer-authored practitioner source, explicitly labeled as such, not as peer-reviewed evidence.

No external images were planned at intake; per outline v2, one historical image is now planned for Lesson 03 (Rosenblatt Mark I perceptron photo — see Lesson 03 details; embedded and verified, [13]). Every diagram remains self-authored. Any external image's license, source page, direct URL, and access date must be recorded here first, with caption attribution and alt text in the lesson, per project standards. Lesson 01 needs one new self-authored diagram (the features-shift strip); no external images planned for it — the "learned features" story is better told self-authored than with stock art.

## 12. Runtime and dependencies

- Python 3.12 (system), NumPy 2.5.4, PyTorch 2.15.0+cu132 (CPU used), matplotlib 3.11.2 — all verified installed in this environment on 2026-12-15.
- Every code file states its runtime, dependencies, inputs, expected output, and how to run it.
- Lesson 08 downloads a small dataset (subset of Fashion-MNIST via torchvision) at run time; no data is redistributed in the repo. (Lesson numbers here refer to the v3 sequence; existing code files keep their old `l0N_` names.)

## 13. Success criteria for the topic

- Learner completes all exercises with observable outputs (numbers, charts, run logs).
- Capstone scores ≥ 11/14 on the rubric in §6 during mock-student review.
- Every lesson passes the tutor chapter gate (`PASS` against generated HTML, browser checks done).
- Every non-obvious claim is cited; all **P** bibliography items are resolved or removed before the lesson that needs them is drafted.
- The final goal review returns `GOAL_MET` against the study goal in §4.

## 14. Outline-gate decisions (2026-12-15)

1. **Recurring case:** the "email filter" case is used, with the limitation noted in §7 (over-anchoring risk acknowledged; Lessons 02 and 08 deliberately stand outside it — L02 uses a thermostat knob, L08 uses synthetic data; **v3:** the case now *begins* in Lesson 01 as the hand-crafted example, and is taken over by learning in Lesson 03 — a stronger arc).
2. **∂ notation:** deferred to Lesson 06, where it is needed; Lessons 02–05 keep derivatives in words and numbers. Lesson 05 introduces the word "gradient" and the vector idea in plain language; the ∂ symbol appears only when the backprop derivation makes it load-bearing.
3. **Lesson 09:** kept at 0.5 h as a pointer lesson — it serves the requester's "explaining to colleagues" goal by letting them place modern architecture names on top of the fundamentals without teaching the architectures themselves.
4. **Lesson 08 dataset:** synthetic two-class points generated in-script (two moons), honoring the confirmed no-install constraint; explicitly labeled as synthetic in the lesson, with a pointer to real datasets. The init-loss check value is derived and verified when the script is written.
5. **Motivation-first ordering (v3, owner decision):** Lesson 01 carries no math; the calculus lesson follows as the tool the machine needs. The success criteria gain criterion 1 (why DL, when it wins/loses); the capstone explainer must include both the why and one case where classical ML wins.

## 15. Open questions for the reviewer (non-blocking, carried into chapter reviews)

1. Does the email-filter case help or over-anchor? (Reviewer should judge from the learner's perspective in Lessons 03–07.)
2. Is the deferred-∂-notation choice working, or does Lesson 06 feel like notation arrives too late?
3. Is the Lesson 09 pointer lesson pulling its weight?
4. Is the synthetic dataset acceptable given the no-install constraint, or does it undercut the "real training loop" feeling?
5. **v3:** Does Lesson 01's "why DL" narrative overstate the traditional-ML-vs-DL split (tabular nuance present but brief)? Reviewer should check the tone stays honest rather than hype-y.
