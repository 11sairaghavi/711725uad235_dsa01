## Two pointers from both ends

Put `left` at the first index and `right` at the last. Look at both items, then move the pointers towards each other. Stop when they meet.

```python
left, right = 0, len(items) - 1
while left < right:
    # compare or swap items[left] and items[right]
    left += 1
    right -= 1
```

Each step moves a pointer, so the loop runs at most `n` times: **O(n)** time, and no extra list: **O(1)** memory.

:::interactive{type="dsa" id="reverse-pointers"}
:::
