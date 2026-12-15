# Recursion, trees and grid search

## Recursion: a function that calls itself

A **recursive** function solves a problem by solving a **smaller copy of the same problem**. It needs two parts:

1. a **base case**: an input so small that the answer is known, with no further call;
2. a **recursive step**: a call on a smaller input, moving towards the base case.

```python
def countdown(n):
    if n == 0:              # base case
        print("go")
        return
    print(n)
    countdown(n - 1)        # smaller step

countdown(3)                # 3, 2, 1, go
```

:::interactive{type="dsa" id="countdown-stack"}
:::

Without a base case the calls never stop. Python allows about 1,000 nested calls, then stops the program with a `RecursionError`.

## The call stack

Each call gets its own copy of its variables, stored in a **frame**. Frames are kept on the **call stack**: a stack exactly like the one in module 3. A new call is pushed on top; when it returns, it is popped, and the call below carries on where it left off.

```python
def show(n):
    if n == 0:
        return
    show(n - 1)
    print(n)          # runs only after the deeper call has returned

show(3)               # prints 1, 2, 3
```

`show(3)` waits for `show(2)`, which waits for `show(1)`, which waits for `show(0)`. The deepest call finishes first, so the printing happens on the way back: 1, 2, 3.


:::interactive{type="dsa" id="unwind-stack"}
:::

## Fibonacci, traced

The Fibonacci numbers start 0, 1, and each next one is the sum of the two before: 0, 1, 1, 2, 3, 5, 8, …

```python trace
def fib(n):
    if n <= 1:                         # base cases: fib(0) = 0, fib(1) = 1
        return n
    return fib(n - 1) + fib(n - 2)     # two smaller calls

print(fib(4))
```

Press **Visualize** and step through. Watch the frames pile up as calls go deeper, and disappear as each one returns its value to the frame below.

Each call makes two more calls, so the calls form a tree:

```mermaid
graph TD
  A["fib(4)"] --> B["fib(3)"]
  A --> C["fib(2)"]
  B --> D["fib(2)"]
  B --> E["fib(1)"]
  D --> F["fib(1)"]
  D --> G["fib(0)"]
  C --> H["fib(1)"]
  C --> I["fib(0)"]
```

The call tree for `fib(4)`: it calls `fib(3)` and `fib(2)`; `fib(3)` calls `fib(2)` and `fib(1)`; each `fib(2)` calls `fib(1)` and `fib(0)`. Nine calls in total, and `fib(2)` is worked out twice.


Watch the same tree grow call by call, with each answer filled in as its call returns:

:::interactive{type="dsa" id="fib-call-tree"}
:::

That repeated work grows fast: `fib(30)` makes over a million calls, about O(2ⁿ). The lab module shows how to remember answers so each is worked out once.

## Binary trees

A **tree** is a set of **nodes** joined from the top down. In a **binary tree** every node has at most two children, a **left** and a **right**.

```text
        3          ← root
       / \
      9   20       ← children of 3
         /  \
        15   7     ← leaves (with 9)
```

| Word | Meaning |
|---|---|
| root | the top node; it has no parent |
| child, parent | a node directly below another node is its child; that node is its parent |
| leaf | a node with no children |
| depth of the tree | the number of nodes on the longest path from the root to a leaf (3 here) |

In Python a node is a small object:

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
```

## Tree depth as a recursive question

Every child of a node is the root of a smaller tree, a **subtree**. So tree questions are naturally recursive: answer the question for each subtree, then combine.

*How deep is this tree?* One node for the root, plus the depth of the **deeper** subtree. An empty tree has depth 0.

```python trace
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(root):
    if root is None:                     # base case: empty tree
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
print(max_depth(root))
```

Each node is visited once: **O(n)**.

:::interactive{type="dsa" id="tree-depth"}
:::

## Grids

A grid is a list of rows: `grid[r][c]` is row `r`, column `c`. Each cell has up to four **neighbours**:

```text
             (r-1, c)
