## Going further: counting with a dict

Two words are **anagrams** if they have the same letters, the same number of times.

Sorting both words works, in O(n log n). Counting is O(n):

```python
counts = {}
for ch in "listen":
    counts[ch] = counts.get(ch, 0) + 1
```

Then go through the second word and take 1 away for each letter. If a letter is missing, or its count would drop below zero, the words are not anagrams.

`counts.get(ch, 0)` returns 0 for a letter that is not in the dict yet.

:::interactive{type="dsa" id="anagram-counts"}
:::
