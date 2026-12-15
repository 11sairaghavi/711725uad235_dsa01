## Searching for a boundary

Sometimes you are not matching one value. You want the **first place where something becomes true**:

```text
version:  1    2    3    4    5
bad?      no   no   no   yes  yes
```

- `mid` is bad: the first bad one is `mid` **or earlier**, so keep it: `high = mid`.
- `mid` is good: the first bad one is later: `low = mid + 1`.

Loop `while low < high:`. When they meet, `low` is the answer.

:::interactive{type="dsa" id="first-bad-boundary"}
:::
