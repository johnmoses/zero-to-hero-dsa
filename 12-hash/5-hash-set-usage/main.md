# Hash Set Usage
`TIER: 2` · Reference
## Where you meet this
A signup form must reject a username that is already taken, and a newsletter tool must remove repeated email addresses. A set stores each value once, and adding, testing membership, and removing are constant time on average.
**Why it matters:** A set is a hash map with keys only, and it removes duplicates for free.
**Next:** [Common hashing patterns](../6-common-patterns).
## What the code shows
`main.py` adds values (including a duplicate), tests membership, removes with `remove` and `discard`, and combines two sets with union, intersection, and difference.
## Key points
- Adding a duplicate changes nothing.
- `remove` raises an error for a missing value, and `discard` does not.
- Union, intersection, and difference combine sets without nested loops.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
