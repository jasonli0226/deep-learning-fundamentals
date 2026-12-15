# Scratch: predictions written before looking at Table 5 (exercise part 3)

Written before running the script's Table 5 (I had already seen §3's quoted Table 5 — flagged honestly in the report; my prediction reasoning still predates the script run and is scored against it).

- η = 0.01: the loss falls every step but barely moves — after 10 steps it will still be a large fraction of where it started. Safe but glacially slow (speed problem, stability fine).
- η = 0.1: this was "about right" on the 1-D curve; I predict the fall stays smooth and fast — toward zero within the 10 steps (good speed, stable). But the network's loss is 9-D and could have steeper curvature than the parabola, so 0.1 is not guaranteed safe.
- η = 0.7: on the 1-D parabola even 1.1 diverged, and 0.7 is 7× bigger than the "about right" 0.1 — I predict it diverges on the network: the loss bounces and then explodes (stability failure).

## Scoring against the script's Table 5

- 0.01 → falls slowly, L still ≈ 0.010 after 10 steps: matches (slow, stable).
- 0.1 → smooth fall to ~0.0001: matches (fast, stable).
- 0.7 → 0.875 → 3.958 → 36 → 290 → dip to 123 → explodes past 999,999: matches the divergence prediction; the dip before the blow-up was the part I would not have predicted from the 1-D case alone.

3/3 predictions named speed, stability, or both.
