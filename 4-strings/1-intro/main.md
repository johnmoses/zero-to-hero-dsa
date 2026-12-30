# Chapter 4: Strings
## Why this matters
A support team searches a gigabyte of logs for the word "timeout", and a catalog compares product titles. Strings are arrays of characters with a catch: in many languages they are immutable, so building one piece by piece can copy the whole string at every step.
## Objective
Work with strings efficiently: know what is immutable, how substring search works, and how to build strings without repeated copying.
## Key results
By the end of this chapter you can:
1. Explain mutable versus immutable (`4-mutable-vs-immutable`) and measure, with `timeit`, building a 100,000-character string with `+=` versus `''.join`.
2. Write a naive substring search from memory and state its worst-case time in terms of text length n and pattern length m.
3. Name the three later chapters where strings reappear as the main structure: sliding window (5), tries (17), and edit distance (23).
4. Slice, search (`find`, `in`), and `replace` a string, and for each say what it returns and whether the original string changes.
## Path through the chapter
- [String Basics](../2-string-basics) — Reference
- [String Searching](../3-string-searching) — Reference
- [Mutable vs Immutable Strings](../4-mutable-vs-immutable) — Reference
## Reference: Introduction to Strings

### Introduction
Strings are sequences of characters used to represent text in programming. They are one of the most common data types.

### Details
Strings are immutable in some languages (e.g., Java, Python), meaning they cannot be changed once created. Others (like C++) allow mutable strings.

Operations on strings include concatenation, slicing, searching, and formatting. Strings can store letters, digits, symbols, and whitespace.

### Examples
Example: "Hello, World!" is a string literal.

### Key Concepts
- Strings represent text data.  
- Can be mutable or immutable depending on language.  
- Support common operations like concatenation and slicing.

### Summary
Understanding strings and their behaviors is essential for text processing and manipulation in programming.
