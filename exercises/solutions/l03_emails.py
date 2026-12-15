"""Lesson 02 exercise reference solution: two emails, two activations.

Runtime: Python 3.10+ (standard library only). No dependencies.
Usage:   python exercises/solutions/l02_emails.py   (from the topic folder)
Input:   none
Output:  printed z, hard-step output, and tanh output for the exercise's two
         emails, plus the nudged re-runs of step 3.
Time:    well under one second.

Lesson:  lessons/02-one-neuron.md
"""

from __future__ import annotations

import math

WEIGHTS = (0.5, 0.3, 0.8)
BIAS = -1.5
NUDGE = 0.1


def neuron(features, weights, bias):
    z = sum(w * x for w, x in zip(weights, features)) + bias
    step = 1.0 if z > 0.0 else 0.0          # hard switch (strict >)
    return z, step, math.tanh(z)


def show(name, features, dw=0.0):
    w1 = WEIGHTS[0] + dw
    z, step, t = neuron(features, (w1,) + WEIGHTS[1:], BIAS)
    print(f"  z = {z:+.2f}   step = {step:.1f}   tanh = {t:+.4f}")
    return z, step, t


def main() -> None:
    a = (0.0, 1.0, 0.0)
    b = (2.0, 1.0, 0.0)

    print(f"Email A: x={a}")
    za, sa, ta = show("A", a)
    print(f"  nudge w1 +{NUDGE}: ", end="")
    show("A", a, NUDGE)

    print(f"Email B: x={b}")
    zb, sb, tb = show("B", b)
    print(f"  nudge w1 +{NUDGE}: ", end="")
    show("B", b, NUDGE)
    print(f"  nudge w1 +{2 * NUDGE}: ", end="")
    show("B", b, 2 * NUDGE)


if __name__ == "__main__":
    main()
