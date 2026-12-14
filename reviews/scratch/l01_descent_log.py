# Lesson 01 exercise — follow the derivative down
# Loss L(w) = (w - 3)^2, L'(w) = 2(w - 3), start w = 0.
# Rule: w_next = w - eta * L'(w). Log every step.

def run(eta, steps=10):
    w = 0.0
    print(f"eta = {eta}")
    print(f"{'step':>5} {'w':>10} {'L(w)':>10} {'Lp(w)':>10}")
    for i in range(steps + 1):
        L = (w - 3) ** 2
        dL = 2 * (w - 3)
        print(f"{i:>5} {w:>10.4f} {L:>10.4f} {dL:>10.4f}")
        w = w - eta * dL
    print()

for eta in (0.1, 1.1, 0.01):
    run(eta)
