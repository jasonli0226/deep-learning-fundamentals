"""Lesson 05 code: gradient descent, on one knob and on the whole network.

Runtime: Python 3.10+ (standard library only). No dependencies.
Usage:   python code/l04_gradient_descent.py    (from the topic folder)
Input:   none (the script defines its own loss surface and its own network)
Output:  printed tables:
           - the 1-parameter walk: gradient descent on L(w) = (w-3)^2 from
             w = 0 with learning rate 0.1 (the table the lesson quotes);
           - the same walk at learning rates 0.01, 0.1 and 1.1, so the
             step-size trade-off is visible in one place;
           - the Lesson 04 network (2 hidden neurons, 2-email batch): the
             measured sensitivity of the loss to a +0.1 nudge of EVERY
             parameter -- the table that turns "one nudge, one number"
             into "one number per parameter";
           - full gradient descent on all 9 network parameters at once
             (learning rate 0.1), loss printed per step;
           - the same descent at learning rates 0.01, 0.1 and 0.7, side by
             side -- too slow / about right / diverging;
           - twelve random restarts of that descent (80 steps each): ten land
             at loss ~0, two are still far from zero -- descent is local, and
             the nearest dip is not always the best one (demonstrated, not
             asserted).
Time:    well under one second.

Lesson:  lessons/05-gradient-descent.md
"""

from __future__ import annotations

import math
import random

# ---------------------------------------------------------------------------
# The Lesson 04 network and batch, unchanged:
#   h1: z1 = 0.6*x1 - 0.4*x2 + 0.0      (suspicious words up, length down)
#   h2: z2 = -0.3*x1 + 0.5*x2 + 0.2     (length up, words down, mild bias)
#   out: y = 1.0*h1 + 0.8*h2 + 0.1      (combine the two learned features)
# Parameter order used throughout:
#   [w(x1->h1), w(x2->h1), b1, w(x1->h2), w(x2->h2), b2, out-w(h1), out-w(h2), out-b]
# ---------------------------------------------------------------------------
INIT = [0.6, -0.4, 0.0, -0.3, 0.5, 0.2, 1.0, 0.8, 0.1]
NAMES = [
    "w(x1->h1)", "w(x2->h1)", "b(h1)",
    "w(x1->h2)", "w(x2->h2)", "b(h2)",
    "out-w(h1)", "out-w(h2)", "out-b",
]
BATCH = [(3.0, 2.0, 1.0), (0.0, 1.0, 0.0)]   # (x1, x2, target)


def network_loss(p: list[float]) -> float:
    """Mean squared error of the network (parameter vector p) on the batch."""
    w11, w12, b1, w21, w22, b2, o1, o2, ob = p
    total = 0.0
    for x1, x2, t in BATCH:
        z1 = w11 * x1 + w12 * x2 + b1
        z2 = w21 * x1 + w22 * x2 + b2
        y = o1 * math.tanh(z1) + o2 * math.tanh(z2) + ob
        total += (y - t) ** 2
    return total / len(BATCH)


def numeric_gradient(p: list[float], eps: float = 1e-6) -> list[float]:
    """One slope per parameter, measured by nudging each one and re-measuring
    the loss (a central difference: nudge both ways for a cleaner estimate).

    This is the honest stand-in for Lesson 06's backpropagation: the lesson's
    descent needs every parameter's slope, and this script has not yet been
    taught the chain rule trick that computes them cheaply.
    """
    g = []
    for i in range(len(p)):
        up = p[:]; up[i] += eps
        dn = p[:]; dn[i] -= eps
        g.append((network_loss(up) - network_loss(dn)) / (2 * eps))
    return g


def one_d_loss(w: float) -> float:
    """The 1-parameter loss for the hand-traced walk: L(w) = (w-3)^2."""
    return (w - 3.0) ** 2


def one_d_slope(w: float) -> float:
    """Exact slope of L(w) = (w-3)^2: L'(w) = 2(w-3)."""
    return 2.0 * (w - 3.0)


