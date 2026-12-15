## Pattern 1: remember what you have seen

**Contains Duplicate:** is any value in the list twice?

**Brute force:** compare every pair with two loops. O(n²).

**Better:** walk the list once, and keep a set of the numbers you have already seen. Each check is O(1), so the whole walk is **O(n)**.

```python
seen = set()
for num in nums:
    if num in seen:      # seen it before: a duplicate
        return True
    seen.add(num)
return False
```

The set costs up to `n` items of extra memory. You trade memory for speed.

:::interactive{type="dsa" id="duplicate-set"}
:::
