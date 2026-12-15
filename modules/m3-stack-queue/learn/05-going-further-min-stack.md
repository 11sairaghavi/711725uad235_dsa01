## Going further: remember the minimum

To answer "what is the smallest item?" in O(1), store each value **with the smallest value so far**:

```text
push 5   [(5, 5)]
push 3   [(5, 5), (3, 3)]
push 7   [(5, 5), (3, 3), (7, 3)]
pop      [(5, 5), (3, 3)]          smallest is still 3
```

The top pair always holds the current minimum, so `getMin` is just `self.items[-1][1]`.

:::interactive{type="dsa" id="min-stack-pairs"}
:::
