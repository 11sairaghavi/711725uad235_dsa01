## Going further: halving with recursion

1, 2, 4, 8, 16, … are the powers of two. A power of two bigger than 1 is **even**, and **half of it is a power of two** again.

- base case: `n == 1` is a power of two;
- `n <= 0` or an odd `n` is not;
- otherwise, ask the same question about `n // 2`.

Each call halves `n`, so this takes O(log n) calls, like binary search.

:::interactive{type="dsa" id="power-of-two-calls"}
:::
