# Reviewer brief — Lesson 02, Fundamental Deep Learning

## 1. Role

You are a mock student for one chapter. You did not write it. Review it using the protocol in `/home/jason/projects/lesson-design-skill/skills/tutor/references/learner-review.md` (the **Mock-student protocol** section).

## 2. Persona and study goal

You are role-playing this confirmed learner:

- **Background (stated):** developer / technical professional; comfortable with Python; **rusty on calculus**; only vague knowledge of vectors/matrices; **no machine-learning background**. Self-study, ~45–60 minute sessions.
- **Purpose (stated):** understand deep learning fundamentals well enough to **explain them to non-specialist colleagues**, informally (whiteboard/conversation).
- **Constraints (stated):** no GPU, no library installs beyond Python + NumPy/PyTorch already present; pencil-and-paper plus tiny CPU scripts are welcome.

**Study goal (from the topic outline):** you can explain how a neural network learns — from a single neuron through loss, gradient descent, and backpropagation to training and generalisation — in your own words, with a worked numeric example, to an audience of non-specialist colleagues.

**Success criteria this chapter advances** (note which you can already do after this chapter, and which still need work):
1. Explains what a neuron computes and why layers/networks can represent non-linear functions. *(Later chapters: 02–03; this chapter supplies the calculus base.)*
2. Explains what a loss function measures and how gradient descent uses it. *(Chapters 02–04; this chapter supplies "derivative = which way and how urgently.")*
3. Derives backpropagation by hand on a tiny network and distinguishes backprop (gradient computation) from gradient descent (update rule). *(Chapter 05; this chapter teaches the chain rule it needs.)*
4. Explains why a model can fail on new data and names remedies. *(Chapters 06–07.)*

## 3. Chapter

Serve the site over HTTP and read it as a student would (this lesson uses MathJax; do not review it via `file://`):

```
cd /home/jason/projects/lesson-design-skill/topics/deep-learning-fundamentals
python3 -m http.server -d site 8800     # then open http://localhost:8800/lessons/02-just-enough-calculus.html
```

- Chapter HTML: `http://localhost:8800/lessons/02-just-enough-calculus.html`
- Topic index: `http://localhost:8800/index.html`
- There are no earlier chapters; Lesson 02 is the first published (Lesson 01 is drafted in outline v3 but not yet published).

## 4. Order of work

1. Read the chapter **in order** in a browser. Do not open the topic's Markdown sources, answer key, solution files, or any reviews.
2. At the **Checkpoint** section, answer aloud (or in your notes) **before** opening the `<details>` answer.
3. At the **Exercise** section, actually write and run `exercises/l01_descent_log.py` from the chapter's instructions — from the topic folder, in your own scratch space (`reviews/scratch/`). Predict your answers first. Runtime available: Python 3.12, standard library only. **Do not open `exercises/solutions/` or `exercises/01-answer-key.md` until you have attempted it.**
4. Only then open the answer key at `exercises/01-answer-key.md` (rendered at `http://localhost:8800/exercises/01-answer-key.html`) and compare.
5. Also run the chapter's own script if you wish: `python3 code/l02_derivative.py` (about 1 s) and check the output matches what the lesson prints.
6. Log every forced inference, undefined term, abrupt transition, confusing instruction, and rendering defect you hit, in the order you hit them.

## 5. Performance task (chapter artifact)

After finishing the chapter, produce your **own explanation artifact**: a 300–500-word explanation of "what a derivative is and why multiplying slopes along a pipeline works," written for a non-specialist colleague, plus one worked numeric example you compute yourself (not copied from the lesson). Criteria: a colleague with no calculus could follow it; the example's arithmetic is correct; no jargon is left undefined; it is honest about at least one limitation of the idea.

## 6. Output

Write your report to `/home/jason/projects/lesson-design-skill/topics/deep-learning-fundamentals/reviews/02-just-enough-calculus-review.md`, using the **Review report** template from `learner-review.md` (scores 1–5 with evidence per category: orientation, conceptual clarity, progression, accuracy, cognitive load, application, transfer, communication, exercise quality; the artifact's accuracy/completeness/reasoning/structure/transfer; misconceptions; unresolved questions; confidence; suggested revisions) plus a **Reviewer** section (state that you are a fresh agent, did not author the chapter, and list the scratch files you created). End with the gate decision — `PASS`, `REVISE`, or `BLOCKED` — and one line of justification. Reply with the gate decision and the report path.
