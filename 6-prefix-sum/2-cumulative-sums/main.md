# Cumulative Sums
`TIER: 2` · Reference

## Where you meet this
A finance dashboard shows how many of the last 30 days had a positive balance. Keeping a running count answers "how many positive days up to day d" without recounting from the start each time.
**Why it matters:** A running total turns many repeated questions into one pass of preparation.
**Next:** [Difference arrays](../3-difference-arrays).
## Introduction
Cumulative sums extend the prefix sum concept to multiple kinds of cumulative computations.

## Details
Besides sums, cumulative products, counts, or other aggregates can be efficiently calculated similarly by preprocessing.

Cumulative sums help with frequent range queries.

## Examples
Cumulative count of positive numbers up to each index.

## Key Concepts
- Generalization of prefix sums.  
- Supports various aggregations.  
- Enables efficient range queries.

## Summary
Cumulative sums generalize prefix sums to multiple aggregations facilitating efficient range operations.
