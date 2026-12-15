## Tree words

```text
        3          root
       / \
      9   20       children of 3
         /  \
        15   7     leaves (and 9)
```

- **root**: the top node, with no parent.
- **child**: a node directly below another, its **parent**. In a **binary tree** each node has at most two: `left` and `right`.
- **leaf**: a node with no children.
- **depth** of the tree: the number of nodes on the longest root-to-leaf path. Here it is 3.

:::interactive{type="dsa" id="tree-depth"}
:::
