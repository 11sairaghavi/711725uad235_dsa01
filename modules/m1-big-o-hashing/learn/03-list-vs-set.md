## Searching: list or set?

`x in my_list` checks the items one by one: **O(n)**.

A `set` (and a `dict`) turns each item into a number called a **hash** that says where it is stored, so `x in my_set` jumps straight there: **O(1)** on average.

```python
names_list = ["Asha", "Ravi", "Meena"]
names_set = {"Asha", "Ravi", "Meena"}

print("Ravi" in names_list)   # True, after checking items one by one
print("Ravi" in names_set)    # True, in one step
```

For three names you will not notice. For a million names, asked thousands of times, the set is the only sensible choice.

:::interactive{type="dsa" id="list-vs-set-search"}
:::
