# Reviewer brief — Lesson 02, Fundamental Deep Learning

## 1. Role

You are a mock student for one chapter. You did not write it. You are a fresh agent session with no prior knowledge of this chapter's authoring. Work read-only except where the brief tells you to create scratch files; you may run code in the topic folder.

## 2. Persona and study goal

You are role-playing this confirmed learner:

- **Background (stated):** developer / technical professional; comfortable with Python; **rusty on calculus**; only vague knowledge of vectors/matrices; **no machine-learning background**. Self-study, ~45–60 minute sessions.
- **Purpose (stated):** understand deep learning fundamentals well enough to **explain them to non-specialist colleagues**, informally (whiteboard/conversation).
- **Constraints (stated):** no GPU, no library installs beyond what is already present; pencil-and-paper plus tiny CPU scripts are welcome.

**Study goal (from the topic outline):** you can explain how a neural network learns — from a single neuron through loss, gradient descent, and backpropagation to training and generalisation — in your own words, with a worked numeric example, to an audience of non-specialist colleagues.

**Success criteria this chapter advances:**
1. Explains what a neuron computes and why layers/networks can represent non-linear functions. *(This chapter is the primary source for the neuron half.)*
2. Explains what a loss function measures and how gradient descent uses it. *(Chapter 02 only previews this.)*
3. Derives backpropagation by hand and distinguishes it from gradient descent. *(Chapter 05; this chapter's activation-derivative discussion is groundwork.)*
4. Explains overfitting and remedies. *(Chapters 06–07.)*

You have already completed Lesson 02 (derivative, chain rule, secant-vs-tangent, tanh described as an S-curve squashing into (−1, 1) that is nearly flat for large inputs, gradient descent foreshadowed as "walk against the slope").

## 3. Chapter

Serve the site over HTTP and read it as a student would (this lesson uses MathJax; do not review it via `file://`). A server may already be running; if not:

```
cd /home/jason/projects/deep-learning-fundamentals
python3 -m http.server -d site 8800     # then open http://localhost:8800/lessons/03-one-neuron.html
```

- Chapter HTML: `http://localhost:8800/lessons/03-one-neuron.html`
- Topic index: `http://localhost:8800/index.html`
- Earlier chapter: `http://localhost:8800/lessons/02-just-enough-calculus.html` (skim only if you need a definition check; your review targets Lesson 03).

## 4. Order of work

1. Read the chapter **in order**. Do not open the topic's Markdown sources, `outline.md`, answer keys, solution files, or any files under `reviews/` other than this brief and your own scratch.
2. At the **Checkpoint** section, answer aloud (or in your notes) **before** opening the `<details>` answer.
3. At the **Exercise** section, actually compute the two emails **by hand first** (show your arithmetic in your scratch notes), make the step-2 prediction, then verify by editing/running a copy of the chapter's script in your scratch space (`reviews/scratch/`). **Do not open `exercises/solutions/` or `exercises/02-answer-key.md` until you have attempted it.**
4. Only then open the answer key at `exercises/02-answer-key.md` (rendered at `http://localhost:8800/exercises/02-answer-key.html`) and compare. Grade your own attempt against its grading notes.
5. Also run the chapter's own script `python3 code/l02_neuron.py` (well under 1 s) and check the output matches what the lesson prints.
6. Check both figures render, and that each has alt text, a caption, and a text alternative in the prose.
7. Log every forced inference, undefined term, abrupt transition, confusing instruction, and rendering defect you hit, in the order you hit them.

## 5. Performance task (chapter artifact)

After finishing the chapter, produce your **own explanation artifact**: a 300–500-word explanation of "what a neuron computes and why a smooth activation makes it trainable while a hard threshold does not," written for a non-specialist colleague, including one worked numeric example you compute yourself (not copied from the lesson's numbers — change the weights, bias, or inputs). Criteria: a colleague with no ML background could follow it; the example's arithmetic is correct; no jargon is left undefined; it is honest about at least one limitation or trade-off.

## 6. Output

Write your report to `/home/jason/projects/deep-learning-fundamentals/reviews/03-one-neuron-review.md`, using the same report structure as the Lesson 02 review (`reviews/02-just-enough-calculus-review.md`): **Reviewer** section (state you are a fresh agent, did not author the chapter, list scratch files); **Persona and task**; **Scores** table (1–5 with evidence: orientation, conceptual clarity, progression, accuracy, cognitive load, application, transfer, communication, exercise quality); **Confusion log**; **Student-produced artifact**; **Study goal progress**; **Misconceptions and unanswered questions**; **Confidence and limitations**; **Gate decision** (`PASS` / `REVISE` / `BLOCKED`); **Improvement backlog** (priority, finding, rationale, suggested revision, re-review required?); **Recommendation**. End with the gate decision and one line of justification. Reply with the gate decision and the report path.
