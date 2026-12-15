## Flood fill with a queue (BFS)

Recursion keeps waiting work on the call stack, and Python stops at about 1,000 calls deep. **BFS** keeps it in a `deque` instead:

1. Paint the start cell and put it in the queue.
2. While the queue is not empty, take the cell at the front.
3. Paint each old-coloured neighbour and add it to the back of the queue.

Painting a cell when it is queued stops it from being queued twice.

:::interactive{type="dsa" id="flood-bfs"}
:::
