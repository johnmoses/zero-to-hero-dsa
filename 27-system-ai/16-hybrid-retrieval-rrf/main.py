"""
Hybrid Retrieval with Reciprocal Rank Fusion — rebuild-it-cold walkthrough.
Goal: learn the PATTERN well enough to recognize it in disguise, not memorize lines.

PATTERN:     Rank fusion — merge several ranked lists into one using only RANKS, not scores.
WHEN TO USE: you combine retrievers whose scores are not comparable. Signal words: "hybrid
             search" (keyword/BM25 plus vector), "multi-index retrieval", "text plus image
             search", "merge results from several shards or rerankers". BM25 scores and
             cosine similarities live on different scales, so adding them is meaningless.

PROBLEM:     Given several ranked lists of document ids, produce one fused ranking.
               keyword: [d1, d2, d3]      vector: [d3, d1, d4]
               fused  : [d1, d3, d2, d4]  (d1 and d3 appear in both lists)

KEY IDEA:    Each list gives a document 1 / (k + rank) points (rank starts at 1; k = 60 is the
             common default). Add the points across lists and sort.
             - A document ranked well in several lists beats one ranked #1 in only one.
             - k damps the advantage of the very top ranks, so a single list cannot dominate.
             - Ranks are comparable across retrievers even when scores are not.
             Related k-way merge: when lists ARE comparable (all sorted by the same score),
             a heap merges k sorted lists in O(N log k) by always popping the smallest head.

TRADE-OFFS:  Ignores score magnitude, so a very confident match gets no extra credit.
             Cost is O(total list length) plus a sort. k is a tunable constant, not magic.
"""
import heapq


def reciprocal_rank_fusion(rankings, k=60, top_n=None):
    scores = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (k + rank)
    # Ties are broken by doc id so the output is deterministic.
    fused = sorted(scores, key=lambda d: (-scores[d], d))
    return fused[:top_n] if top_n else fused


def merge_sorted_lists(lists):
    # Heap holds the current head of each list: (value, which_list, index_in_list).
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    merged = []
    while heap:
        value, i, j = heapq.heappop(heap)
        merged.append(value)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return merged


if __name__ == "__main__":
    # Worked example from the docstring.
    keyword = ["d1", "d2", "d3"]
    vector = ["d3", "d1", "d4"]
    assert reciprocal_rank_fusion([keyword, vector]) == ["d1", "d3", "d2", "d4"]

    # Agreement beats a single #1: d9 is first in one list but absent from the others.
    lists = [["d9", "a", "b"], ["a", "b", "c"], ["b", "a", "c"]]
    assert reciprocal_rank_fusion(lists)[:2] == ["a", "b"]

    # One list is unchanged; empty input is empty; top_n truncates.
    assert reciprocal_rank_fusion([["x", "y"]]) == ["x", "y"]
    assert reciprocal_rank_fusion([]) == []
    assert reciprocal_rank_fusion([keyword, vector], top_n=2) == ["d1", "d3"]

    # Scores are never needed, so mixed scales are fine. The inputs are just ordered ids.

    # k-way merge of already sorted lists (same scoring scale, so values compare directly).
    assert merge_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert merge_sorted_lists([[], [7], []]) == [7]
    assert merge_sorted_lists([]) == []

    print("Hybrid Retrieval (RRF): all asserts passed")