(r, c-1)      (r, c)      (r, c+1)
             (r+1, c)
```

Before using a neighbour, check it is inside the grid: `0 <= r < len(grid)` and `0 <= c < len(grid[0])`. Diagonal cells are not neighbours.

## Flood fill, once with recursion (DFS)

*Paint the start cell and every cell connected to it with the same colour*, like a paint-bucket tool.

**Depth-first search (DFS)** goes as far as it can in one direction before trying another. With recursion this is short:

```python
def flood_fill(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:                 # nothing to do, and avoids looping forever
        return image

    def fill(r, c):
        if r < 0 or r >= len(image) or c < 0 or c >= len(image[0]):
            return                   # outside the grid
        if image[r][c] != old:
            return                   # a different colour, or already painted
        image[r][c] = color
        fill(r + 1, c)
        fill(r - 1, c)
        fill(r, c + 1)
        fill(r, c - 1)

    fill(sr, sc)
    return image
```

Every cell is painted at most once and checks four neighbours: **O(rows × columns)**.


:::interactive{type="dsa" id="flood-dfs-stack"}
:::

:::callout{type="warning" title="The recursion limit"}
Recursive DFS keeps one frame on the call stack for every cell on its current path. A 100 × 100 region can make a path 10,000 cells long, far past Python's limit of about 1,000 calls. BFS avoids this.
:::

## Flood fill, once with a queue (BFS)

**Breadth-first search (BFS)** visits cells in rings: first the start, then its neighbours, then their neighbours. The cells waiting to be visited go in a **queue**, from module 3, instead of on the call stack.

```python
from collections import deque

def flood_fill_bfs(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:
        return image
    image[sr][sc] = color
    queue = deque([(sr, sc)])
    while queue:
        r, c = queue.popleft()
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if 0 <= nr < len(image) and 0 <= nc < len(image[0]) and image[nr][nc] == old:
                image[nr][nc] = color          # paint when queued, so it is queued once
                queue.append((nr, nc))
    return image
```

Same cells painted, same O(rows × columns), and no recursion limit.

:::interactive{type="dsa" id="flood-bfs"}
:::

| | DFS (recursive) | BFS |
|---|---|---|
| waiting work kept in | the call stack | a `deque` |
| visits cells | deep along one path first | in rings around the start |
| very large regions | can hit the recursion limit | fine |

## Going further: Power of Two

A power of two greater than 1 is even, and half of it is again a power of two. That is a recursive definition:

```python
def is_power_of_two(n):
    if n == 1:
        return True                      # 2 to the power 0
    if n <= 0 or n % 2 == 1:
        return False
    return is_power_of_two(n // 2)
```


:::interactive{type="dsa" id="power-of-two-calls"}
:::

Each call halves `n`, so it makes O(log n) calls.

## Going further: Number of Islands

*Count groups of connected land cells.* Scan every cell. Each time you find land that has not been visited, that is a new island: add 1, then flood-fill the whole island to water so you never count it again. Flood fill inside a loop, still O(rows × columns) overall.


:::interactive{type="dsa" id="islands-count"}
:::

## Clue words

- **Recursion:** *the same problem on a smaller input*, *subtree*, *nested*, *power of*.
- **Tree:** *root*, *children*, *leaf*, *depth*, *height*, *path from the root*.
- **Grid DFS or BFS:** *connected*, *region*, *island*, *flood*, *neighbouring cells*, *spread*. BFS also fits *level by level* and *nearest*.

## Summary

- Recursion = base case + smaller step. Each call has a frame on the call stack.
- Plain recursive Fibonacci repeats work and is about O(2ⁿ).
- Tree depth: `1 + max(depth(left), depth(right))`, with 0 for an empty tree. O(n).
- Flood fill visits each cell once. DFS uses the call stack; BFS uses a queue and has no recursion limit.
