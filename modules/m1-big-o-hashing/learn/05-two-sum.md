## Two Sum: ask a dict for the partner

For each number, the partner you need is `target - num`. Instead of searching the rest of the list for it (O(n) each time, O(n²) overall), ask a dict of the numbers **already seen**:

```python
seen = {}                        # number -> its index
for i, num in enumerate(nums):
    need = target - num
    if need in seen:
        return [seen[need], i]
    seen[num] = i
```

Check **before** you store, so a number can never pair with itself.

:::interactive{type="dsa" id="two-sum-seen"}
:::
