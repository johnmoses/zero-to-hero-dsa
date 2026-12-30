# Expression Evaluation
`TIER: 2` · Reference

## Where you meet this
A calculator or a spreadsheet turns `3 4 + 2 *` into 14 by pushing numbers and applying each operator to the top two values. Postfix notation removes the need for parentheses.
**Why it matters:** A stack is the natural tool whenever the latest unfinished thing must be finished first.
**Next:** [Monotonic stacks](../../11-stacks-queues2/2-monotonic-stacks).
## Introduction
Expression evaluation involves using stacks to parse and compute arithmetic expressions, manage operator precedence, and convert between notations.

## Details
Stacks assist in implementing algorithms for infix to postfix conversion, postfix evaluation, and handling parentheses.

This technique is fundamental in compilers, calculators, and interpreters.

## Examples
Evaluating postfix expressions using a stack.

## Key Concepts
- Use stack to hold operators or operands.  
- Manage operator precedence and parentheses.  
- Evaluate expressions in single pass.

## Summary
Stack-based expression evaluation is a core algorithm in parsing and calculation tasks.
