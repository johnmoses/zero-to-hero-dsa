# Meta Search
`TIER: 2` · Reference
## Where you meet this
A travel site sends one query to several airlines or services and merges their ranked results into one list. That is meta search.
**Why it matters:** Combining several ranked sources raises the question of how to merge them fairly.
**Next:** [Reciprocal rank fusion](../../27-system-ai/16-hybrid-retrieval-rrf).
## What the code shows
`meta_search` sends the query to each source through `query_engine` (a placeholder that simulates Google, Bing, and Yahoo), then `aggregate_results` and `rank_results` merge and order the answers.
## Key points
- The source calls are independent, so they can run in parallel.
- The merge step is where ranking rules matter.
## Code
Run [`main.py`](./main.py) to see it work:
```sh
python main.py
```
