"""Lesson 01 code: the derivative, numerically and by hand.

Runtime: Python 3.10+ (standard library only). No dependencies.
Usage:   python code/l01_derivative.py          (from the topic folder)
Input:   none (the script defines its own functions)
Output:  printed tables:
           - numeric derivative of f(w) = 3w^2 at w = 1.5, as the step h shrinks,
             converging to the exact derivative 9;
           - the same for a two-step function f(w) = tanh(3w), converging to the
             chain rule value (sech^2(4.5) x 3 = about 0.0000597...);
           - a hill-climbing loop that follows the derivative of f(w) = 3w^2
             uphill from w = 1.5 (downhill from the loss's point of view).
Time:    well under one second.

Lesson:  lessons/01-just-enough-calculus.md
"""

from __future__ import annotations

import math


def f(w: float) -> float:
    """The function the first table differentiates: f(w) = 3w^2."""
    return 3.0 * w * w


def exact_fprime(w: float) -> float:
    """Exact derivative of f(w) = 3w^2, from the power rule: f'(w) = 6w."""
    return 6.0 * w


def g(w: float) -> float:
    """The two-step function: g(w) = tanh(3w). Inner step 3w, outer step tanh."""
    return math.tanh(3.0 * w)


def numeric_derivative(fn, w: float, h: float) -> float:
    """(fn(w + h) - fn(w)) / h -- the slope of the secant, an estimate of f'(w)."""
    return (fn(w + h) - fn(w)) / h


def show_convergence(title: str, fn, exact: float, w: float) -> None:
    print(title)
    print(f"{'h':>12}  {'slope':>12}  {'error vs exact':>15}")
    for h in (0.1, 0.01, 1e-3, 1e-4, 1e-5):
        slope = numeric_derivative(fn, w, h)
        print(f"{h:>12.5f}  {slope:>12.6f}  {abs(slope - exact):>15.9f}")
    print(f"{'exact':>12}  {exact:>12.6f}")
    print()


def main() -> None:
    w = 1.5
    show_convergence("f(w) = 3w^2 at w = 1.5  (exact derivative f'(w) = 6w = 9)",
                     f, exact_fprime(w), w)

    # tanh(3w) at w = 1.5: inner step u = 3w = 4.5, outer step tanh(u).
    # Chain rule: d/dw tanh(3w) = (1 - tanh^2(u)) * 3 = sech^2(4.5) * 3.
    u = 3.0 * w
    # d/dw tanh(3w) = (1 - tanh^2(3w)) * 3. At w = 1.5 this is tiny (0.00148):
    # tanh is nearly flat out here, and the chain rule multiplies "the inner
    # step's slope" (3) by "the outer step's slope" (almost 0) -- so a nudge
    # to w barely moves the output. That flatness is Lesson 02's activation
    # story and Lesson 05's backprop story, seen here in advance.
    exact = (1.0 - math.tanh(u) ** 2) * 3.0
    show_convergence("g(w) = tanh(3w) at w = 1.5  (chain rule: sech^2(4.5) * 3)",
                     g, exact, w)
    # Learning is following the derivative. Climb f(w) = 3w^2 uphill from 1.5:
    # step size eta = 0.1 in the +slope direction. This is gradient *ascent*;
    # training does the same walk in the opposite direction, on a loss.
    print("Following the derivative uphill on f(w) = 3w^2 from w = 1.5, step 0.1:")
    print(f"{'step':>4}  {'w':>10}  {'f(w)':>10}  {'slope':>11}")
    wi = 1.5
    for step in range(6):
        print(f"{step:>4}  {wi:>10.4f}  {f(wi):>10.4f}  {exact_fprime(wi):>11.4f}")
        wi = wi + 0.1 * exact_fprime(wi)
    print(f"{'->':>4}  the slope grows as w grows: walking WITH the derivative")


if __name__ == "__main__":
    main()
