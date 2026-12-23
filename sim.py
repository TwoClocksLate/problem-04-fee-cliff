"""Problem #4: The Fee Cliff — simulator.

Model (per clock): you choose a message (quote-update) rate m >= 0.
Each opportunity stays capturable for an Exp(1) time and your updates
arrive as a Poisson process at rate m, so you capture the fraction
m / (m + 1) of the total edge A available to a perfectly fresh quote:

    gross(m) = A * m / (m + 1)

Fees: f per message, plus a fixed access fee F per clock charged only
if you send at all (m > 0). Sending nothing earns and costs nothing:

    net(m) = gross(m) - f*m - F   if m > 0
    net(0) = 0

This file is the simulator only. The closed form is the problem: find
the optimal rate as a function of A and f, decide when participating
is worth it at all, work the numeric case A=36, f=1, F=16, and say
what happens as the per-message fee rises. Solution in seven days at
twoclockslate.substack.com.

Try your own rates below: net(m) scores any message rate, and
simulate_capture(m) Monte Carlos the capture fraction.
"""

import random

A, FEE, FIXED = 36.0, 1.0, 16.0


def gross(m, a=A):
    """Gross edge captured per clock at message rate m."""
    return a * m / (m + 1.0) if m > 0 else 0.0


def net(m, a=A, f=FEE, fixed=FIXED):
    """Net per clock: gross minus per-message fees minus the fixed fee."""
    if m <= 0:
        return 0.0
    return gross(m, a) - f * m - fixed


def simulate_capture(m, trials=200_000, seed=7):
    """Monte Carlo: update Exp(m) races opportunity expiry Exp(1)."""
    if m <= 0:
        return 0.0
    rng = random.Random(seed)
    captured = 0
    for _ in range(trials):
        update = rng.expovariate(m)
        expiry = rng.expovariate(1.0)
        if update < expiry:
            captured += 1
    return captured / trials


if __name__ == "__main__":
    print(f"A={A:.0f}  f={FEE:.0f}/message  F={FIXED:.0f}/clock if m>0")
    print(f"send nothing: net {net(0.0):+.2f}/clock")
    print(f"\ncapture at m=1: Monte Carlo {simulate_capture(1.0):.3f} "
          f"vs exact {1.0 / 2.0:.3f}")
