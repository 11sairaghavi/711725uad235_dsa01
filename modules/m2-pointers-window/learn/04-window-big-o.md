## Why the window is faster

**Brute force:** about `n` windows, each re-added from scratch with `k` additions: **O(n·k)**.

**Sliding window:** one sum of `k` items, then one add and one drop per step: **O(n)**.

| n | k | brute force | window |
|---|---|---|---|
| 1,000 | 100 | about 90,000 | about 1,000 |
| 100,000 | 50,000 | about 2,500,000,000 | about 100,000 |

Start `best` at the first window's sum, not at 0, in case every number is negative.

Watch the brute force add every window from scratch:

:::interactive{type="dsa" id="window-brute"}
:::
