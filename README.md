# Zero to Hero Data Structures and Algorithms

Welcome to your ultimate resource to systematically master **Data Structures and Algorithms (DSA)** — thoughtfully crafted to guide learners from programming fundamentals to advanced system design and AI applications.

---

## The Big Idea: Learn Patterns, Not 3,000 Problems

You don't beat DSA interviews by grinding thousands of problems. You beat them by
learning a small set of **patterns** and the **signals** that tell you which one to
reach for. Learn a pattern once; recognize it in every disguise.

- **[PATTERNS.md](./PATTERNS.md)** — the master catalog of ~18 patterns, each with
  its trigger signals, plus a **Signal → Pattern** decision table. **Start here.**
- Worked example: **[Kadane's Maximum Subarray](./3-arrays/5-kadane-maximum-subarray)**
  shows the full teaching recipe end to end.

### How topics are written

Each topic is one of two tiers (see [TEACHING_TEMPLATE.md](./TEACHING_TEMPLATE.md)):

- **Tier 1 — Explained:** single-insight pattern problems, taught problem first. Each starts
  from a real system and problem, shows the obvious approach with its cost measured in code,
  and then introduces the pattern as the fix. `main.py` carries the walkthrough (real-world scenario,
  pattern, when-to-use, key idea, why-commented code, runnable asserts and a measured demo).
  Java/C++ are lean ports with the same tests. Run `python main.py` to self-check.
- **Tier 2 — Reference:** intros and concept surveys. Clear, correct reference code.

Verify all Tier 1 topics at once with [`run_tests.sh`](./run_tests.sh). The
conversion backlog lives in [`ROLLOUT.md`](./ROLLOUT.md).

The two axes work together: **chapters** give you a learning *progression* (topic by
topic), while **PATTERNS.md** gives you the *pattern* lens for interviews.

---

## Why This Roadmap?

Whether you are a beginner, a working professional aiming to sharpen your coding interview skills, or an enthusiast wanting to deepen your understanding, this roadmap:

- **Covers Everything:** From basic programming concepts and complexity analysis to the data structures behind vector search, RAG pipelines, and distributed systems.
- **Step-by-Step Topics:** Organized chapters and topics allow you to learn progressively and build confidence.
- **Balanced Approach:** Combines theory, practical coding problems, system design, and interview preparation.
- **Flexible for All Learners:** Ideal for self-paced study, structured courses, or group learning.

---

## What You Will Learn

- Essential programming concepts and control structures  
- Complexity analysis and Big-O notation  
- Core data structures: arrays, strings, linked lists, trees, graphs, heaps, and more  
- Advanced data structures including segment trees, tries, union-find, bit manipulation  
- Systematic problem-solving techniques: divide & conquer, backtracking, dynamic programming  
- Fundamentals of system design, caching, and databases  
- The data structures behind vector search and RAG: Bloom filters, IVF, product quantization, HNSW, sketches, MinHash/LSH, hybrid retrieval, rate limiting, and consistent hashing  
- Interview preparation: how to approach and communicate a problem

---

## Chapter Summaries
Each chapter opens with a real problem, an objective, and key results you can check. Click through for the details.
### 1. Programming Essentials
Read and write small programs with variables, control flow, functions, and recursion, and predict how their running time grows. [Chapter intro](1-programming/1-intro/main.md)
### 2. Complexity Analysis
Describe how a piece of code scales with its input, and compare two approaches without running them. [Chapter intro](2-complexity/1-intro/main.md)
### 3. Arrays
Use arrays confidently (index, traverse, modify in place) and recognize when one pass with a running value replaces nested loops. [Chapter intro](3-arrays/1-intro/main.md)
### 4. Strings
Work with strings efficiently: know what is immutable, how substring search works, and how to build strings without repeated copying. [Chapter intro](4-strings/1-intro/main.md)
### 5. Two Pointers and Sliding Windows
Replace nested loops over arrays and strings with pointers that only move forward. [Chapter intro](5-two-pointers/1-intro/main.md)
### 6. Prefix Sums and Difference Arrays
Answer range questions and apply range updates with one pass of preparation instead of one pass per question. [Chapter intro](6-prefix-sum/1-intro/main.md)
### 7. Matrices
Traverse, search, rotate, and transform 2D arrays, and spot when a matrix problem is a 1D, graph, or DP problem in disguise. [Chapter intro](7-matrices/1-intro/main.md)
### 8. Linked Lists I
Build, traverse, and reverse singly linked lists, and use pointer speed to answer structural questions in one pass. [Chapter intro](8-linked-lists1/1-intro/main.md)
### 9. Linked Lists II
Manipulate doubly linked and circular lists safely, and detect corruption without extra memory. [Chapter intro](9-linked-lists2/1-intro/main.md)
### 10. Stacks and Queues I
Implement and use stacks and queues on arrays and linked lists, and evaluate expressions with them. [Chapter intro](10-stacks-queues1/1-intro/main.md)
### 11. Stacks and Queues II: Monotonic Structures
Use monotonic stacks and deques to answer next-greater and window-extreme questions in one pass. [Chapter intro](11-stacks-queues2/1-intro/main.md)
### 12. Hashing
Use hash maps and sets for constant-time average lookups, and understand what can go wrong with collisions and weak hash functions. [Chapter intro](12-hash/1-intro/main.md)
### 13. Sorting
Choose and implement a sorting algorithm that fits the data and the constraints. [Chapter intro](13-sorting/1-intro/main.md)
### 14. Searching
Search data in the cheapest way its structure allows, and recognize when the thing you are searching is an answer and not an array. [Chapter intro](14-searching/1-intro/main.md)
### 15. Trees I
Represent hierarchies as binary trees and process them with the right traversal and a recursive combine step. [Chapter intro](15-trees1/1-intro/main.md)
### 16. Trees II: Balanced Search Trees
Explain why balance matters, and keep a search tree balanced with rotations. [Chapter intro](16-trees2/1-intro/main.md)
### 17. Trees III: Tries and Serialization
Use tries for prefix queries, and save and restore trees without losing their shape. [Chapter intro](17-trees3/1-intro/main.md)
### 18. Heaps and Priority Queues
Keep the best k items of a stream and schedule work by priority. [Chapter intro](18-heaps/1-intro/main.md)
### 19. Graphs I: Representation and Traversal
Model relationships as graphs and traverse them with DFS and BFS. [Chapter intro](19-graphs1/1-intro/main.md)
### 20. Graphs II: Components, Cycles, Ordering
Order tasks with dependencies, and find structure (components and cycles) in a graph. [Chapter intro](20-graphs2/1-intro/main.md)
### 21. Graphs III: Weighted Graphs
Pick the right weighted-graph algorithm for the question: Dijkstra, Bellman-Ford, minimum spanning tree, strongly connected components, or bipartite check. [Chapter intro](21-graphs3/1-intro/main.md)
### 22. Dynamic Programming I
Turn an exponential recursion into a polynomial table by spotting overlapping subproblems. [Chapter intro](22-dp1/1-intro/main.md)
### 23. Dynamic Programming II
Solve string DP problems, and shrink DP memory when each row depends only on the previous one. [Chapter intro](23-dp2/1-intro/main.md)
### 24. Advanced Data Structures I
Use union-find, segment trees, and Fenwick trees for connectivity and for range queries on data that changes. [Chapter intro](24-adv-ds1/1-intro/main.md)
### 25. Advanced Data Structures II
Use bit tricks, interval merging, sweep lines, and monotonic stacks on interval and event problems. [Chapter intro](25-adv-ds2/1-intro/main.md)
### 26. Divide and Conquer, and Backtracking
Split a problem in halves, or prune a search tree as soon as a branch cannot succeed. [Chapter intro](26-divide-backtrack/1-intro/main.md)
### 27. Systems and AI
Recognize the data structures inside AI and distributed systems, and size them by their trade-offs. [Chapter intro](27-system-ai/1-intro/main.md)
### 28. Interview Preparation
Approach an unfamiliar problem calmly: clarify, recognize the pattern, state the complexity, code, and test. [Chapter intro](28-interview/1-intro/main.md)
---

## How to Use This Repository

1. **Explore by Chapters:** Each chapter contains detailed topics with explanations and example coding implementations.  
2. **Follow the Roadmap:** Start from the basics and gradually move to advanced topics for steady progress.  
3. **Practice Regularly:** Rebuild each topic from memory, state its time and space complexity, and note the signals that point to the pattern. A few problems per pattern, understood deeply, beat a high problem count.  
4. **Prepare for Interviews:** Use the interview chapter for strategy, then re-solve patterns from memory under a timer.  
5. **Tailored Plans:** We provide study plans optimized for both beginners and busy professionals.

---

## Who Is This For?

- Students preparing for computer science exams or competitive programming  
- Job seekers targeting technical interviews at top tech companies  
- Working professionals and executives who want to upgrade coding and algorithm skills  
- Educators and mentors seeking a structured teaching aid  

---

## Contribution

Enhance this roadmap by submitting pull requests with:

- Additional explanations or alternative approaches  
- New practice problems and solutions  
- Updated system design or AI content  
- Translation and accessibility improvements  

We welcome contributions from learners and experts alike!

---

## Resources & Community

- Links to curated problem sets and tutorials  
- Recommended books, courses, and YouTube channels  
- Active study groups and discussion forums  

---

## Get Started

Dive into Chapter 1 and embark on your data structures and algorithms mastery journey today!

---

**Unlock your coding potential — structured, comprehensive, and community-driven!**

---

*Star this repository to stay updated and share with fellow learners.*

---

### Contact & Support

For questions, suggestions, or feedback, please [open an issue](https://github.com/yourusername/yourrepo/issues) or reach out via email: your.email@example.com

---

Happy Learning! 🚀
