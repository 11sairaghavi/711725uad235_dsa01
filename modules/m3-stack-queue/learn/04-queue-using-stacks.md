## A queue from two stacks

Push new items onto `inbox`. When you need the front and `outbox` is empty, pop **every** item from `inbox` and push it onto `outbox`. That reverses the order, so the oldest item is now on top of `outbox`.

```text
push 1, 2, 3   inbox [1, 2, 3]   outbox []
peek or pop    inbox []          outbox [3, 2, 1]   front is 1
```

Only pour when `outbox` is empty, or the order gets mixed up. Each item moves once, so the cost is O(1) on average: **amortised O(1)**.

:::interactive{type="dsa" id="queue-two-stacks"}
:::
