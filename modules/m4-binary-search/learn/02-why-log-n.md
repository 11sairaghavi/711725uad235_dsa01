## Why it is O(log n)

Each look halves the part that is left: n, n/2, n/4, … 1. The number of halvings from `n` to 1 is **log₂ n**.

| n | halvings |
|---|---|
| 1,024 | 10 |
| 1,000,000 | about 20 |
| 1,000,000,000 | about 30 |

A thousand times more data costs only about 10 more looks. Compare linear search: a thousand times more looks.
