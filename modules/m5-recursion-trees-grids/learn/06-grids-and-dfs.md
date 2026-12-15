## Grids and recursive flood fill

`grid[r][c]` is row `r`, column `c`. A cell's neighbours are up, down, left and right; check they are inside the grid first.

**Flood fill with DFS:** paint a cell, then call the same function on its four neighbours. Stop when:

- the cell is outside the grid, or
- it is not the old colour (a different colour, or already painted).

If the start cell already has the new colour, return straight away, or the fill never ends.

:::interactive{type="dsa" id="flood-dfs-stack"}
:::
