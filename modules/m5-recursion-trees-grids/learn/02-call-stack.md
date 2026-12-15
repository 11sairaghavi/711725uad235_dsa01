## The call stack

Every call gets a **frame** holding its own variables. Frames go on the **call stack**: a new call is pushed on top, and when it returns it is popped and the call below carries on.

```python
def show(n):
    if n == 0:
        return
    show(n - 1)
    print(n)        # runs after the deeper call returns
```

`show(3)` waits for `show(2)`, which waits for `show(1)`. The deepest call finishes first, so this prints 1, 2, 3.

:::interactive{type="dsa" id="unwind-stack"}
:::
