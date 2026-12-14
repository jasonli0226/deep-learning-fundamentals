# Mock-student scratch notes — Lesson 01

## Checkpoint answers (written BEFORE opening the <details> answer)

1. **What is a derivative, and what is it for? (60s, no "slope")**
   My answer: "The derivative is a number that tells you how much a function's
   output changes if you nudge its input a tiny bit, measured at one exact
   input value. It's for predicting the effect of a small change before you
   make it — which direction to move and how urgently."
   (I avoided the word "slope". I think this matches what the lesson built up:
   sensitivity at a point.)

2. **Teaching task:** drew on paper: nudge w → u = 3w (scales nudge by 3)
   → tanh(u) (at u=4.5 nearly flat, passes ~0.0005 of what arrives).
   Why multiply: a 0.1 nudge becomes 0.3 after step 1; step 2 passes
   0.000494 of that, so output moves 0.3 × 0.000494 ≈ 0.000148 — that ratio
   0.000148/0.1 = 0.001481 is exactly 3 × 0.000494. Flatter outer step →
   smaller product → eventually the nudge stops reaching the output at all.

## Exercise predictions (BEFORE running anything)

L(w) = (w − 3)², L′(w) = 2(w − 3). Start w = 0, so L′(0) = −6, L(0) = 9.

First two w values, η = 0.1 (rule w_next = w − η·L′(w)):
- w₁ = 0 − 0.1×(−6) = 0.6,  L(0.6) = 5.76,   L′(0.6) = −4.8
- w₂ = 0.6 − 0.1×(−4.8) = 1.08,  L(1.08) = 3.6864,  L′ = −3.84
Prediction: w marches toward 3, L shrinks toward 0.

η = 1.1: w₁ = 0 + 6.6 = 6.6; w₂ = 6.6 − 1.1×7.2 = −1.32.
Prediction: overshoots past 3 each step, swing grows → diverges.

η = 0.01: w₁ = 0.06, w₂ = 0.1188. Prediction: heads to 3 but ~still at
0.77 after 10 steps (barely moved).

## Confusion log (as I hit it, in order)

1. "secant" used in §1 without definition beyond context ("the rise over the
   run between w and w+h") — OK, actually defined in the same sentence. Fine.
2. §2 introduces the square rule d/dw u² = 2u·u′ including a u′ factor —
   a student who only just learned the power rule may not see why the u′
   appears; the lesson doesn't explain it (it's the chain rule, taught in §4,
   before which it's used in the loss context). Forced inference: I had to
   take the u′ on faith until §4. Minor forward-reference.
3. tanh appears in §4 without ever being defined (no formula, no graph,
   no statement of its range). I know it from general knowledge; a
   non-specialist colleague persona might ask "what is tanh?" The lesson says
   its derivative is standard and verifies it numerically, but never says
   what the function IS. For a rusty-calculus developer this is probably
   tolerable (it's a numpy function), but it's a gap.
4. The exercise says "Copy the walking loop from code/l01_derivative.py" —
   the lesson showed the script's *output tables* but never the actual source
   code of the loop. I had to write the loop from the one-line formula
   w_next = w − 0.1·f′(w) in §5 instead. That worked, but "copy the loop"
   points at code the student never sees. Confusing instruction.
5. Self-check Q2 asks what the shrinking-h table demonstrates "beyond the
   formula" — fine.
6. Answer key rendering: (to fill after opening)
