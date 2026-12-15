## Brackets need a stack

In `{[()]}` each closing bracket must match the **most recently opened** bracket that is still open. The top of a stack is always that bracket.

- Opening bracket: push it.
- Closing bracket: the stack must not be empty, and the popped bracket must be its partner.
- At the end: the stack must be empty.

```python
pairs = {")": "(", "]": "[", "}": "{"}
```

One pass: **O(n)**. Repeatedly deleting `()` pairs from the string would be O(n²).

:::interactive{type="dsa" id="brackets-stack"}
:::
