# DSA six patterns: cheat sheet

**The method:** example by hand → brute force → its Big-O → clue words → better way → its Big-O → edge cases (empty, one item, no answer).

**Big-O:** O(1) no loop · O(log n) halving · O(n) one loop · O(n²) loop in a loop. Drop constants; keep the biggest term.

| # | Pattern | Clue words | Better way |
|---|---|---|---|
| 1 | Arrays and hashing | duplicate, seen before, count, anagram, pair that adds up to | dict or set, O(n) |
| 2 | Two pointers | sorted, pair, palindrome, reverse, from both ends | O(n), O(1) memory |
| 3 | Sliding window | consecutive, contiguous, subarray or substring of size k | O(n) |
| 4 | Stack and queue | matching, brackets, undo, most recent; in order of arrival | O(n) |
| 5 | Binary search | sorted, find the position, first or last that … | O(log n) |
| 6 | Recursion, trees, grids | tree, depth, subtree; connected, region, island, flood | O(n), O(rows × cols) |

## 1. Arrays and hashing

```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:          # check first …
        return [seen[target - x], i]
    seen[x] = i                     # … then store
```

## 2. Two pointers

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

## 3. Sliding window (size k)

```python
window = sum(nums[:k])
best = window
for i in range(k, len(nums)):
    window += nums[i] - nums[i - k]   # add new, drop old
    best = max(best, window)
```

## 4. Stack and queue

```python
stack = []                    # push: append(x)   pop: pop()   top: [-1]
from collections import deque
queue = deque()               # join: append(x)   leave: popleft()   never list.pop(0)

pairs = {")": "(", "]": "[", "}": "{"}
for ch in s:
    if ch in pairs:
        if not stack or stack.pop() != pairs[ch]:
            return False
    else:
        stack.append(ch)
return not stack
```

## 5. Binary search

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
return -1                     # or: return low (insert position)

# First true ("first bad version"):
low, high = 1, n
while low < high:
    mid = (low + high) // 2
    if is_bad(mid):
        high = mid
    else:
        low = mid + 1
return low
```

## 6. Recursion, trees and grids

```python
def depth(node):                  # base case + smaller step
    if node is None:
        return 0
    return 1 + max(depth(node.left), depth(node.right))

queue = deque([(sr, sc)])         # BFS flood fill
grid[sr][sc] = new
while queue:
    r, c = queue.popleft()
    for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == old:
            grid[nr][nc] = new
            queue.append((nr, nc))
```

## Next: dynamic programming

Recursion that repeats work + a dict of remembered answers (memoisation) = O(n) instead of O(2ⁿ). Example: Climbing Stairs.
