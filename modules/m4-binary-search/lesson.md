# Binary search

## The guessing game

*I am thinking of a number from 1 to 100. After each guess I say "higher" or "lower".*

- Guessing 1, 2, 3, … could take 100 guesses: **linear search**, O(n).
- Guessing the **middle**, 50, throws away half the numbers whatever the answer. Then guess the middle of what is left, 25 or 75, and so on.

100 → 50 → 25 → 13 → 7 → 4 → 2 → 1. At most **7 guesses**.

Compare linear search on a sorted list: it checks items one by one from the start.

:::interactive{type="dsa" id="linear-search-23"}
:::

That is **binary search**. It needs one thing: the values must be **sorted**, so that "the middle is too small" tells you the answer is to the right.

## Pattern 5: halve the search space

Keep two indexes, `low` and `high`, around the part of the list where the target could still be. Look at the middle, then throw away the half that cannot contain it.

```python
def search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:                # something left to look at
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1             # target is to the right
        else:
            high = mid - 1            # target is to the left
    return -1                         # range is empty: not there
```

:::interactive{type="dsa" id="binary-search-23"}
:::

Three details that cause most bugs:

1. `while low <= high`, with `<=`: when `low == high` there is still one item to check.
2. `low = mid + 1` and `high = mid - 1`: `mid` has been checked, so leave it out. Writing `low = mid` can loop forever.
3. `(low + high) // 2` uses whole-number division, so `mid` is always a valid index.

Trace it on a small example yourself:

```python trace
nums = [1, 3, 5, 7, 9, 11, 13]
target = 11
low, high = 0, len(nums) - 1
while low <= high:
    mid = (low + high) // 2
    if nums[mid] == target:
        break
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print("found at", mid)
```

## Why it is O(log n)

Each step halves what is left: n, n/2, n/4, … 1. The number of halvings it takes to get from `n` down to 1 is called **log₂ n**.

| n | halvings until 1 item is left |
|---|---|
| 8 | 3 |
| 1,024 | 10 |
| 1,000,000 | about 20 |
| 1,000,000,000 | about 30 |

A thousand times more data costs only about 10 more steps. That is why binary search is **O(log n)**, and why it is worth sorting data you will search many times.

## Searching for a boundary: First Bad Version

*Versions 1 to n; from some version on, every version is bad. Find the first bad one.*

```text
version:  1    2    3    4    5    6
bad?      no   no   no   yes  yes  yes
```

There is no single value to match. Instead you look for the place where the answer **changes from no to yes**. The list of answers is "sorted" (all the noes come before all the yeses), so binary search still works, with a slightly different loop:

```python
def first_bad_version(n):
    low, high = 1, n
    while low < high:
        mid = (low + high) // 2
        if is_bad_version(mid):
            high = mid          # mid might be the first bad one: keep it
        else:
            low = mid + 1       # mid is good: the first bad one is after it
    return low                  # low == high: the boundary
```

:::interactive{type="dsa" id="first-bad-boundary"}
:::

Note the two differences: `while low < high` and `high = mid`. The loop stops when the range is down to one version, and that one is the answer. For two billion versions it checks about 31.

## Going further: Search Insert Position

*Return the index of `target`, or where it would be inserted to keep the list sorted.*

Run the normal binary search. If the target is missing, the loop ends with `low` just past every smaller item, which is exactly the insert position. So the only change is the last line: `return low` instead of `return -1`.

```text
nums = [1, 3, 5, 6], target = 2
low 0, high 3 → mid 1 (3 > 2)  → high 0
low 0, high 0 → mid 0 (1 < 2)  → low 1
low 1 > high 0: stop, return 1
```


:::interactive{type="dsa" id="search-insert-2"}
:::

## Clue words

*sorted*, *find the position*, *search*, *first* or *last that …*, *minimum value such that …*, *insert*, and any time a problem asks for O(log n).

## Summary

- Binary search needs sorted data. Look at the middle and throw away half.
- Exact match: `while low <= high`, `low = mid + 1`, `high = mid - 1`, return `-1` when the range is empty.
- Boundary search: `while low < high`, `high = mid`, return `low`.
- O(log n): about 20 steps for a million items, 30 for a billion.
