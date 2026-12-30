# String Searching
`TIER: 2` · Reference

## Where you meet this
A log viewer finds every line that contains "timeout". `find` returns the position of the match, or -1 when there is none. Under the call, the search compares the pattern against each position in the text.
**Why it matters:** A simple search can re-compare the same characters many times on long inputs.
**Next:** [Advanced string algorithms](../../25-adv-ds2/3-advanced-string-algorithms) (KMP).
## Introduction
String searching involves finding occurrences of a substring within a larger string. It’s fundamental in text processing.

## Details
Basic methods include:

- **Naive search:** Check each position for a match.
- **Built-in functions:** Languages offer optimized search utilities.
- **Advanced algorithms:** KMP, Rabin-Karp, Boyer-Moore for efficiency.

Efficiency matters for large texts or numerous searches.

## Examples
Searching "world" in "Hello, world!" returns index 7.

## Key Concepts
- Searching can be direct or algorithmic.  
- Built-in methods are often sufficient and optimized.  
- Advanced algorithms improve worst-case performance.

## Summary
Understanding string searching enables efficient text analysis and data retrieval.
