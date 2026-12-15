# Big-O, arrays and hashing

This course teaches six patterns that solve a large share of easy coding problems. For each one you will:

1. watch a problem solved step by step,
2. write the **brute force** first, the obvious way that is often slow,
3. write the **better way** using the pattern,
4. say the **Big-O** of both.

The aim is recognition, not speed. By the end of the day you should be able to read a new problem and say which pattern it needs.

## What Big-O means

Big-O describes **how the work grows when the input grows**. It does not measure seconds: seconds depend on the computer. It counts steps as a function of `n`, the size of the input, and keeps only the part that matters when `n` is large.

| Big-O | Name | When n doubles, the work… | Example |
|---|---|---|---|
| O(1) | constant | stays the same | read `nums[0]` |
| O(log n) | logarithmic | grows by one step | binary search (module 4) |
| O(n) | linear | doubles | one loop over the list |
| O(n²) | quadratic | becomes four times as much | a loop inside a loop |

How big is the difference? Here are the step counts for a list of `n` items:

| n | O(log n) | O(n) | O(n²) |
|---|---|---|---|
| 10 | about 3 | 10 | 100 |
| 1,000 | about 10 | 1,000 | 1,000,000 |
| 1,000,000 | about 20 | 1,000,000 | 1,000,000,000,000 |

A million squared is a trillion steps: hours of work for something an O(n) loop does in a blink.

:::interactive{type="dsa" id="big-o-growth"}
:::

## Reading Big-O from loops

You can usually read the Big-O straight from the loops.

**O(1): no loop over the input.** The work is the same however long the list is.

```python
def first(nums):
    return nums[0]
```

**O(n): one loop.** Each item is visited once.

```python
def total(nums):
    result = 0
    for x in nums:          # runs n times
        result += x
    return result
```

**O(n²): a loop inside a loop.** For each of the `n` items, the inner loop runs `n` times: n × n.

```python
def all_pairs(nums):
    for a in nums:          # n times
        for b in nums:      # n times for EACH a
            print(a, b)
```

:::callout{type="tip" title="Two rules for simplifying"}
**Drop constant factors:** two loops one after the other are n + n = 2n steps, and we still write O(n). **Keep only the biggest term:** n² + n is written O(n²), because for large n the n² part is all that matters.
:::

## Searching a list, or a set and dict

`x in my_list` looks like one step, but Python checks the items **one by one** until it finds `x`. That is O(n).

A `set` or a `dict` works differently. It turns the item into a number called a **hash**, and that number says where to look. So `x in my_set` and `my_dict[key]` take O(1) on average, however big they are.

| Operation | list | set / dict |
|---|---|---|
| `x in ...` | O(n) | O(1) on average |
| add an item | `append`: O(1) | `add` / `d[k] = v`: O(1) on average |

:::interactive{type="dsa" id="list-vs-set-search"}
:::

That one difference is the first pattern.

## Pattern 1: remember what you have seen

**The idea:** a nested loop often exists only to ask *"have I seen this before?"* or *"is its partner somewhere in the list?"*. Keep what you have seen in a set or dict, and that question costs O(1). The nested loop becomes one loop.

**The price:** the set or dict holds up to `n` items, so you use O(n) extra memory to save time. This trade, memory for speed, is very common.

### Contains Duplicate

*Return `True` if any value appears at least twice in `nums`.*

**Brute force:** compare every pair. O(n²) time, no extra memory.

```python
def contains_duplicate(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False
```


:::interactive{type="dsa" id="nested-loop-pairs"}
:::

**Better:** walk the list once, keeping a set of the numbers seen so far. O(n) time, O(n) extra memory.

```python trace
def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

print(contains_duplicate([4, 1, 7, 1]))
```

Press **Visualize** and step through. Watch `seen` grow by one number per loop, until the second `1` finds the first one already there.


:::interactive{type="dsa" id="duplicate-set"}
:::

### Two Sum

*Return the indexes of the two numbers that add up to `target`.*

**Brute force:** try every pair `i`, `j`. O(n²).

```python
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
```

**Better:** for each number, the partner you need is `target - num`. Keep a dict from each number seen to its index, and ask the dict. O(n).

```python trace
def two_sum(nums, target):
    seen = {}                          # number -> index
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:               # partner seen earlier?
            return [seen[need], i]
        seen[num] = i                  # store AFTER checking

print(two_sum([3, 8, 4, 6], 10))
```

Storing after checking matters: for `[3, 3]` with target 6 the second 3 finds the first, and for `[3]` with target 6 a number never pairs with itself.

:::interactive{type="dsa" id="two-sum-seen"}
:::

## Going further: Valid Anagram

*Are `s` and `t` anagrams: the same letters, the same number of times?*

- **Sort both and compare:** `sorted(s) == sorted(t)`. O(n log n).
- **Count with a dict:** add 1 for each letter of `s`, take 1 away for each letter of `t`. Every count must end at zero. O(n).

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)        # {'b': 1, 'a': 3, 'n': 2}
```


:::interactive{type="dsa" id="anagram-counts"}
:::

## Clue words

When a problem says any of these, think **dict or set**:

- *duplicate*, *seen before*, *unique*, *first repeated*
- *count*, *frequency*, *how many times*, *anagram*
- *a pair that adds up to*, *find the partner*

## Summary

- Big-O is how the work grows with `n`: O(1), O(log n), O(n), O(n²).
- One loop is O(n); a loop inside a loop is O(n²). Drop constants and smaller terms.
- `in` on a list is O(n); on a set or dict it is O(1) on average.
- Pattern 1: replace "search the rest of the list" with "ask the set or dict". O(n²) becomes O(n), at the cost of O(n) memory.
