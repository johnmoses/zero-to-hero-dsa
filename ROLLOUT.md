# Explained-Tier Roll-Out

Tracks the conversion of single-insight topics to the Tier 1 ("Explained") recipe
(see [`TEACHING_TEMPLATE.md`](./TEACHING_TEMPLATE.md)). Tier 2 topics are concept
surveys and intros — they stay as reference and are **not** a backlog item.

Verify any batch with:

```sh
./run_tests.sh                 # all Tier 1 topics, all languages
./run_tests.sh 5-two-pointers  # scope to one chapter
```

Legend: ✅ done · 🔜 queued this phase · ⬜ Tier 1, not started · 🔧 judgment call
(decide Tier 1 vs 2) · ◻️ Tier 2 (reference, no action)

---

## Phase 1 — High-leverage pattern core

Ordered by how many problems each pattern unlocks. One pattern per batch; flip the
`PATTERNS.md` row to ✅ when the batch is green.

1. **Two Pointers & Sliding Window** — `5-two-pointers` — ✅ **done**
   - ✅ `2-two-pointers-technique` (Two Pointers, opposite ends)
   - ✅ `3-fixed-size-sliding-window` (Sliding Window — fixed)
   - ✅ `4-variable-size-sliding-window` (Sliding Window — variable)
2. **Hashing** — `12-hash` — ✅ **done**
   - ✅ `6-common-patterns` (Hashing for O(1) lookup)
3. **Binary Search** — `14-searching` — ✅ **done**
   - ✅ `3-binary-search` (Binary Search on Index — canonical home)
   - ✅ `4-search-in-rotated-arrays`
   - ✅ `11-search-problems` (Binary Search on the Answer)
4. **Fast / Slow Pointers** — linked lists — ✅ **done**
   - ✅ `8-linked-lists1/3-fast-and-slow-pointers` (canonical home)
   - ✅ `9-linked-lists2/4-cycle-detection` (points back to canonical)
5. **Monotonic Stack / Queue** — `11-stacks-queues2` — ✅ **done**
   - ✅ `2-monotonic-stacks` (canonical home)
   - ✅ `3-monotonic-queues` (Monotonic Deque)
   - ✅ `25-adv-ds2/6-monotonic-stack-applications` (points back to canonical)
6. **BFS / DFS** — `19-graphs1` — ✅ **done**
   - ✅ `4-dfs`
   - ✅ `5-bfs`
7. **Heap / Top-K** — `18-heaps` — ✅ **done**
   - ✅ `5-top-k-problems`
8. **Dynamic Programming** — `22-dp1`, `23-dp2` — ✅ **done**
   - ✅ `22-dp1/4-1d-dp-patterns`
   - ✅ `22-dp1/5-2d-dp-patterns`
   - ✅ `23-dp2/2-string-dp`
   - ✅ `23-dp2/3-dp-optimization`
9. **Backtracking** — `26-divide-backtrack` — ✅ **done**
   - ✅ `5-backtracking`
   - ✅ `6-constraint-satisfaction`
10. **Topological Sort & Union-Find** — ✅ **done**
    - ✅ `20-graphs2/4-topological-sorting`
    - ✅ `24-adv-ds1/2-union-find`

**Phase 1 complete** — all 10 high-leverage pattern batches done (24 topics, 72
language files, all green via `./run_tests.sh`).

## Phase 2 — Remaining Tier 1

- ✅ `3-arrays/5-kadane-maximum-subarray` (reference example)
- ✅ `6-prefix-sum/3-difference-arrays`, `6-prefix-sum/4-application-examples`
- ✅ `9-linked-lists2/5-complex-manipulations`

**Phase 2 complete** — all remaining Tier 1 topics done. 43 topics total, 129
language files, all green. Only the judgment-call topics below remain (optional).
- ✅ `21-graphs3/2-shortest-path-dijkstra`
- ✅ `21-graphs3/3-bellman-ford-algorithm`
- ✅ `21-graphs3/4-minimum-spanning-trees`
- ✅ `21-graphs3/5-strongly-connected-components`
- ✅ `21-graphs3/6-bipartite-check`
- ✅ `24-adv-ds1/3-segment-trees`, `24-adv-ds1/4-fenwick-trees`
- ✅ `25-adv-ds2/2-bit-manipulation`
- ✅ `25-adv-ds2/4-interval-algorithms`, `25-adv-ds2/5-sweep-line-algorithms`
- ✅ `26-divide-backtrack/2-divide-and-conquer`, `26-divide-backtrack/4-classic-problems`
- ✅ `15-trees1/3-tree-traversals`, `15-trees1/4-recursive-algorithms`
- ✅ `17-trees3/2-trie-structure`, `17-trees3/3-tree-serialization`

