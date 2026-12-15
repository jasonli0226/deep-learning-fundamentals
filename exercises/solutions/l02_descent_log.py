"""Lesson 01 exercise solution: log every step of gradient descent.

Runtime: Python 3.10+ (standard library only). No dependencies.
Usage:   python exercises/solutions/l02_descent_log.py   (from the topic folder)
Input:   none
Output:  three logged walks on the loss L(w) = (w - 3)^2 with step sizes
         eta = 0.1, 1.1, 0.01; each row shows step, w, L(w), L'(w).
Time:    well under one second.

Lesson:  lessons/01-just-enough-calculus.md
Answer:  exercises/01-answer-key.md
"""


def loss(w: float) -> float:
    return (w - 3.0) ** 2


def grad(w: float) -> float:
    return 2.0 * (w - 3.0)          # dL/dw


def walk(eta: float, steps: int = 10, w0: float = 0.0) -> None:
    print(f"eta = {eta}")
    print(f"{'step':>4}  {'w':>10}  {'L(w)':>10}  {"L'(w)":>10}")
    w = w0
    for step in range(steps + 1):
        print(f"{step:>4}  {w:>10.4f}  {loss(w):>10.4f}  {grad(w):>10.4f}")
        w = w - eta * grad(w)       # DESCENT: subtract eta times the slope
    print()


def main() -> None:
    for eta in (0.1, 1.1, 0.01):
        walk(eta)


if __name__ == "__main__":
    main()
