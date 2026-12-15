# Two pointers and sliding window

Both patterns in this module walk a list **once**, with one or two index variables, instead of looping inside a loop. They turn O(n²) or O(n·k) work into O(n), usually with no extra memory at all.

## Pattern 2: two pointers from both ends

Put one index, `left`, at the start and another, `right`, at the end. Look at both items, decide, then move one or both pointers **towards the middle**. Stop when they meet.

```python
left, right = 0, len(items) - 1
while left < right:
    # look at items[left] and items[right], decide
    left += 1
    right -= 1
```

Every step moves at least one pointer, so the loop runs at most `n` times: **O(n)** time and **O(1)** extra memory.

The simplest use is reversing a list in place:

```python trace
letters = ["d", "r", "a", "w"]
left, right = 0, len(letters) - 1
while left < right:
    letters[left], letters[right] = letters[right], letters[left]
    left += 1
    right -= 1
print(letters)
```

Press **Visualize** and watch the two pointers swap the outside pair, then the inside pair, then stop.


:::interactive{type="dsa" id="reverse-pointers"}
:::

## Valid Palindrome

*After keeping only letters and digits and ignoring case, does the phrase read the same both ways?* `"A man, a plan, a canal: Panama"` does.

**Brute force:** build a cleaned copy and compare it with its reverse.

```python
def is_palindrome(s):
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    return cleaned == cleaned[::-1]
```

This is already O(n) time, but it builds two new lists: O(n) extra memory.

**Two pointers:** compare from both ends of the original string, skipping characters that do not count. O(n) time, O(1) memory.

```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True
```


:::interactive{type="dsa" id="palindrome-skip"}
:::

:::callout{type="info" title="Same Big-O, less memory"}
Not every better way changes the time. Here both versions are O(n) time; the two-pointer version wins on memory. Say both when you describe a solution.
:::

## Pair with a target sum on a sorted list

*In a **sorted** list, find two items that add up to `target`.*

Start with `left` at the smallest item and `right` at the largest:

- sum too **big**? Move `right` left: the next item is smaller.
- sum too **small**? Move `left` right: the next item is bigger.
- equal? Found it.

This only works because the list is sorted. Each step rules out one item for good, so it is O(n), against O(n²) for checking every pair.

:::interactive{type="dsa" id="pair-pointers"}
:::

## Pattern 3: the fixed-size sliding window

*Find the largest sum of any `k` consecutive items.*

**Brute force:** for every starting index, add up the next `k` items. There are about `n` windows and each costs `k` additions: **O(n·k)**. With `n = 100,000` and `k = 50,000` that is billions of additions.


:::interactive{type="dsa" id="window-brute"}
:::

**Notice:** neighbouring windows share all but one item at each end. Sliding the window one place right means **one item enters and one item leaves**:

```text
[2, 1, 5] 1  3  2      sum 8
 2 [1, 5, 1] 3  2      sum 8 + 1 - 2 = 7
```

So keep a running `window` sum, and update it in O(1) per step:

```python trace
def max_sum_subarray(nums, k):
    window = sum(nums[:k])                  # first window
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]     # add the new, drop the old
        best = max(best, window)
    return best

print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
```

The first sum costs `k` steps and the slide costs `n - k`, so the total is **O(n)**.

:::interactive{type="dsa" id="window-max-sum"}
:::

:::callout{type="warning" title="Two common bugs"}
Start `best` at the first window's sum, not 0: if every number is negative, the answer is negative. And let the loop run all the way: `range(k, len(nums))` already stops at the last index.
:::

## Clue words

- **Two pointers:** *sorted*, *pair*, *palindrome*, *reverse*, *from both ends*, *in place*.
- **Sliding window:** *consecutive*, *contiguous*, *subarray*, *substring*, *of size k*, *every k items*.

## Summary

- Two pointers start at both ends and move inward: O(n) time, O(1) memory.
- On a sorted list, the sum tells you which pointer to move.
- A fixed-size window slides by adding one item and dropping one: O(n) instead of O(n·k).
- Same Big-O can still differ in memory; mention both.
