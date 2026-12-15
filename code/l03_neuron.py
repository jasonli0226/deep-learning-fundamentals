"""Lesson 03 code: one neuron, hard switch vs smooth switch.

Runtime: Python 3.10+ (standard library only). No dependencies.
Usage:   python code/l03_neuron.py          (from the topic folder)
Input:   none (the script defines its own neuron)
Output:  printed tables:
           - one email scored by the same weights through a HARD threshold
             and through a SMOOTH tanh activation;
           - what a small nudge (+0.1) to one weight does to the output under
             each activation: the step function can flip 0 -> 1 with no
             in-between, tanh moves continuously;
           - a sweep of the weight across a range that crosses the cliff,
             showing the step function's output is flat 0, then jumps to 1,
             while tanh has a usable slope through the same range.
Time:    well under one second.

Lesson:  lessons/02-one-neuron.md
"""

from __future__ import annotations

import math

# The same three features for every email in this lesson (illustrative counts):
#   x1 = suspicious-word count,  x2 = length in hundreds of characters,
#   x3 = 1 if the sender is unknown, 0 otherwise.
FEATURES = (3.0, 2.0, 1.0)
# Weights and bias chosen to keep the arithmetic clean (see the lesson).
WEIGHTS = (0.5, 0.3, 0.8)
BIAS = -1.5


def score(features, weights, bias) -> float:
    """The neuron's weighted sum plus bias: z = w1*x1 + w2*x2 + w3*x3 + b."""
    z = sum(w * x for w, x in zip(weights, features)) + bias
    return z


def step(z: float) -> float:
    """Hard threshold (the perceptron's switch): 1 if z > 0, else 0."""
    return 1.0 if z > 0.0 else 0.0


def smooth(z: float) -> float:
    """Smooth activation: tanh(z), always in (-1, 1), steepest at z = 0."""
    return math.tanh(z)


def main() -> None:
    x1, x2, x3 = FEATURES
    w1, w2, w3 = WEIGHTS
    b = BIAS

    # ---- Table 1: the same email through both activations ------------------
    z = score(FEATURES, WEIGHTS, b)
    print("One email through the same weights, two activations:")
    print(f"  z = {w1}*{x1} + {w2}*{x2} + {w3}*{x3} + ({b}) = {z:+.2f}")
    print(f"  hard step(z)   = {step(z):.1f}   (verdict: spam or not)")
    print(f"  smooth tanh(z) = {smooth(z):+.4f}   (confidence, between -1 and 1)")
    print()

    # ---- Table 2: nudge one weight, watch the output -----------------------
    dw = 0.1
    z2 = score(FEATURES, (w1 + dw, w2, w3), b)
    print(f"Nudge w1 by +{dw}:")
    print(f"  z goes {z:+.2f} -> {z2:+.2f}   (change: {z2 - z:+.4f})")
    print(f"  hard step:   {step(z):.1f} -> {step(z2):.1f}   "
          f"({(step(z2) - step(z)):+.1f}: all-or-nothing, or nothing at all)")
    print(f"  smooth tanh: {smooth(z):+.4f} -> {smooth(z2):+.4f}   "
          f"(change: {smooth(z2) - smooth(z):+.4f}: a little, every time)")
    print()

    # ---- Table 3: sweep the weight, look at the slopes ---------------------
    # For the step function the output is 0 or 1 almost everywhere: a tiny
    # nudge changes nothing (derivative 0) unless it straddles the cliff,
    # where it changes everything (derivative is unbounded). No "a little".
    # tanh has a moderate, finite slope everywhere near the bend -- exactly
    # the "which way and how urgently" number Lesson 02 called the derivative.
    # The sweep straddles the cliff at z = 0: w1 from -0.6 to +1.0 keeps z
    # negative until the sign flips, so the table itself shows the flat-0 side,
    # the cliff, and the flat-1 side.
    print("Sweep w1 from -0.6 to +1.0 (output shown for both activations):")
    print(f"{'w1':>6}  {'z':>7}  {'step(z)':>8}  {'tanh(z)':>8}")
    for i in range(9):
        wi = -0.6 + 0.2 * i
        zi = score(FEATURES, (wi, w2, w3), b)
        print(f"{wi:>6.2f}  {zi:>+7.2f}  {step(zi):>8.1f}  {smooth(zi):>+8.4f}")
    print("  -> step: flat 0 for z < 0, a cliff at z = 0, flat 1 for z > 0.")
    print("     tanh: a smooth rise through the same range.")
    print("  -> Only the smooth curve gives a usable derivative almost everywhere.")


if __name__ == "__main__":
    main()
