# Master Patterns

The core idea of this repo: you don't need to solve thousands of problems. You need
to learn a small set of **patterns** and, crucially, the **signals** that tell you
which one to reach for. Learn the pattern once; recognize it everywhere.

Each pattern below lists the *trigger signals* (what in a problem statement points to
it) and the topics in this repo that teach it. Tier 1 topics carry a greppable
`PATTERN:` field, so this index can be regenerated:

```sh
grep -rn "^PATTERN:" --include=main.py .
```

> Status legend: ✅ has an Explained (Tier 1) walkthrough · ⬜ planned

---

## Signal → Pattern (the decision table)

The real skill isn't "I know Kadane's" — it's seeing a problem's *signals* and knowing
which pattern to reach for. Scan this first; then jump to the pattern below.

| When you see in the problem…                                            | Reach for…                      |
| ----------------------------------------------------------------------- | ------------------------------- |
| best sum/length over a **contiguous** subarray                          | Running-State DP (Kadane's)     |
| subarray/substring of a **fixed length k**                              | Sliding Window — fixed          |
| longest/shortest window satisfying a constraint; "at most / exactly K"  | Sliding Window — variable       |
| **sorted** array + pair/triplet to a target; palindrome check           | Two Pointers (opposite ends)    |
| linked-list cycle; find the middle; cycle in a functional graph         | Fast & Slow Pointers            |
| **sorted/rotated** array; find element, boundary, or first-true         | Binary Search on Index          |
| "minimize the max" / "maximize the min"; monotone feasibility check     | Binary Search on the Answer     |
| many range-sum queries; range updates; subarray sum equals K            | Prefix Sum / Difference Array   |
| "have I seen this?"; complement lookup; counting; grouping              | Hashing for O(1) lookup         |
| next/previous greater-or-smaller element; spans; histogram area         | Monotonic Stack                 |
| sliding-window max/min in O(n)                                          | Monotonic Deque                 |
| k largest/smallest; running median; merge k sorted streams              | Heap / Top-K                    |
| **fewest** steps/levels; grid shortest path (unweighted); level order   | BFS                             |
| enumerate all subsets/permutations/combinations; constraints to satisfy | DFS / Backtracking              |
| ordering with prerequisites/dependencies; "build order"; a DAG          | Topological Sort                |
| connectivity; number of components; cycle in an **undirected** graph    | Union-Find (DSU)                |
| count paths; min cost on a grid; choices with overlapping subproblems   | 1D/2D/Grid DP                   |
| split in half, solve, combine; the "merge" step dominates               | Divide & Conquer                |

---

## 1. Running-State DP (Kadane's)
**Signals:** contiguous subarray/substring + optimizing a sum, product, or length;
"best over all subarrays."
**Idea:** carry one running value forward; at each element, decide extend vs. restart.
- ✅ `3-arrays/5-kadane-maximum-subarray`

## 2. Sliding Window — fixed size
**Signals:** subarray/substring of a *given length* k; average/sum over every window.
- ✅ `5-two-pointers/3-fixed-size-sliding-window`

## 3. Sliding Window — variable size
**Signals:** longest/shortest subarray/substring satisfying a constraint; "at most / exactly K."
- ✅ `5-two-pointers/4-variable-size-sliding-window`
- ⬜ `4-strings`

## 4. Two Pointers (opposite ends)
**Signals:** sorted array; pair/triplet summing to a target; palindrome checks.
- ✅ `5-two-pointers/2-two-pointers-technique`

## 5. Fast & Slow Pointers (Floyd's)
**Signals:** linked list cycle detection; find middle; cycle in a functional graph.
- ✅ `8-linked-lists1/3-fast-and-slow-pointers` (canonical home)
- ✅ `9-linked-lists2/4-cycle-detection`

## 6. Binary Search on Index
**Signals:** sorted (or rotated-sorted) array; find element / boundary / first-true.
- ✅ `14-searching/3-binary-search`
- ✅ `14-searching/4-search-in-rotated-arrays`

## 7. Binary Search on the Answer
**Signals:** "minimize the maximum / maximize the minimum"; monotone feasibility check.
- ✅ `14-searching/11-search-problems`

## 8. Prefix Sum / Difference Array
**Signals:** many range-sum queries; range updates; subarray sum equals K.
- ✅ `6-prefix-sum/3-difference-arrays`
- ✅ `6-prefix-sum/4-application-examples`

## 9. Hashing for O(1) lookup
**Signals:** "have I seen this before?"; complement lookup; counting frequencies; grouping.
- ✅ `12-hash/6-common-patterns`

## 10. Monotonic Stack
**Signals:** next/previous greater or smaller element; spans; histogram areas.
- ✅ `11-stacks-queues2/2-monotonic-stacks` (canonical home)
- ✅ `25-adv-ds2/6-monotonic-stack-applications`

## 11. Monotonic Deque
**Signals:** sliding-window maximum/minimum in O(n).
- ✅ `11-stacks-queues2/3-monotonic-queues`

## 12. Heap / Top-K
**Signals:** k largest/smallest; running median; merge k sorted streams.
- ✅ `18-heaps/5-top-k-problems`

## 13. BFS (shortest path, unweighted)
**Signals:** fewest steps/levels; grid shortest path; level-order traversal.
- ✅ `19-graphs1/5-bfs`

## 14. DFS / Backtracking
**Signals:** enumerate all combinations/permutations/subsets; constraint satisfaction.
- ✅ `19-graphs1/4-dfs` (graph traversal)
- ✅ `26-divide-backtrack/5-backtracking` (N-Queens, canonical home)
- ✅ `26-divide-backtrack/6-constraint-satisfaction` (Sudoku)

## 15. Topological Sort
**Signals:** ordering with dependencies/prerequisites; DAG; "build order."
- ✅ `20-graphs2/4-topological-sorting`
- ⬜ `13-sorting/12-topological-sort` (judgment call — see ROLLOUT.md)

## 16. Union-Find (DSU)
**Signals:** connectivity; number of components; detect cycle in an undirected graph.
- ✅ `24-adv-ds1/2-union-find`

## 17. Grid/Interval DP & 1D/2D DP
**Signals:** count paths; min cost on a grid; choices with overlapping subproblems.
- ✅ `22-dp1/4-1d-dp-patterns` (1D)
- ✅ `22-dp1/5-2d-dp-patterns` (2D / LCS)
- ✅ `23-dp2/2-string-dp` (edit distance)
- ✅ `23-dp2/3-dp-optimization` (space optimization)

## 18. Divide & Conquer
**Signals:** split in half, solve, combine; "merge" step dominates (merge sort, quickselect).
- ✅ `26-divide-backtrack/2-divide-and-conquer` (merge sort, canonical home)
- ✅ `26-divide-backtrack/4-classic-problems` (quickselect)
