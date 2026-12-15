## Big-O: how the work grows

Big-O does not measure seconds. It describes **how the number of steps grows as the input grows**. We call the input size `n`.

| Big-O | When n doubles, the work… |
|---|---|
| O(1) | stays the same |
| O(n) | doubles |
| O(n²) | becomes four times as much |

A loop that looks at every item once does `n` steps. Give it twice the items and it does twice the work: that is **O(n)**.

:::interactive{type="dsa" id="big-o-growth"}
:::
