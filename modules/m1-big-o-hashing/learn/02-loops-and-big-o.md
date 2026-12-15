## Reading Big-O from loops

**One loop** over `n` items runs its body `n` times: **O(n)**.

```python
for x in nums:
    total += x
```

**A loop inside a loop** runs the inner body `n` times for **each** of the `n` outer items: n × n, **O(n²)**.

```python
for a in nums:
    for b in nums:
        print(a, b)
```

Loops **one after the other** add up (n + n = 2n), and we still write **O(n)**: Big-O drops constant factors.

Watch a loop inside a loop compare every pair:

:::interactive{type="dsa" id="nested-loop-pairs"}
:::
