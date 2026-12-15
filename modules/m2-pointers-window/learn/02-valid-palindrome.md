## Valid Palindrome with two pointers

`"A man, a plan, a canal: Panama"` is a palindrome once you keep only **letters and digits** and ignore **case**.

Compare from both ends, skipping what does not count:

- `s[left]` is not a letter or digit (`not s[left].isalnum()`)? Move `left` right.
- `s[right]` is not? Move `right` left.
- Otherwise compare `s[left].lower()` with `s[right].lower()`. Different: not a palindrome. Same: move both inward.

Making a cleaned, reversed copy also works, but needs O(n) extra memory. Two pointers need none.

:::interactive{type="dsa" id="palindrome-skip"}
:::
