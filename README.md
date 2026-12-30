# Problem #4: The Fee Cliff

![The Fee Cliff setup: fresher quotes capture more of the edge with diminishing returns, but sending at all carries a fixed fee — how often should you send, if you send at all?](figure-setup.png)

Exchanges charge you for talking. Every quote update is a message, and every message has a price. So how often should you speak?

Here's the trade-off. Fair value keeps moving, and opportunities to earn the spread keep expiring. The fresher your quote, the more of that edge you capture — but with diminishing returns. The first few updates per clock matter enormously; the fiftieth barely moves the needle.

Make it concrete. You choose a message rate m ≥ 0 (quote updates per clock). Each opportunity stays capturable for an exponential time with mean 1 clock, and your updates arrive as a Poisson process at rate m, so the chance an update beats the expiry is m/(m+1). If a perfectly fresh quote would capture total edge A per clock, you capture

gross(m) = A · m/(m+1).

Now the fees. Each message costs f. And there's a catch: sending at all costs a fixed access fee of F per clock, charged in full even if you send a single message. Send nothing and you capture nothing — but you also pay nothing. So your net per clock is

net(m) = A · m/(m+1) − f·m − F   if m > 0,   and   net(0) = 0.

Three questions:

1. Suppose you've decided to participate. What's the optimal message rate m* as a function of A and f, and what's the best net you can make? When is participating worth it at all — when is silence the strategy?
2. Numbers: A = 36, f = 1 per message, F = 16 per clock. How often do you send, and what do you net per clock? Compare sending once per clock, and sending ten times per clock.
3. The exchange starts raising the per-message fee f. At what fee do you stop sending entirely — and as you approach that fee, does your optimal rate glide smoothly down to zero, or fall off a cliff? Then f jumps to 9. Your desk's rule: "keep sending while the next message earns more than its fee." Evaluate it.

## Simulator

`sim.py` implements exactly the process above — simulation only, no closed form. Run it with:

```
python3 sim.py
```

Beat the closed form if you can. Solution in seven days, next problem Saturday.

## How to submit

Post your solution in the comments on the Substack post, or open an issue on this repo with your derivation or code. Best approaches get featured in the solution post in seven days.

Full problem post: https://twoclockslate.substack.com


## Solution

Full solution: https://twoclockslate.substack.com/p/solution-4-the-fee-cliff-silence

Send five messages a clock, net +9 per clock. Participate iff √f + √F < √A; when the per-message fee rises past f = 4 the optimal rate jumps from 2 to 0 — exit is a cliff, not a glide. At f = 9 the desk's marginal rule nets −7 a clock; silence wins.

![Solution figure: net profit vs message rate, optimum at 5 per clock](figure-solution.png)

![Rates table: net at m = 0, 1, 2, 5, 10](table-rates.png)

![Twist figure: optimal rate vs fee, cliff from 2 to 0 at f = 4](figure-solution-2.png)

![Fees table: conditional rate and net as the fee rises](table-fees.png)