## Judgment calls — decided: kept as Tier 2 reference

These are named *algorithms* more than transferable *patterns*, so the pattern-first
Tier 1 recipe adds little. **Decision: left as Tier 2 reference** (reference code,
no Explained walkthrough). Revisit individually if a specific one proves worth it.

- ◻️ `13-sorting/7-insertion-sort`, `8-quick-sort`, `9-radix-sort`,
  `10-heap-sort`, `11-bucket-sort` (and `2-basic-sorts`, `3-efficient-sorting`)
- ◻️ `13-sorting/12-topological-sort` (pattern already has a canonical home at `20-graphs2/4`)
- ◻️ `14-searching/6-interpolation`, `7-exponential`, `8-ternary` search
  (the core Binary Search pattern is covered at `14-searching/3`)
- ◻️ `16-trees2/3-avl-tree`, `5-balancing-and-rotations`

## Tier 2 — reference, no action

All `*/1-intro` topics, plus concept/structure/operation surveys, e.g.:
`1-programming/*`, `2-complexity/*`, `3-arrays/{1,2,3,4}`, `4-strings/*`,
`7-matrices/{1,2,3}`, `8-linked-lists1/2`, `9-linked-lists2/{2,3}`,
`10-stacks-queues1/*`, `12-hash/{1..5}`, `15-trees1/2`, `16-trees2/{1,2}`,
`18-heaps/{1,2,3,4}`, `19-graphs1/{1,2,3}`, `27-system-ai/*`. These teach concepts,
not a transferable pattern, so the Tier 1 recipe is intentionally not applied.
## Phase 3 — AI systems structures (folded into `27-system-ai`)
Python only (stdlib). Java/C++ ports are optional. Run `./run_tests.sh 27-system-ai`.
- ✅ `8-bloom-filter`, `9-ivf-index`, `10-product-quantization`
- ✅ `11-hnsw`, `12-count-min-sketch`, `13-hyperloglog`, `14-minhash-lsh`
- ✅ `15-kd-tree`, `16-hybrid-retrieval-rrf`
- ✅ `17-token-bucket`, `18-consistent-hashing`, `19-dynamic-batching`
- ◻ LRU cache already exists in `3-caching-strategies` (Tier 2), so it was not duplicated.
- ⬜ Optional: quadtree/geohash, Java/C++ ports, applied multimodal pipeline example.
## Phase 4 — Problem first, then tools
Rule: [`TEACHING_TEMPLATE.md`](./TEACHING_TEMPLATE.md#problem-first-then-tools).
Each Tier 1 topic has a `SCENARIO:` docstring field, a measured `scenario_demo()` in `main.py`,
and a `## A real-world problem` section in `main.md` whose numbers come from that
demo. Check coverage with `grep -rL "^SCENARIO:" --include=main.py $(grep -rl "^PATTERN:" --include=main.py .)`.
- ✅ All 55 Tier 1 topics converted (pilot of 5, then 43 algorithm topics, then the 12
  systems topics in `27-system-ai/8-19`).
- ✅ Removed 13 redundant or non-DSA topics (duplicate topological sort, selection sort, jump and
  fibonacci search, red-black tree, two deque variants, master theorem, three interview-prep
  topics, and the AI-math and ML-algorithm stubs). They remain in git history: see commit
  `5cfa3a6`, where they were moved to `archive/`, and restore one with
  `git checkout 5cfa3a6 -- archive/<path>`.
- ✅ All 28 chapter intros open with a real problem, objective, key results, and a path through the
  chapter (older definitions kept under `## Reference`).
- ✅ All 71 Tier 2 reference topics open with `## Where you meet this`. Fifteen files were
  written or rewritten: 13 code-only topics gained a `main.md`, and the two mismatched
  hashing write-ups (`12-hash/4`, `12-hash/5`) were replaced.
- ✅ Fixes found on the way: the linked-list queue reported the wrong size after the first
  push, and quicksort had a duplicate `quickSort2`.
- ⬜ Optional: promote individual Tier 2 topics to Tier 1 (for example insertion sort or
  array queues, where a measured demo is easy), quadtree/geohash, Java/C++ ports of the
  systems topics, and a study plan.
- ⬜ Java/C++ ports do not carry `scenario_demo()` by design.
