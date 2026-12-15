"""Mock-student verification for Lesson 02 exercise (own copy; FEATURES/WEIGHTS edited as the lesson instructs)."""
import math

WEIGHTS = (0.5, 0.3, 0.8)
BIAS = -1.5

def step(z):
    return 1.0 if z > 0 else 0.0

def report(name, x):
    z = sum(w * xi for w, xi in zip(WEIGHTS, x)) + BIAS
    print(f"{name}: x={x}")
    print(f"  z = {z:+.4f}")
    print(f"  step(z) = {step(z):.1f}")
    print(f"  tanh(z) = {math.tanh(z):+.4f}")
    # nudge w1 by +0.1, as the lesson's nudge experiment does
    nudged = z + 0.1 * x[0]
    print(f"  after w1 +0.1: z = {nudged:+.4f}, step = {step(nudged):.1f}, "
          f"tanh = {math.tanh(nudged):+.4f}")

report("Email A", (0.0, 1.0, 0.0))
report("Email B", (2.0, 1.0, 0.0))
