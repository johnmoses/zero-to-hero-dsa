# Stack on an Array
`TIER: 2` · Reference
## Where you meet this
A stack backed by an array pushes and pops at the end in constant time. This is how many runtimes keep function calls: the newest call is on top.
**Why it matters:** The end of an array is the cheap end to work at.
**Next:** [Queue on an array](../6-array-queues).
## What the code shows
`Stack` keeps values in a Python list. `push` and `pop` work at the end, `peek` reads the top, and `isEmpty`, `getSize`, and `clear` complete the interface. Each is O(1).
## Key points
- Push and pop at the end of a list are O(1) on average.
- A stack never needs to look anywhere but the top.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
