# Prefix Sum Applications (Subarray Sum Equals K)

`TIER: 1` · **Pattern:** Prefix Sum + Hash Map · **Tags:** Array, Prefix Sum, Hash Table

## A real-world problem
A ledger lists **3,000 signed transaction amounts**. How many stretches of back-to-back transactions net to exactly zero? In our run there are **21917**.
**Obvious approach:** sum every possible stretch from its own start. That is **4,501,500 additions**.
**Why it breaks:** a stretch from i to j is just the running total at j minus the running total at i. Re-adding the middle repeats work that the running totals already hold.
**The tool:** keep a running total and a dictionary counting how often each total has appeared. A stretch ends here and nets to zero exactly when the same total appeared before. That is **3,000 steps**.
**Same idea elsewhere:** counting windows of requests that hit an exact quota, finding balanced stretches of logins and logouts, any 'subarray equals K' question.
`python main.py` prints the measured numbers.
## Problem

Count contiguous subarrays of `nums` whose sum equals `k`.

```
nums=[1,1,1], k=2 -> 2        nums=[1,2,3], k=3 -> 2
```

## When to use this pattern

Count/find subarrays with an exact sum when values may be **negative** (so sliding
window won't work). Signal words: "number of subarrays summing to k", "contiguous
sum equals", "count ranges with sum = target".

## Key idea

A subarray ending here sums to `k` when some earlier prefix equalled `running - k`.
Keep a map of prefix-sum counts, add `seen[running - k]` each step, seed `seen[0]=1`.
See [`../../PATTERNS.md`](../../PATTERNS.md).

## Solution

See [`main.py`](./main.py) (`python main.py`). `main.java` / `main.cpp` are lean
ports with the same tests.
