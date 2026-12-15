## Going further: remember the answers

*Climbing Stairs:* climb 1 or 2 steps at a time. `ways(n) = ways(n - 1) + ways(n - 2)`, with `ways(1) = 1` and `ways(2) = 2`.

Plain recursion works the same answers out again and again, like Fibonacci: about O(2ⁿ). Keep each answer in a dict the first time:

```python
if n in memo:
    return memo[n]
memo[n] = ways(n - 1) + ways(n - 2)
```

Now each `n` is worked out once: O(n). This is **memoisation**, the first idea of **dynamic programming**.

:::interactive{type="dsa" id="stairs-repeats"}
:::
