## Halve what is left

To find a number from 1 to 100 with "higher or lower" answers, guess the **middle**. Whatever the answer, half the numbers are gone:

100 → 50 → 25 → 13 → 7 → 4 → 2 → 1: at most **7 guesses**, not 100.

**Binary search** does the same with a list. It works only if the list is **sorted**: then "the middle item is too small" proves the target is to its right.

Linear search on a sorted list checks one item at a time:

:::interactive{type="dsa" id="linear-search-23"}
:::
