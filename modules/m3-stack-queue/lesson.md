# Stack and queue

Some problems are about the **order** in which you deal with things. Two structures cover most of them.

## LIFO and FIFO

A **stack** is *last in, first out* (LIFO): the newest item is handled first.

- a pile of plates: you take the one put on top last;
- the **Undo** button: it reverses your most recent change;
- the browser's **Back** button: it returns to the page you visited last.

A **queue** is *first in, first out* (FIFO): the oldest item is handled first.

- the line at the canteen counter;
- print jobs waiting for the printer;
- customers on hold: "your call will be answered in the order it was received".

:::interactive{type="dsa" id="lifo-fifo"}
:::

## A Python list as a stack

The end of a list is the top of the stack. Both operations there are O(1).

```python
stack = []
stack.append("a")     # push
stack.append("b")
top = stack[-1]       # peek: "b", nothing removed
item = stack.pop()    # pop: "b"
if not stack:         # empty?
    print("empty")
```

## collections.deque as a queue

You *could* use a list as a queue with `pop(0)`, but removing the first item makes Python shift every other item one place left: **O(n)** per removal. A `deque` (say "deck", a double-ended queue) removes from either end in **O(1)**.

```python
from collections import deque

queue = deque()
queue.append("Asha")      # join at the back
queue.append("Ravi")
first = queue.popleft()   # leave from the front: "Asha"
```

| Operation | list | deque |
|---|---|---|
| add at the end | `append`: O(1) | `append`: O(1) |
| remove from the end | `pop()`: O(1) | `pop()`: O(1) |
| remove from the front | `pop(0)`: **O(n)** | `popleft()`: O(1) |


:::interactive{type="dsa" id="pop0-shift"}
:::

:::callout{type="warning" title="pop and popleft"}
On a deque, `pop()` removes from the **back**, the end people join. A queue serves from the front: use `popleft()`.
:::

## Pattern 4a: a stack for matching pairs

*Valid Parentheses:* `s` contains only `()[]{}`. Is every bracket closed by the same type, in the right order? `"{[]}"` is valid; `"([)]"` is not.

**Brute force:** keep deleting `"()"`, `"[]"` and `"{}"` until nothing changes, then check the string is empty. Each pass is O(n), and you may need about n/2 passes: O(n²).

```python
def is_valid(s):
    while "()" in s or "[]" in s or "{}" in s:
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
    return s == ""
```

**Better:** the bracket that must close next is always the **most recently opened** one. That is exactly what the top of a stack holds.

```python trace
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:                       # a closing bracket
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:                                 # an opening bracket
            stack.append(ch)
    return len(stack) == 0                    # nothing left open

print(is_valid("{[()]}"))
```

One pass, each character pushed or popped once: **O(n)** time, O(n) memory for the stack.

:::interactive{type="dsa" id="brackets-stack"}
:::

## Queue using stacks

*Build a FIFO queue from two LIFO stacks.*

Push new items onto `inbox`. To take from the front, pour `inbox` into `outbox` one item at a time: that **reverses** the order, so the oldest item ends up on top of `outbox`.

```text
push 1, 2, 3     inbox [1, 2, 3]    outbox []
pop              inbox []           outbox [3, 2, 1]  → pop gives 1
push 4           inbox [4]          outbox [3, 2]
pop              outbox not empty   → pop gives 2
```

:::interactive{type="dsa" id="queue-two-stacks"}
:::

Pour only when `outbox` is empty. Each item is moved at most once, so over many operations every `push` and `pop` costs O(1) on average. This is called **amortised** O(1).

## Going further: Min Stack

*A stack that can also return its smallest item in O(1).*

`min(stack)` is O(n). Instead, store each value **together with the smallest value at that moment**:

```python
smallest = val if not self.items else min(val, self.items[-1][1])
self.items.append((val, smallest))
```

When you pop, the pair underneath already knows the minimum without the popped item.


:::interactive{type="dsa" id="min-stack-pairs"}
:::

## Clue words

- **Stack:** *matching*, *balanced*, *brackets*, *nested*, *undo*, *back*, *most recent*, *reverse*.
- **Queue:** *in order of arrival*, *first come first served*, *process in turn*, and later, *level by level* and *BFS*.

## Summary

- Stack: last in, first out. A list with `append`, `pop` and `[-1]`, all O(1).
- Queue: first in, first out. A `deque` with `append` and `popleft`, both O(1). Avoid `list.pop(0)`.
- Matching brackets is a stack problem: O(n) against O(n²) for repeated deleting.
- Two stacks make a queue with amortised O(1) operations.
