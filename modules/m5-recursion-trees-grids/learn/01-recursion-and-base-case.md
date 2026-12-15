## Recursion and the base case

A **recursive** function calls itself on a **smaller** version of the problem. It needs:

1. a **base case**: an input so small the answer is known, with no further call;
2. a **recursive step** that moves towards the base case.

```python
def countdown(n):
    if n == 0:            # base case
        print("go")
        return
    print(n)
    countdown(n - 1)      # smaller step
```

Without a base case, the calls never end, until Python stops them with a `RecursionError`.

:::interactive{type="dsa" id="countdown-stack"}
:::
