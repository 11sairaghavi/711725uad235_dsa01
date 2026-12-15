## Going further: counting islands

An island is a group of `"1"` cells connected up, down, left or right.

Scan every cell. When you find a `"1"`:

1. add 1 to the count;
2. flood-fill from it, turning every connected `"1"` into `"0"`, so this island is never counted again.

That is flood fill inside a loop. Each cell is still handled a fixed number of times: O(rows × columns).

:::interactive{type="dsa" id="islands-count"}
:::
