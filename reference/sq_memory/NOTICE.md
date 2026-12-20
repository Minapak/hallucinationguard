# swiftquantum_common.memory — attribution

This copy is trimmed (2026-12-21): the memory bank and its recall, extraction and profile code are
not in this directory. The credits below describe the full module and are kept whole.

Independent Python implementation. Ideas and data shapes come from:

- **Hindsight** — Copyright (c) 2025 Vectorize AI, Inc., MIT License.
  https://github.com/vectorize-io/hindsight — memory banks, the retain / recall /
  reflect operations, fact kinds (world / experience / observation), recall that
  fuses keyword, semantic, entity-graph and temporal arms with reciprocal rank
  fusion, bounded recency and proof-count boosts, and observations consolidated
  from supporting facts. No Hindsight code is included.
- **supermemory** — Copyright (c) 2025 supermemory, MIT License (published
  schemas). https://github.com/supermemoryai/supermemory — the memory version
  chain (version / isLatest / parent), relations updates / extends / derives,
  static vs dynamic profile with buckets, and time-based forgetting. The
  supermemory engine itself is not open source and was not used.
- **LLM Wiki pattern** — Andrej Karpathy, gist 442a6bf555914893e9891c11519de94f:
  sources → maintained interlinked pages, ingest / query / lint, index and log.
  No code, prompts or formats from GPL-licensed implementations (e.g.
  nashsu/llm_wiki) were used.
- Reciprocal rank fusion: Cormack, Clarke & Büttcher, SIGIR 2009. Okapi BM25:
  Robertson & Zaragoza, 2009.

The MIT permission notice for the projects above:

> Permission is hereby granted, free of charge, to any person obtaining a copy of
> this software and associated documentation files (the "Software"), to deal in
> the Software without restriction, including without limitation the rights to
> use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
> the Software, and to permit persons to whom the Software is furnished to do so,
> subject to the following conditions: The above copyright notice and this
> permission notice shall be included in all copies or substantial portions of the
> Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
