# Teaching Template

How topics in this repo are written. The goal is **pattern transfer**: instead of
grinding 3,000+ problems, a learner meets a pattern once, learns to *recognize its
trigger signals*, and can then unlock any problem that uses it.

The test for every topic: can the learner **rebuild it cold** afterwards, and
**recognize the pattern** the next time they see it in a different disguise?

---

## Problem first, then tools
Every Tier 1 topic starts from a real system, not from the technique. Show the real
thing before the tools that build or repair it.
1. **The real problem:** a real system and problem with a concrete scale (for example "1,000,000 sorted order
   ids" or "50,000 requests this hour").
2. **The obvious approach, measured:** a short runnable naive version. The cost is counted in
   code (comparisons, additions, paths), never just claimed.
3. **Why it breaks:** name the wasted work in one or two sentences.
4. **The tool:** the pattern, introduced as the fix for that specific waste.
5. **Rebuild it cold, then vary it:** the usual walkthrough, plus one variation on a
   different real system.
Implementation:
- `main.py` docstring gets a `SCENARIO:` field before `PATTERN:`, and the file gets a
  `scenario_demo()` that asserts the naive and pattern answers match and that the naive cost
  is much larger. It prints the measured numbers when run.
- `main.md` gets a `## A real-world problem` section before `## Problem`, using
  the numbers that `main.py` prints.
- Java/C++ ports stay lean and do not carry the demo.
- Scenarios use synthetic data and must be realistic. Do not invent figures. If a number is
  a bound (for example "at most 2n"), say it is a bound.
---
## Chapter intros: real problem, objective, key results
Every chapter's `1-intro/main.md` opens with the same four blocks, then keeps the older
definitions below them as reference.
1. **Why this matters:** one real system for the whole chapter, with numbers that the chapter's own
   topic demos print. Do not cite a number that no demo measures.
2. **Objective:** one sentence on what the learner can do afterwards.
3. **Key results:** three or four things the learner can check themselves. Each names a real
   function or topic in the chapter: rebuild a function from a blank file, explain a measured
   gap, choose between named alternatives, or state a complexity.
4. **Path through the chapter:** the topic list, with Tier 1 topics marked.
   `Check yourself: ./run_tests.sh <chapter>` appears when the chapter has Tier 1 topics.
Old intro text moves under `## Reference: <old title>` with its headings demoted one level.
---
## Two tiers

Not every topic deserves the full treatment. Decide with one question:

> Can you state a single reusable *pattern* (or *key idea*) that collapses this problem?

- **Yes → Tier 1 ("Explained").** Single-insight algorithmic problems: Kadane's,
  binary search, two-pointer, fast/slow pointers, monotonic stack, quickselect,
  most DP problems, etc.
- **No → Tier 2 ("Reference").** Intros, type surveys, and "operations" topics that
  are just enumerations. Keep these as plain, correct reference code. No need to
  retrofit the recipe onto them. Each Tier 2 `main.md` still opens with a short
  `## Where you meet this` section: one real scenario, why it matters, and the next
  topic to read. It needs no measured demo, and any number in it must be plain arithmetic
  or a figure that a Tier 1 demo measures.

Roughly 55 of the ~170 topics are Tier 1.

---

## Single source of truth (Option 1)

The explanation lives **only** in Python's `main.py` docstring.

- `main.py` — full explanation (docstring) + `solution()` + annotated `assert` tests.
- `main.java` / `main.cpp` — a one-line pointer to `main.py`, then the ported
  `solution` + the same test cases as asserts. **No re-teaching the prose.**
- `main.md` — for Tier 1 topics, a stub that points at `main.py`. (Tier 2 keeps its
  `main.md` as the reading surface.)

Why: the prose is written once. A bug fix or wording change touches one file. The
asserts in each language independently catch breakage, so the ports stay honest.

---

## Naming: teaching-first, not autograder-first

This is a learning repo, so names should teach. Use **descriptive** function and
variable names, consistent with the existing code (`binary_search(arr, target)`,
`max_subarray_sum(nums)`, `max_val`). Avoid the online-judge autograder style
(`class Solution`, `solution(A)`, single-letter args) — those are named for a
grader, not a reader.

> **career-prep / leetcode repos:** match the platform harness (`solution(A)`,
> `class Solution`, camelCase method) so submissions drop straight in.
> **zero-to-hero-dsa:** descriptive, teaching-first names (`max_subarray_sum(nums)`).

## Where the prose lives (locality beats centralization)

Keep per-step "why" comments **inline in `main.py`**, right next to the code they
explain — that locality is what makes the walkthrough click, and it's why we do
*not* move inline comments out to `main.md`. Split explanation by altitude:

- **Inline in `main.py`:** the per-step "why" (guards, traps, the one key line).
- **Top docstring in `main.py`:** PATTERN / WHEN TO USE / KEY IDEA / ANALOGY.
- **`main.md`:** *problem framing* only — title, tags, worded
  examples, constraints, when-to-use — then a pointer to `main.py` for the solution.

## One canonical home per recurring pattern

Some patterns show up in more than one chapter (monotonic stack in both
`11-stacks-queues2` and `25-adv-ds2`; fast/slow pointers in both linked-list
chapters). Pick **one** topic as the canonical "Explained" home for that pattern —
write the full walkthrough there once. The other topics get a short pointer back to
it (and keep their own asserts). This matches the single-source-of-truth principle:
the pattern's intuition is written in exactly one place.

## Make the tier greppable

Every `main.md` starts with a `TIER:` field (`TIER: 1` or `TIER: 2`), the same way
Tier 1 `main.py` files carry `PATTERN:`. This makes the backlog in `ROLLOUT.md`
regenerable and lets you see at a glance which topics have the full treatment:

```sh
grep -rl "^.*TIER: 1" --include=main.md .
```

## The lean recipe (Tier 1 `main.py`)

```python
"""
<TOPIC> — rebuild-it-cold walkthrough.

PATTERN:     the reusable technique this problem teaches
WHEN TO USE: the signals in a problem statement that should trigger this pattern
PROBLEM:     one sentence + 2-3 input->output examples (include one edge case)
KEY IDEA:    the single insight that makes it click (the known->unknown bridge)
ANALOGY:     one line, only if it genuinely helps (optional)
"""


def solution(...):
    # why-comments at the 2-3 non-obvious steps only — not every line.
    ...


if __name__ == "__main__":
    assert solution(...) == ...   # one annotated case per edge
    print("<TOPIC>: all asserts passed")
```

Rules of thumb:
- Comments explain **why**, never restate **what** the code obviously does.
- Every `assert` is annotated with the case it covers (normal, edge, empty, dup, huge).
- End with a `print("<TOPIC>: all asserts passed")` so `python main.py` is a green/red signal.
- `PATTERN:` must be greppable and consistent — it feeds `PATTERNS.md`.

---

## The lean ports (Tier 1 `main.java` / `main.cpp`)

```java
// <TOPIC> — see main.py for the full explanation and the PATTERN this teaches.
```

Then the ported `solution` and the same cases as asserts/assertions. Keep it minimal.

---

## Keeping `PATTERNS.md` in sync

`PATTERNS.md` maps each master pattern to the topics that teach it. Because every
Tier 1 file carries a `PATTERN:` field, the index can be regenerated by grepping:

```sh
grep -rn "^PATTERN:" --include=main.py .
```
