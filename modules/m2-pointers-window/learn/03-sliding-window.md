## A window that slides

*Largest sum of any 3 consecutive items in `[2, 1, 5, 1, 3, 2]`?*

Neighbouring windows share most of their items. Moving the window one place right, **one item enters and one leaves**:

```text
[2, 1, 5] 1  3  2     sum 8
 2 [1, 5, 1] 3  2     sum 8 + 1 - 2 = 7
```

So keep a running sum and update it: `window += nums[i] - nums[i - k]`.

:::interactive{type="dsa" id="window-max-sum"}
:::
