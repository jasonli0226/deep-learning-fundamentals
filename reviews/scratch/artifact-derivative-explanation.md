# What a derivative is, and why multiplying slopes along a pipeline works

*Artifact for the Lesson 01 performance task — written for a non-specialist
colleague, after completing the chapter.*

## The explanation

Imagine any machine with a dial: you turn the dial a tiny bit, and something
you care about changes a little. The **derivative** is a single number that
answers: "if I turn the dial up by one unit — well, a very small fraction of a
unit — how much does the thing I care about change, right at this dial
setting?" A derivative of −6 means the output goes *down* about 6 units per
unit of dial; +0.5 means it creeps *up* half a unit per unit. It is a
measurement taken at one exact setting, so it goes stale the moment you move
the dial — you have to re-measure after every adjustment.

Why it matters: it lets you predict the effect of a small change *before*
making it. If the number is negative, increasing the dial makes things worse
(or better, depending which way you want to go) and tells you how hard the
push is. That is all "learning" needs: a way to know which way to nudge and
how urgently.

Now suppose the dial's effect travels through a pipeline of two stages before
it reaches the output. Say turning the dial by 1 unit changes an intermediate
reading by 3 units (stage one's "multiplier" is 3), and stage two passes along
one fifth of whatever it receives (multiplier 0.2). A nudge of 0.1 becomes 0.3
after stage one, and 0.3 × 0.2 = 0.06 at the output. So the whole pipeline's
sensitivity is 0.06/0.1 = 0.6 per unit — which is exactly 3 × 0.2. That is why
you *multiply* the stages' sensitivities: each stage scales whatever the
previous stage handed it, and scaling a scaling is multiplication. If any one
stage is nearly deaf (multiplier near zero), the whole pipeline is nearly deaf
— a tiny product strangles the signal no matter how loud the other stages are.

## My worked example (computed by hand, then checked by script)

Pipeline: dial `w` → stage one: `u = 3w + 1` → stage two: `output = u²`.
So `output(w) = (3w + 1)²`. What is the sensitivity at `w = 2`?

- Inner: `u = 3×2 + 1 = 7`; a nudge to `w` moves `u` three times as much,
  so stage one's multiplier is **3**.
- Outer: for `u²`, the multiplier is `2u` (at `u = 7`: **14**). This is the
  "square rule": doubling `u` roughly quadruples `u²`, so near `u = 7` each
  extra unit of `u` adds about `2×7 = 14` units of output.
- Multiply: `3 × 14 = 42`. The output moves about 42 units per unit of dial.

Check with an actual measurement: `output(2) = 49`; `output(2.01) = 7.03² =
49.4209`. Difference `0.4209` over a nudge of `0.01` gives `42.09` — and with
smaller nudges it closes in on 42. The prediction from multiplying the two
stages matches the measurement.

## One honest limitation

"Small nudge" is doing real work here. The multipliers themselves change as
the dial moves: at `u = 10` the outer multiplier is 20, not 14. So the
derivative is a local snapshot, valid only while the nudge is small and the
setting stays put. Take a big step and your 42 is no longer the right answer —
which is exactly why training procedures re-measure after every single step.
(Also: real networks have millions of dials at once, and this picture of "a
dial" only covers one of them.)
