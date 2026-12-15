## Going further: pairs on a sorted list

In a **sorted** list, start `left` at the smallest item and `right` at the largest:

- sum too **big**: move `right` left, to a smaller number;
- sum too **small**: move `left` right, to a bigger number;
- equal: found it.

Each step rules one item out for good, so this is O(n) with no extra memory. Two Sum's dict also works, but uses O(n) memory; on a sorted list, two pointers are enough.

:::interactive{type="dsa" id="pair-pointers"}
:::