def main() -> None:
    # ---- Table 1: the 1-parameter walk, learning rate 0.1 ------------------
    print("Gradient descent on L(w) = (w-3)^2, start w = 0, learning rate 0.1:")
    print(f"{'step':>4}  {'w':>8}  {'L(w)':>8}  {'slope':>8}")
    w = 0.0
    for step in range(7):
        print(f"{step:>4}  {w:>8.4f}  {one_d_loss(w):>8.4f}  {one_d_slope(w):>+8.4f}")
        w -= 0.1 * one_d_slope(w)          # the update rule: step against the slope
    print("  -> the loss falls every step; the steps shrink as the slope flattens.")
    print()

    # ---- Table 2: the same walk at three learning rates --------------------
    print("The same walk at three learning rates (L after each of 10 steps):")
    header = "  lr    " + " ".join(f"{k:>7}" for k in range(11))
    print(header)
    for lr in (0.01, 0.1, 1.1):
        w = 0.0
        cells = []
        for _ in range(11):
            cells.append(f"{one_d_loss(w):>7.3f}")
            w -= lr * one_d_slope(w)
        print(f"  {lr:<5}" + " ".join(cells))
    print("  -> too small: barely moves; about right: steady fall; too large: grows without bound.")
    print()

    # ---- Table 3: one number per parameter (the Lesson 04 hook, completed) --
    p = INIT[:]
    base = network_loss(p)
    print("The Lesson 04 network: nudge EVERY parameter by +0.1, re-measure the loss")
    print(f"  (batch of 2 emails; loss before any nudge: L = {base:.4f})")
    for i, (name, value) in enumerate(zip(NAMES, INIT)):
        q = p[:]
        q[i] += 0.1
        after = network_loss(q)
        change = after - base
        direction = "fell (helped)" if change < 0 else "rose (hurt)"
        print(f"  {name:<10} {value:+.2f} -> {value + 0.1:+.2f}   "
              f"L: {base:.4f} -> {after:.4f}  change {change:+.4f}  ({direction})")
    print("  -> one row per parameter, each row one measured number: the sensitivity")
    print("     of the loss to that parameter. The vector of all nine is the GRADIENT.")
    print()

    # ---- Table 4: full gradient descent on all 9 parameters ----------------
    # The slopes here are measured numerically (nudge-and-remeasure, Table 3's
    # method for all parameters at once); Lesson 06 replaces the measuring with
    # the chain rule. The update rule itself is exactly the 1-D walk's rule.
    lr = 0.1
    p = INIT[:]
    print(f"Descent on the real network, all 9 parameters, learning rate {lr}:")
    for step in range(11):
        L = network_loss(p)
        if step <= 6 or step in (10,):
            print(f"  step {step:>2}: L = {L:.6f}")
        g = numeric_gradient(p)
        p = [pi - lr * gi for pi, gi in zip(p, g)]
    print("  -> nine nudges per step instead of one, each against its own slope.")
    print()

    # ---- Table 5: the learning-rate trade-off on the real network ----------
    print("Learning-rate comparison on the network (L after each of 10 steps):")
    print("  lr     " + " ".join(f"{k:>8}" for k in range(10)))
    for lr in (0.01, 0.1, 0.7):
        p = INIT[:]
        cells = []
        for _ in range(10):
            L = network_loss(p)
            cells.append(f"{min(L, 999999):>8.3f}" + ("+" if L > 999999 else " "))
            g = numeric_gradient(p)
            p = [pi - lr * gi for pi, gi in zip(p, g)]
        print(f"  {lr:<6}" + " ".join(cells))
    print("  (the + marks a loss past 999,999: the walk is not coming back)")
    print("  -> 0.01: real progress but slow (L still 0.006 after 10 steps);")
    print("     0.1 : smooth fall to ~0.0001; 0.7: DIVERGES (L grows every step).")
    print()

    # ---- Table 6: the local-minimum caveat, demonstrated -------------------
    print("Twelve random restarts of the same descent (learning rate 0.1, 80 steps):")
    random.seed(2)                     # fixed seed: the table is reproducible
    finals = []
    for k in range(12):
        start = [round(random.uniform(-1.5, 1.5), 2) for _ in range(9)]
        p = start[:]
        for _ in range(80):
            g = numeric_gradient(p)
            p = [pi - 0.1 * gi for pi, gi in zip(p, g)]
        finals.append(network_loss(p))
        print(f"  init {k + 1:>2}: loss after 80 steps = {finals[-1]:.4f}")
    behind = sum(1 for f in finals if f > 1e-3)
    print(f"  -> {behind} of 12 restarts are still far from zero after 80 steps:")
    print("     descent is LOCAL -- each walk fell into its nearest dip, and two")
    print("     dips are slow basins that need many more steps to escape.")
    print("     (On a real network some dips hold permanently: the standard")
    print("     mitigations are random restarts and deliberate initialisation.)")


if __name__ == "__main__":
    main()
