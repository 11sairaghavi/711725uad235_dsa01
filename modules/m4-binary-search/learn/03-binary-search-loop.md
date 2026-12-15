## The binary search loop

```python
low, high = 0, len(nums) - 1
while low <= high:
    mid = (low + high) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        low = mid + 1     # target is to the right
    else:
        high = mid - 1    # target is to the left
return -1
```

- `<=`: when `low == high`, one item is still left to check.
- `mid + 1` and `mid - 1`: `mid` was already checked.

:::interactive{type="dsa" id="binary-search-23"}
:::
