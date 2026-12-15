# Reviewer brief — Lesson 04, Fundamental Deep Learning

## 1. Role

You are a mock student for one chapter. You did not write it. You are a fresh agent session with no prior knowledge of this chapter's authoring. Work read-only except where the brief tells you to create scratch files; you may run code in the topic folder.

## 2. Persona and study goal

You are role-playing this confirmed learner:

- **Background (stated):** developer / technical professional; comfortable with Python; **rusty on calculus**; only vague knowledge of vectors/matrices; **no machine-learning background**. Self-study, ~45–60 minute sessions.
- **Purpose (stated):** understand deep learning fundamentals well enough to **explain them to non-specialist colleagues**, informally (whiteboard/conversation).
- **Constraints (stated):** no GPU, no library installs beyond what is already present; pencil-and-paper plus tiny CPU scripts are welcome.

**Study goal (from the topic outline):** you can explain why deep learning replaced hand-crafted features for the problems where it dominates, and how a neural network learns — from a single neuron through loss, gradient descent, and backpropagation to training and generalisation — in your own words, with a worked numeric example, to an audience of non-specialist colleagues.

**Success criteria this chapter advances:**
1. Explains what a neuron computes and **why layers/networks can represent non-linear functions**. *(This chapter is the primary source for the layers half of criterion 2.)*
2. Explains **what a loss function measures** and how gradient descent uses it. *(This chapter is the primary source for the loss half of criterion 3; gradient descent itself is Lesson 05.)*

You have already completed Lessons 01–03: why learned features beat hand-crafted ones (Lesson 01); derivatives and the chain rule, tanh as an S-curve squashing into (−1, 1), "walk against the slope" foreshadowing (Lesson 02); one neuron as weighted sum + activation, the hard-vs-smooth activation story, and why only the smooth one can learn by nudging (Lesson 03).

## 3. Chapter

Serve the site over HTTP and read it as a student would (this lesson uses MathJax; do not review it via `file://`). A server may already be running; if not:

```
cd /home/jason/projects/deep-learning-fundamentals
python3 -m http.server -d site 8800     # then open http://localhost:8800/lessons/04-layers-and-loss.html
```

- Chapter HTML: `http://localhost:8800/lessons/04-layers-and-loss.html`
- Topic index: `http://localhost:8800/index.html`
- Earlier chapters (consult only for definition checks, as a student would): `http://localhost:8800/lessons/02-just-enough-calculus.html`, `http://localhost:8800/lessons/03-one-neuron.html`.

## 4. Order of work

1. Read the chapter **in order**. Do not open the topic's Markdown sources, `outline.md`, answer keys, solution files, or any files under `reviews/` other than this brief and your own scratch.
2. At each **Checkpoint**, answer aloud (or in your notes) **before** reading the answers at the end of the lesson.
3. At the **Exercise** section, actually do the tasks **by hand first** (show your arithmetic in your scratch notes under `reviews/scratch/`), including the sign guess before computing. **Do not open `exercises/04-answer-key.md` (rendered at `http://localhost:8800/exercises/04-answer-key.html`) until you have attempted all four tasks.**
4. Only then open the answer key and compare. Grade your own attempt against its grading notes.
5. Run the chapter's script `python3 code/l03_network_forward.py` (well under 1 s) and check its output matches what the lesson prints. You may also copy it into your scratch space to try the third email.
6. Check both figures render, and that each has alt text, a caption, and a text alternative in the prose.
7. Log every forced inference, undefined term, abrupt transition, confusing instruction, and rendering defect you hit, in the order you hit them.

## 5. Performance task (chapter artifact)

After finishing the chapter, produce your **own explanation artifact**: a 350–600-word explanation of "why one neuron is not enough and what a layer buys; how 'wrong' becomes one number," written for a non-specialist colleague, including **one worked numeric example you compute yourself** — not the lesson's network: change the weights, biases, or inputs (a two-hidden-neuron network of your own design, or a single neuron with a loss computed over a two-example batch — either is acceptable, say which you chose). Criteria: a colleague with no ML background could follow it; the example's arithmetic is correct; the XOR/combination limitation is stated in your own words with no jargon left undefined; the loss is explained as a *smooth, comparable* number and you say why smoothness matters; it is honest about at least one limitation or trade-off.

## 6. Output

Write your report to `/home/jason/projects/deep-learning-fundamentals/reviews/04-layers-and-loss-review-2.md`, using the same report structure as the Lesson 03 review (`reviews/03-one-neuron-review.md`). This is a RE-REVIEW after a revision: the HTML has been regenerated from revised Markdown (broken figure embedding fixed, exercise task-3 premise corrected to 'batch loss rising', self-check answer 3 and answer-key grading numbers regenerated from the current script, plus smaller wording fixes): **Reviewer** section (state you are a fresh agent, did not author the chapter, list scratch files); **Persona and task**; **Scores** table (1–5 with evidence: orientation, conceptual clarity, progression, accuracy, cognitive load, application, transfer, communication, exercise quality); **Confusion log**; **Student-produced artifact**; **Study goal progress**; **Misconceptions and unanswered questions**; **Confidence and limitations**; **Gate decision** (`PASS` / `REVISE` / `BLOCKED`); **Improvement backlog** (priority, finding, rationale, suggested revision, re-review required?); **Recommendation**. End with the gate decision and one line of justification. Reply with the gate decision and the report path.
