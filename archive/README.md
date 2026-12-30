# Archive
Topics moved out of the main curriculum. Nothing here is deleted; the original chapter
and topic paths are kept, and git history follows the files.
A topic is archived when it is redundant with another topic, rarely used in practice, or
not about data structures and algorithms. The main curriculum is problem-first (see
[`../TEACHING_TEMPLATE.md`](../TEACHING_TEMPLATE.md)).
| Archived topic | Reason |
|---|---|
| `13-sorting/12-topological-sort` | Duplicate of `20-graphs2/4-topological-sorting` |
| `13-sorting/6-selection-sort` | Teaching contrast only; insertion sort covers it |
| `14-searching/5-jump-search`, `9-fibonacci-search` | Niche variants; binary search covers the idea |
| `16-trees2/4-red-black-tree` | Rotation mechanics without an application; AVL covers the idea |
| `10-stacks-queues1/7-deque-stacks`, `8-deque-queues` | Redundant with the deque topic and the array/linked-list versions |
| `26-divide-backtrack/3-master-theorem` | Theory only; repeats merge sort |
| `28-interview/3-timed-coding-challenges`, `4-mock-interviews`, `5-resume-behavioral-prep` | Generic prose, not about algorithms |
| `27-system-ai/5-ai-math-fundamentals`, `6-core-ml-algorithms` | Little code, no tie to the data-structure content |
To restore a topic, `git mv archive/<path> <path>`.
