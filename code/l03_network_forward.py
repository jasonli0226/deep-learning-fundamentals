"""Lesson 04 code: a 2-hidden-neuron network's forward pass, and the loss.

Runtime: Python 3.10+ (standard library only). No dependencies.
Usage:   python code/l03_network_forward.py    (from the topic folder)
Input:   none (the script defines its own tiny network)
Output:  printed tables:
           - every intermediate value of the forward pass for one email, so
             the lesson's hand computation can be checked line by line;
           - predictions for a batch of two emails and the mean squared
             error of the batch, matching the lesson's worked example;
           - what happens to the loss when one weight is nudged, the
             measurement Lesson 05 will turn into the gradient.
Time:    well under one second.

Lesson:  lessons/04-layers-and-loss.md
"""

from __future__ import annotations

import math

# The network (illustrative weights, chosen so the arithmetic stays clean):
#   two hidden neurons, tanh activation, one linear output neuron.
#   h1: z1 = 0.6*x1 - 0.4*x2 + 0.0      (suspicious words up, length down)
#   h2: z2 = -0.3*x1 + 0.5*x2 + 0.2     (length up, words down, mild bias)
#   out: y = 1.0*h1 + 0.8*h2 + 0.1      (combine the two learned features)
H1_W = (0.6, -0.4)
H1_B = 0.0
H2_W = (-0.3, 0.5)
H2_B = 0.2
OUT_W = (1.0, 0.8)
OUT_B = 0.1


def forward(x1: float, x2: float, w_out1: float = OUT_W[0],
            verbose: bool = False) -> float:
    """Forward pass. Returns the network output y (optionally printing
    every intermediate value)."""
    z1 = H1_W[0] * x1 + H1_W[1] * x2 + H1_B
    z2 = H2_W[0] * x1 + H2_W[1] * x2 + H2_B
    h1 = math.tanh(z1)
    h2 = math.tanh(z2)
    y = w_out1 * h1 + OUT_W[1] * h2 + OUT_B
    if verbose:
        print(f"  z1 = {H1_W[0]}*{x1} + ({H1_W[1]})*{x2} + ({H1_B}) = {z1:+.2f}")
        print(f"  h1 = tanh(z1)                = {h1:+.4f}")
        print(f"  z2 = ({H2_W[0]})*{x1} + {H2_W[1]}*{x2} + {H2_B} = {z2:+.2f}")
        print(f"  h2 = tanh(z2)                = {h2:+.4f}")
        print(f"  y  = {w_out1}*h1 + {OUT_W[1]}*h2 + {OUT_B}  = {y:+.4f}")
    return y


def mse(predictions: list[float], targets: list[float]) -> float:
    """Mean squared error over a batch: mean of (prediction - target)^2."""
    return sum((p - t) ** 2 for p, t in zip(predictions, targets)) / len(predictions)


def main() -> None:
    # ---- Table 1: one email, every intermediate value ----------------------
    x1, x2 = 3.0, 2.0     # suspicious words, length / 100
    print("Forward pass for one email (x1 = 3.0, x2 = 2.0), every value shown:")
    forward(x1, x2, verbose=True)
    print()

    # ---- Table 2: a batch of two emails and the loss -----------------------
    # Targets: 1.0 = spam (training said so), 0.0 = not spam.
    batch = [(3.0, 2.0, 1.0), (0.0, 1.0, 0.0)]
    preds, targets = [], []
    print("Batch of two predictions and the mean squared error:")
    for x1, x2, t in batch:
        yi = forward(x1, x2)
        preds.append(yi)
        targets.append(t)
        print(f"  email (x1={x1}, x2={x2}):  y = {yi:+.4f}   target = {t:.1f}"
              f"   squared error = {(yi - t) ** 2:.4f}")
    mean = mse(preds, targets)
    print(f"  -> L = mean of squared errors = {mean:.4f}")
    print()

    # ---- Table 3: nudge one weight, watch the loss --------------------------
    # Stand-in for the gradient question: if I nudge this parameter, does the
    # loss get better or worse, and by how much? Lesson 05 makes this a rule.
    dw = 0.1
    print(f"Nudge the output weight on h1: {OUT_W[0]} -> {OUT_W[0] + dw}:")
    preds2 = [forward(x1, x2, w_out1=OUT_W[0] + dw) for x1, x2, _t in batch]
    mean2 = mse(preds2, targets)
    verdict = ("fell -> the nudge helped" if mean2 < mean
               else "rose -> the nudge hurt")
    print(f"  L before: {mean:.4f}")
    print(f"  L after:  {mean2:.4f}")
    print(f"  change:   {mean2 - mean:+.4f}  (loss {verdict}; which way and")
    print("            how hard, for every weight at once, is Lesson 05's gradient)")
    print("  -> One nudge gives one number: the measured sensitivity of the loss")
    print("     to that weight. A gradient is this, for every parameter at once.")


if __name__ == "__main__":
    main()
