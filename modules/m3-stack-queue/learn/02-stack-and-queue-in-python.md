## In Python

**Stack: a list.** The end of the list is the top.

```python
stack = []
stack.append(x)     # push
stack[-1]           # peek at the top
stack.pop()         # pop the top
```

**Queue: a deque.** Join at the back, leave from the front.

```python
from collections import deque
queue = deque()
queue.append(x)     # join the back
queue.popleft()     # leave the front
```

All of these are O(1). Do not use `list.pop(0)` for a queue: it shifts every other item, which is O(n).

:::interactive{type="dsa" id="pop0-shift"}
:::
