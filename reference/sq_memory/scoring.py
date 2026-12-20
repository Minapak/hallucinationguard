"""Ranking arms and fusion.

Recall runs up to four arms and fuses them with reciprocal rank fusion
(RRF, Cormack et al. 2009), the same fusion hindsight uses:

* ``keyword``  — Okapi BM25 over the tokenised text
* ``semantic`` — cosine similarity, only when embeddings exist
* ``entity``   — overlap with the query's entities, plus one hop through
                 entities that co-occur with them (a small entity graph)
* ``temporal`` — facts inside a time window named in the query

The fused score is then multiplied by bounded boosts for recency and for
how many times a fact was confirmed (``proof_count``):
``boost = 1 + alpha * (signal - 0.5)``.

Trimmed copy (2026-12-21, see __init__): only what ``Wiki`` and the stores use
remains in this file; the text above describes the full module.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import Sequence


def bm25_scores(query_tokens: Sequence[str], docs: Sequence[Sequence[str]], k1: float = 1.2, b: float = 0.75) -> list[float]:
    n = len(docs)
    if n == 0 or not query_tokens:
        return [0.0] * n
    avgdl = sum(len(d) for d in docs) / n or 1.0
    df: Counter[str] = Counter()
    for d in docs:
        df.update(set(d))
    q = Counter(query_tokens)
    out = []
    for d in docs:
        tf = Counter(d)
        dl = len(d) or 1
        s = 0.0
        for t, qf in q.items():
            if t not in tf:
                continue
            idf = math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
            f = tf[t]
            s += qf * idf * f * (k1 + 1) / (f + k1 * (1 - b + b * dl / avgdl))
        out.append(s)
    return out


