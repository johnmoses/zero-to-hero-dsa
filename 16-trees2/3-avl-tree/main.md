# AVL Trees
`TIER: 2` · Reference

## Where you meet this
Insert 1, 2, 3, up to 1,000 in order into a plain search tree and you get a chain of 1,000 nodes, where a lookup can take 1,000 steps. An AVL tree rotates as it inserts and stays about 10 to 14 levels deep.
**Why it matters:** Balance is what keeps a search tree's lookups logarithmic.
**Next:** [Balancing and rotations](../5-balancing-and-rotations).
## Introduction
AVL trees are self-balancing binary search trees maintaining height balance for optimal operations.

## Details
The balance factor (height difference between left and right subtrees) is maintained at -1, 0, or 1.

Rotations (left, right, left-right, right-left) restore balance after insertions and deletions.

## Examples
After inserting nodes in AVL tree, rotations adjust structure to maintain balance.

## Key Concepts
- Height-balanced condition.  
- Rotations to maintain balance.  
- Ensures O(log n) height.

## Summary
AVL trees provide guaranteed performance through strict balancing.
