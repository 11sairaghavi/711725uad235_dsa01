## Depth as a recursive question

Each child is the root of a smaller tree. So: *the depth of a tree is 1, for its root, plus the depth of its deeper subtree.* An empty tree (`None`) has depth 0.

```python
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

Every node is visited once: O(n).
