## Going further: where would it go?

When binary search ends **without** finding the target, `low` has moved past every smaller item. So `low` is exactly where the target would be inserted to keep the list sorted.

```text
nums = [1, 3, 5, 6], target = 2
mid 1: 3 > 2, so high = 0
mid 0: 1 < 2, so low = 1
stop: return low = 1
```

Same loop as before. Only the last line changes: `return low`.

:::interactive{type="dsa" id="search-insert-2"}
:::
