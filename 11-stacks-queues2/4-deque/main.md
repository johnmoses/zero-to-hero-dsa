# Deque (Double-Ended Queue)
`TIER: 2` · Reference

## Where you meet this
A browser history, or a sliding-window algorithm that drops old items from the front while adding new ones at the back, needs a structure that works at both ends. A deque supports both ends in constant time.
**Why it matters:** A deque can act as a stack, a queue, or both.
**Next:** [Monotonic queues](../3-monotonic-queues).
## Introduction
Deque is a generalized queue allowing insertion and deletion at both ends with efficient operations.

## Details
Used for problems requiring flexible data addition/removal from both front and back, such as sliding window problems and palindromic checks.

Deque supports all queue operations plus their reverse counterparts.

## Examples
Deque used to manage sliding window maximum efficiently.

## Key Concepts
- Supports add/remove operations on both ends.  
- Can function as stack or queue.  
- Useful in many algorithmic problems.

## Summary
Deque is a versatile data structure combining properties of stacks and queues.
