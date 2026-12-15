## Fibonacci: two calls each time

0, 1, 1, 2, 3, 5, 8, … each number is the sum of the two before.

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(4))
```

Watch the calls grow into a tree. `fib(4)` makes 9 calls, and `fib(2)` is worked out twice. For bigger `n` the repeats explode: about O(2ⁿ) calls.

:::interactive{type="dsa" id="fib-call-tree"}
:::
