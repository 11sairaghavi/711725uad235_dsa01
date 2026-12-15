# Lab: revision and practice round

This last hour has three parts:

1. **Recap (25 minutes):** the six patterns and the clue words that point to each.
2. **Practice round (35 minutes):** three easy problems, solved in pairs.
3. **Quiz:** ten quick questions at 4:20.

## The six patterns

| # | Pattern | Clue words | Brute force | Better way |
|---|---|---|---|---|
| 1 | Arrays and hashing | duplicate, seen before, count, anagram, pair that adds up to | O(n²) | O(n) with a dict or set |
| 2 | Two pointers | sorted, pair, palindrome, reverse, from both ends | O(n²) | O(n), O(1) memory |
| 3 | Sliding window | consecutive, contiguous, subarray, substring, of size k | O(n·k) | O(n) |
| 4 | Stack and queue | matching, brackets, undo, most recent; in order of arrival | O(n²) | O(n) |
| 5 | Binary search | sorted, find the position, first or last that …, O(log n) | O(n) | O(log n) |
| 6 | Recursion, trees and grids | tree, depth, subtree; connected cells, region, island, flood | | O(n) or O(rows × columns) |

## Which pattern? A quick chart

```mermaid
graph TD
  A{"Is the input a tree or a grid?"} -->|Yes| R["Recursion: DFS, or BFS with a queue"]
  A -->|No| B{"Is the list sorted?"}
  B -->|"Yes, find a position"| BS["Binary search"]
  B -->|"Yes, find a pair"| TP["Two pointers"]
  B -->|No| C{"Consecutive items of a fixed size?"}
  C -->|Yes| W["Sliding window"]
  C -->|No| D{"Matching pairs, or most recent first?"}
  D -->|Yes| S["Stack"]
  D -->|No| H["Dict or set: remember what you have seen"]
```

Read the chart from the top. A tree or grid points to recursion with DFS or BFS. A sorted list points to binary search when you want a position, or two pointers when you want a pair. Consecutive items of a fixed size point to a sliding window. Matching pairs or "most recent first" point to a stack. If none of these fit, try a dict or set that remembers what you have seen.

The chart is a starting point, not a rule. Some problems fit two patterns: Two Sum on a **sorted** list can use two pointers or a dict.

## The method, for every problem

1. **Understand:** read the problem and work one small example by hand.
2. **Brute force:** write the obvious solution, even if it is slow. A correct slow answer beats a fast wrong one.
3. **Big-O:** count the loops. Say it aloud: "two nested loops, O(n²)".
4. **Clue words:** which words in the problem point to a pattern?
5. **Better way:** rewrite with the pattern and state its Big-O, for time and for memory.
6. **Edge cases:** an empty input, one item, no answer, duplicates, negative numbers.

## The practice round

Work in pairs, **driver and navigator**:

- The **driver** types.
- The **navigator** reads every line aloud, checks it against the examples, and watches for edge cases.
- Swap after each problem.

The three problems: **Valid Anagram**, **Search Insert Position**, and **Two Sum** from memory. Before typing each one, the pair says the brute force, its Big-O, the clue words and the better way.

## Going further: memoisation, the first step into DP

*Climbing Stairs:* each move climbs 1 or 2 steps. In how many ways can you climb `n` steps?

The last move came from step `n - 1` (a 1-step) or from step `n - 2` (a 2-step), so:

```text
ways(n) = ways(n - 1) + ways(n - 2),   ways(1) = 1,   ways(2) = 2
```

That is Fibonacci again, and plain recursion repeats the same work: about O(2ⁿ).

:::interactive{type="dsa" id="stairs-repeats"}
:::

The fix is to **remember** each answer the first time you work it out. This is called **memoisation**:

```python trace
def climb_stairs(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 2:
        return n
    if n in memo:                      # worked out before: reuse it
        return memo[n]
    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)
    return memo[n]

print(climb_stairs(5))
```

Now each `n` is worked out once: **O(n)**. A dict from module 1 has rescued a recursion from module 5.

:::interactive{type="dsa" id="stairs-memo"}
:::

Solving a problem by combining remembered answers to smaller copies of it is **dynamic programming** (DP). Weighted graphs and DP in depth come in later courses.

## Cheat sheet

Each pattern with its clue words and a code template. The same sheet is in the course's `resources/cheat-sheet.md`, to print and take home.

**1. Arrays and hashing:** *duplicate, seen before, count, anagram, pair that adds up to.*

```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:
        return [seen[target - x], i]
    seen[x] = i
```

**2. Two pointers:** *sorted, pair, palindrome, from both ends.*

```python
left, right = 0, len(nums) - 1
while left < right:
    total = nums[left] + nums[right]
    if total == target:
        return [left, right]
    if total < target:
        left += 1
    else:
        right -= 1
```

**3. Sliding window:** *consecutive, contiguous, subarray or substring of size k.*

```python
window = sum(nums[:k])
best = window
for i in range(k, len(nums)):
    window += nums[i] - nums[i - k]
    best = max(best, window)
```

**4. Stack and queue:** *matching, brackets, undo, most recent; in order of arrival.*

```python
stack = []                 # stack.append(x), stack.pop(), stack[-1]
from collections import deque
queue = deque()            # queue.append(x), queue.popleft()
```

**5. Binary search:** *sorted, find the position, first that …, O(log n).*

```python
low, high = 0, len(nums) - 1
while low <= high:
    mid = (low + high) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
return low                 # -1 for "not found", low for the insert position
```

**6. Recursion, trees and grids:** *tree, depth; connected, region, island, flood.*

```python
def depth(node):
    if node is None:
        return 0
    return 1 + max(depth(node.left), depth(node.right))

queue = deque([(sr, sc)])  # BFS on a grid
while queue:
    r, c = queue.popleft()
    for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == old:
            grid[nr][nc] = new
            queue.append((nr, nc))
```

## Summary

- Six patterns: hashing, two pointers, sliding window, stack and queue, binary search, recursion with trees and grids.
- Clue words in the problem point to the pattern.
- Always: example by hand, brute force, Big-O, pattern, better way, edge cases.
- Memoisation remembers answers so recursion stops repeating work: the first idea of dynamic programming.
