# Chapter 7: Matrices
## Why this matters
An image, a game board, a spreadsheet, and a neural-network layer are all matrices. Rotating a 4,000 x 4,000 image by building a second copy needs 16 million extra cells. Rotating it in place needs none.
## Objective
Traverse, search, rotate, and transform 2D arrays, and spot when a matrix problem is a 1D, graph, or DP problem in disguise.
## Key results
By the end of this chapter you can:
1. Convert between (row, column) and a flat row-major index in both directions.
2. Search a matrix whose rows and columns are sorted in O(rows + columns) (`4-matrix-traversal-and-search`), and say why you can start at a corner.
3. Rotate a matrix 90 degrees in place in two ways (layer by layer, and transpose then reverse each row, both in `5-matrix-problems`) and explain why neither needs a second matrix.
4. Explain how the edit-distance table in `6-dp-and-linear-algebra-applications` is filled, one cell at a time.
## Path through the chapter
- [Matrix Basics](../2-matrix-basics) — Reference
- [Matrix Operations](../3-matrix-operations) — Reference
- [Matrix Traversal and Search](../4-matrix-traversal-and-search) — Reference
- [Matrix Problems](../5-matrix-problems) — Reference
- [Dynamic Programming and Linear Algebra Applications](../6-dp-and-linear-algebra-applications) — Reference
## Reference: Introduction to Matrices

### Introduction
Matrices or grids are two-dimensional arrays representing data arranged in rows and columns. They are foundational in mathematics, computer science, and engineering. Matrices allow for efficient storage and manipulation of data in a structured format.

### Details
Matrices support various operations such as addition, multiplication, and transposition. They are used in graphics, data representation, and solving systems of equations.

Understanding matrix structure and basic operations is fundamental for many algorithms.

### Representation

The cell a[0] [0] is the first element of the first row and first column. The value in the first square bracket represents the row number and the value inside the second square bracket represents the column number. (i.e, a[row] [column]).

The rows are horizontal while columns are vertical in orientation.

### Traversal

Matrix Traversal involves traversing elements in a matrix using different techniques (DFS, BFS, etc.).

Use this pattern for problems involving traversing 2D grids or matrices horizontally, vertically or diagonally.

### Examples
A 3x3 matrix:

[[1, 2, 3],  
 [4, 5, 6],  
 [7, 8, 9]]

### Key Concepts
- Rectangular grid of elements.  
- Indexed by row and column.  
- Support arithmetic and linear algebra operations.

### Summary
Mastering matrices enables effective handling of multidimensional data and problem solving in numerous applications.
