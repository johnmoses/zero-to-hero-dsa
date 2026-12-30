# Hash Map Operations
`TIER: 2` · Reference
## Where you meet this
A shop counts how many of each item it sold today: `hash_map["apple"] += 2`. Insert, lookup, update, and delete by key take constant time on average, so the count stays fast however many different items there are.
**Why it matters:** A hash map answers "what is the value for this key?" without scanning.
**Next:** [Hash set usage](../5-hash-set-usage).
## What the code shows
`main.py` inserts two entries into a dictionary, reads one with `get(key, default)`, and updates it in place.
## Key points
- Insert, lookup, update, and delete by key are O(1) on average.
- `get(key, default)` avoids a `KeyError` for a missing key.
- Keys must be hashable (immutable): strings, numbers, and tuples work, lists do not.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
