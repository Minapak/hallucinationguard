# HallucinationGuard

**An open benchmark for measuring what LLMs get wrong about quantum computing.**

1,680 verified fields. 7 locales. Every claim traced upstream to primary literature — original papers with DOIs, NIST standards, canonical texts (Nielsen & Chuang, Preskill's lecture notes, Mermin). Running in production today in a live quantum-education app: on the web tutor it gates AI-generated explanations (a failed check swaps in a safe fallback); in the iOS app it scores them and shows a verification badge, and only the on-device path substitutes knowledge-base text at low confidence.

When a language model explains quantum mechanics to a learner — who is checking the physics?

## The problem

The metrics everyone uses are part of the problem. Bag-of-words metrics cannot separate topic overlap from semantic agreement — an answer about the right topic with the wrong physics still scores high. Word-embedding mean-pooling inherits the same compositional blindness:

> "Measurement collapses the state."
> "Measurement **never** collapses the state."

Nearly identical, to an embedding. This is a documented failure class, not an anecdote: learned similarity metrics (BERTScore, BLEURT) rate a sentence and its negation as highly similar (Anschütz et al., INLG 2023), masked LMs complete negated and non-negated cloze prompts the same way (Ettinger, TACL 2020; Kassner & Schütze, ACL 2020), and lexical-overlap metrics are the weakest family in factual-consistency meta-evaluation (Honovich et al., TRUE, NAACL 2022). Try it yourself:

```bash
python3 demo/metric_blindness_demo.py
```

HallucinationGuard is the benchmark built around that finding. It is not a research prototype: it runs in production today in a live quantum-education app — as a gate on the web tutor (failed checks are replaced by a safe fallback) and as a displayed verification badge on the iOS app's cloud tutor path (it labels, it does not block there).

## What is in this repository (today)

This is the public skeleton — the project is being extracted from a commercial production pipeline into a standalone public artifact. Already here:

| Path | Contents |
|---|---|
| [`fixtures/samples/hg120_sample_20.json`](fixtures/samples/hg120_sample_20.json) | 20 of 120 benchmark items — all 16 categories, 3 of 4 ground-truth classes, 7 locales per item (280 multilingual fields in the sample), forbidden-claim misconception patterns localized to all 7 locales (schema v3.1) |
| [`fixtures/kb-examples/`](fixtures/kb-examples/) | 25 verified knowledge-base concepts (12 original; 13 added since 2026-12-20 from the production KB after a source cross-check, see [docs/KB-SOURCE-LOG.md](docs/KB-SOURCE-LOG.md)) — each with certainty grade, source citation (DOIs; one timebound entry cites a book, an arXiv paper and a press release), and verifier record. Korean terminology is aligned with the Korean Physical Society (KPS) 2020 glossary; time-sensitive status claims are explicitly date-qualified |
| [`reference/score_v0.py`](reference/score_v0.py) | The production baseline scorer (tokenizer V0.1 with CJK character bigrams, one-sided overlap, threshold 0.30, four-tier classification, locale-aware forbidden-claim gate, attribution flag) — zero dependencies, stdlib only |
| [`reference/dimensions_v1.py`](reference/dimensions_v1.py) | Separate-dimension report: correctness · attribution · citation integrity · exposition depth — zero dependencies; M2 NLI/judge backend slots in behind `computed_flags()` |
| [`harness/nli_v1.py`](harness/nli_v1.py) | **M2 NLI backend (working, measured)**: multilingual entailment checker run beside the V0 baseline — the lexical-vs-entailment gap as published numbers ([docs/NLI-GAP-2026-07-27.md](docs/NLI-GAP-2026-07-27.md)); optional deps in [`harness/requirements.txt`](harness/requirements.txt), core stays zero-dep |
| [`fixtures/samples/hgx_provenance_6.json`](fixtures/samples/hgx_provenance_6.json) | 6 synthetic adversarial extension items (schema v3.2, 7 locales): uncited near-verbatim, hallucinated citation, depth inversion + control — not part of HG120 |
| [`fixtures/samples/hgm_misconceptions_3.json`](fixtures/samples/hgm_misconceptions_3.json) | 3 synthetic misconception items (schema v3.1, 7 locales): the spinning-coin picture, "simply both 0 and 1 at the same time", "already has a definite value we don't know" — authored wrong answers, not part of HG120 |
| [`reference/provenance_v1.py`](reference/provenance_v1.py) | **Provenance Ink** (v0.7.0): sentence-level ink states beside the unchanged tier — `verified` · `validated` · `disagree` (lexical yes, NLI no — the guard reports the disagreement instead of guessing) · `low` · `unanchored` (silence is a state) — plus a receipt (hashes, which checks ran, per-sentence anchors). Zero-dep; NLI judge injected |
| [`harness/semantic_entropy_v1.py`](harness/semantic_entropy_v1.py) | Discrete semantic entropy over bidirectional-entailment clusters (Farquhar et al., Nature 2024, CC BY 4.0 — full text in [`docs/literature/`](docs/literature/README.md)); a consistency dimension, judge injected |
| [`reference/kb_wiki.py`](reference/kb_wiki.py) | **KB concept wiki behind a verification gate** (v0.6.0): the KB concepts as interlinked pages (shared term and DOI pages). Proposed text is ingested only if it passes score_v0 (overlap ≥ 0.30, no forbidden claim), the citation check and, when the harness deps are installed, the NLI layer. Anything else goes to an unverified queue. `python3 -m reference.kb_wiki build\|lint\|query\|propose`. Zero-dep. See [docs/KB-WIKI.md](docs/KB-WIKI.md) |
| [`tests/test_properties.py`](tests/test_properties.py) · [`docs/INVARIANTS.md`](docs/INVARIANTS.md) | Property tests (one per fixed bug), 12 invariants with their argument, and 10 pinned counterexamples: expected invariants that are false (for example NFC against NFD text scores 0.0) |
| [`reference/sq_memory/`](reference/sq_memory/) | Shared SwiftQuantum memory module (same author), vendored and trimmed to what the wiki engine uses (the memory bank was removed on 2026-12-21). It has its own [NOTICE.md](reference/sq_memory/NOTICE.md) (Hindsight / supermemory schemas, both MIT; Karpathy's LLM-Wiki pattern; no GPL code). See also [`NOTICE`](NOTICE) |
| [`docs/LOGIC-XRAY-RESULTS-2026-12-10.md`](docs/LOGIC-XRAY-RESULTS-2026-12-10.md) | **Logic X-ray results** (v0.8.0): results only, from a closed-source logical-form layer, with per-cell JSON and a sha256 commitment of the module version. Method not included |
| [`demo/metric_blindness_demo.py`](demo/metric_blindness_demo.py) | Reproduces the benchmark's core finding on your terminal in ~5 seconds |
| [`tests/`](tests/) | Fixture schema + certainty gates, scorer unit tests, and a pinned per-locale regression matrix — tier or gate drift fails CI instead of passing silently (how to run: [docs/TEST_GUIDE.md](docs/TEST_GUIDE.md)) |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Repo layout, scorer data flow, and the four design invariants |
| [`docs/SCHEMA.md`](docs/SCHEMA.md) | One-page schema for benchmark items, KB entries, and the certainty taxonomy |
| [`docs/AUDIT-2026-07-19.md`](docs/AUDIT-2026-07-19.md) | Full audit trail of the 2026-07-19 hardening pass: 27 confirmed findings, fixes, and the primary sources behind each decision |
| [`CHANGELOG.md`](CHANGELOG.md) | Versioned change history (versions track `CITATION.cff`) |
| [`ROADMAP.md`](ROADMAP.md) | Four milestones to full release |

The full fixture set is 120 items × 14 multilingual fields (7 prompt locales + 7 model-answer locales) = **1,680 verified fields**. Full migration is Milestone 1 (see roadmap).

## Quickstart

No dependencies. Python 3.9+ (CI tests 3.9 and 3.14; note Python 3.9 reached end-of-life 2025-10-31 — the floor moves to 3.10 at the M2 packaging milestone).

```bash
git clone https://github.com/Minapak/hallucinationguard
cd hallucinationguard

# reproduce the metric-blindness finding
python3 demo/metric_blindness_demo.py

# score the sample benchmark with the production baseline
python3 reference/score_v0.py fixtures/samples/hg120_sample_20.json --locale en
```

## How the guard classifies

Every model answer lands in one of four outcomes (see [docs/SCHEMA.md](docs/SCHEMA.md)):

- 🟢 `verifiedKnowledgeBase` — served verbatim from the expert-verified KB (detected by string equality, not overlap)
- 🔵 `aiValidatedAgainstKB` — generated answer, one-sided token overlap with the KB entry ≥ 0.30
- 🟡 `aiWithLowConfidence` — KB entry exists, overlap below threshold → the answer is flagged and the verified KB answer is offered instead
- ⚪ `aiNoKBMatch` — no KB entry for the topic → passed through with an explicit caveat

In addition, each benchmark item carries `forbidden_claims`: known misconception patterns ("entanglement transmits information faster than light", "consciousness collapses the wave function") in **all 7 locales**. An answer that asserts one is never validated — it is demoted and the verified KB answer is served instead. The gate is direction-aware at zero dependency cost: NegEx-style negation cues (Chapman et al. 2001) keep a correct *denial* of a misconception from being flagged, and denial-framing cues ("the common overstatement that …") keep a *mention* inside a warning from counting as an assertion. Both are small curated heuristics with documented failure modes — see the limitations below.

### Baseline results, stated honestly

| Scope | Result |
|---|---|
| Full HG120 set (production, en) | **0.9083** (109/120) — 11 misses, of which 2 are adversarial semantic-inversion items constructed to defeat overlap scoring |
| Public 20-item sample — en, es, fr | 20/20 |
| Public 20-item sample — de | 19/20 (punctuation-attached tokens cost HG005) |
| Public 20-item sample — ko, ja, zh-Hans | 18/20 (ko: agglutinative eojeol mismatch; ja/zh: bigram-granularity boundary cases on HG004/HG005) |

Read the sample numbers with care, in both directions. None of the 11 full-set misses are in the public sample, so the sample alone cannot reproduce the 0.9083 figure or the adversarial failures — at least one genuinely failing item ships with the full set (Milestone 1). Conversely, the ja/zh numbers were *higher* before the 2026-07-19 audit (19/20) — and meaningless: whitespace tokenization had collapsed CJK text to ~1 pseudo-token, so those "agreements" rested on matching `=` and `+` symbols while the misconception gate silently never fired outside English. Honest 18/20 beats vacuous 19/20. The per-locale matrix is pinned in [`tests/test_scorer.py`](tests/test_scorer.py); any drift fails CI.

### Known limitations of the V0 baseline (and the upgrade path)

The V0 scorer is deliberately simple — its documented failures are the benchmark's central finding, not a bug list to hide:

- **Lexical overlap is the weakest metric family** for factual consistency (TRUE benchmark, NAACL 2022). It cannot see semantic inversion; two adversarial HG120 items defeat it by design.
- **The forbidden-claim gate is lexical.** Paraphrases under the 0.60 token-recall threshold escape it; a negation or framing cue anywhere in the decisive sentence suppresses it even when the cue belongs to a different clause. Rule-based negation detection is a floor, not a solution — NegEx itself reports 77.8% sensitivity / 84.5% PPV on clinical text.
- **Korean is scored on whole eojeol tokens** (no morphological analysis), which costs two sample agreements; MeCab-ko-style segmentation is the standard remedy but breaks the zero-dependency contract (Park et al., AACL 2020).
- **The NLI gap is now a measured number, not a promise**: [`harness/nli_v1.py`](harness/nli_v1.py) runs a multilingual NLI checker (mDeBERTa, sentence-by-sentence per SummaC) beside the V0 baseline. Headline: the collapses/never-collapses pair that bag-of-words cosine rates 0.87-similar scores **NLI contradiction 0.989**. Pattern-free, the NLI dimension catches 4–6 of the 7 misconception items per locale (things the V0 gate needs hand-written patterns for) — and misses 2 the pattern gate catches (complexity-class claims defeat a 279M NLI model), while false-alarming on 1–3 faithful formula-dense answers per locale. **Neither layer alone suffices; the union covers 7/7 in every locale.** And the dimension has been promoted to a **V2 gate** where measurement supports it: bidirectional contradiction confirmation + lexical-agreement scoping (only `aiWithLowConfidence` answers — every measured false alarm sat on a lexically-validated one) yields **0 false blocks on the full 16-item × 7-locale grid for {en, es, fr}**, which is exactly the gate's active scope; ko/ja/zh-Hans/de stay shadow (de HG005 false-blocks at symmetric 0.93 — above several true catches — so no threshold separates; per-segment rollout by measured quality). Full tables, granularity findings, the rule search, and version pins: [docs/NLI-GAP-2026-07-27.md](docs/NLI-GAP-2026-07-27.md). Remaining for M2: pip packaging and calibrated aggregation (SummaC-Conv-style) to widen the gate scope.

## Provenance Ink — one state per sentence, and a guard that says when it does not know (v0.7.0)

A whole-answer badge tells a learner *that* something is unconfirmed, not *which sentence*; and a guard that must pick green or red is itself making the confident guess that evaluation-by-accuracy rewards (Kalai et al. 2025; Nature 2026). `reference/provenance_v1.py` keeps the four-tier verdict exactly as it is and adds resolution and honesty beside it:

```bash
python3 reference/provenance_v1.py --kb "Measurement collapses the state onto one outcome. Interference is the resource." \
  --answer "Measurement never collapses the state onto one outcome. My cat likes windows."
#   ▓▓ validated  ovl 0.86 → kb[0]   Measurement never collapses the state onto one outcome.   ← lexical blindness, pinned
#      unanchored ovl 0.00 → (no anchor)  My cat likes windows.                                 ← silence is a state
```

With an entailment judge injected (`harness/nli_v1.NLIChecker.scores_batch`), the first sentence becomes `~~ disagree`: the anchor said yes, the meaning check said no, and the receipt records both scores instead of resolving them. Literature behind the two rules, with licences and vendored full texts where allowed: [`docs/literature/README.md`](docs/literature/README.md).

## Logic X-ray — results only (v0.8.0, closed-source, shadow)

*Status 2026-12-20: running in the product in shadow mode, server-side. It adds hint cards under a tutor answer and does not change the verdict. The method stays closed; see the end of the results doc.*

Overlap sees words. It cannot see that "**all** problems" stretches "**certain** problems", that "if correlated then entangled" reverses "if entangled then correlated", or that "may or may not be faster" cannot be wrong. Each of those is `aiValidatedAgainstKB` under the open V0 scorer. A closed-source layer by the same author, Logic X-ray (not yet deployed in the production app), catches them beside the unchanged verdict. This repository publishes its **results, not its method**.

On the public fixtures (203 item × locale cells) it marks **0** faithful answers as contradicting or overstating the source. It marks 32 sentences in low-confidence answers: 29 true and 3 false by hand label, with all three false marks listed in the results doc. Several of its checks are not yet measured on real output, so it stays shadow. Results, per-cell JSON and a sha256 commitment of the exact code version: [docs/LOGIC-XRAY-RESULTS-2026-12-10.md](docs/LOGIC-XRAY-RESULTS-2026-12-10.md).

## Certainty taxonomy

Every KB claim carries one of four grades, enforced by CI gates — never auto-promoted:

| Grade | Meaning | Gate |
|---|---|---|
| `established` | Verified against primary sources | must carry a meaningful `sourceRef` (DOI / citation with year) |
| `verify` | Error suspected or unverified — re-check the primary source | — |
| `open` | No academic consensus (e.g. interpretations of measurement) | — |
| `timebound` | True now, changes over time (hardware numbers, tooling landscapes) | must carry an explicit `asOfDate` (YYYY-MM-DD) instead of pretending to be timeless |

`null` means needs-review — visible, never hidden. CI additionally enforces translation-parity floors and es/fr orthography on every KB entry (see [docs/SCHEMA.md](docs/SCHEMA.md)).

## Provenance & transparency

HallucinationGuard was born inside a commercial product — a paid quantum-education app where it gates AI tutor output daily. This repository is the extraction of that benchmark into a public good under Apache-2.0, which means direct competitors of the author's own app can use it freely. That's the point: a hallucination benchmark only works if the people being measured trust it wasn't built to favor its author.

- Product where the benchmark runs today: https://swiftquantum.tech (App Store: "SwiftQuantum")
- Author: Eunmin Park — IEEE member, solo developer, Seoul
- Content freshness: last full verification pass 2026-07-10 — KO terms aligned with the KPS 2020 physics glossary (e.g. decoherence = 결깨짐, with common-usage 결어긋남 noted); 2024–26 QEC milestones (Google Willow below-threshold, IBM gross qLDPC) and PQC standardization status (HQC, FIPS 206, EO 14412) added as explicitly year/date-qualified sentences; institution-confirmed misconception corrections (IBM/Caltech) applied, including replacing the "tries every answer at once" framing with amplitude interference
- Hardening pass 2026-07-19: full audit (27 confirmed findings, all fixed) — CJK-aware tokenizer, localized misconception gate, four-tier classifier, translation backfill with parity gates, pinned regression matrix, SHA-pinned CI. Method, evidence, and primary sources: [docs/AUDIT-2026-07-19.md](docs/AUDIT-2026-07-19.md). Backfilled translations are faithful renderings of the verified EN text and remain pending native-speaker review (Milestone 3)
- Provenance/exposition dimensions 2026-07-27 (v0.3.0): attribution flag, dimension report layer, 6-item HGX adversarial extension with per-locale flag and tier pins in CI — see [CHANGELOG.md](CHANGELOG.md) and the dimensions section above

## Related work

HallucinationGuard is designed to complement, not duplicate, existing efforts:

- **Quantum-Audit** (arXiv:2602.10092, 2026) — a 2,700-question benchmark measuring whether models *know* quantum computing, with a Spanish/French subset. Measures model capability; HallucinationGuard verifies whether a *given generated explanation* is fabricated, and in production gates it (web) or labels it (iOS).
- **PhysicBench** (Li et al., 2025) — quantum-physics QA benchmarking inside RAG pipelines. Pipeline evaluation, not an installable output-verification harness.
- **SCIFACTCHECK** (arXiv:2606.21359, 2026) — general-science hallucination across five domains (unverifiability / overclaim / attribution). Not quantum-specific, not multilingual.
- **Med-HALT** (Pal et al., 2023) — precedent for a domain-specific hallucination benchmark (medicine).

**What is distinct here:** an installable (`pip install hallucinationguard-bench`), Apache-2.0 verification tool for quantum-education LLM output — 7 languages (EN, KO, JA, ZH-Hans, DE, FR, ES), every claim traced to primary literature, results published on Metriq. Existing work asks *"how much does this model know?"*; this asks *"is this particular sentence something a learner can trust?"*

### 2026 evidence that checking, not generating, is the bottleneck

Two independent 2026 sources make the case this benchmark is built on:

- **First Proof, second batch** ([Abouzaid, Srivastava, Ward & Williams, arXiv:2606.18119](https://arxiv.org/abs/2606.18119)) — ten unpublished research problems, four AI harnesses under controlled conditions, blind refereeing at Harvard CMSA. Seven of ten were solved at publication level, yet the organizers' hardest findings were about *checking*: solutions reusing prior work "even line by line … without citing the paper anywhere — if a human had submitted such a solution it would have been flagged for plagiarism"; a system that "hallucinates that a key result exists in a previous paper" and then "trivially deduces the desired theorem" from it; answers handling "routine parts of an argument in meticulous detail while glossing over the most difficult steps."
- **Terence Tao, ICM 2026 public lecture** ([slides](https://teorth.github.io/tao-web/slides/age-of-ai-icm-2026.pdf)) — conditional on AI doing a "reasonable fraction" of research-level tasks, the pipeline bottleneck moves to verification, exposition, digestion, and canonicalization ("proof indigestion": "we will transition from an era of proof scarcity to an era of proof abundance"). Two lines matter directly here: "AI evaluation tools may serve as helpful filters … but such tools cannot substitute for community acceptance completely" — which is exactly this guard's production role (filter, not substitute) — and the Goodhart warning that "all metrics, when excessively optimized for, are at risk," which applies to this repo's own thresholds (0.30 overlap, 0.60 claim recall, 0.85 attribution) as much as to anyone else's. The [Leiden Declaration](https://leidendeclaration.ai) (June 2026) supplies the disclosure and attribution norms the provenance dimension encodes.

Tao closes by asking whether a proof verified correct but understood by no one counts as knowledge. In education the answer is concrete: **an explanation a learner cannot follow has failed even when the physics is right** — which is why correctness is only one of the dimensions below.

## Beyond correctness: provenance & exposition dimensions (v3.2)

[`reference/dimensions_v1.py`](reference/dimensions_v1.py) reports four dimensions side by side — never blended into one number (HELM's multi-metric rationale) — and [`fixtures/samples/hgx_provenance_6.json`](fixtures/samples/hgx_provenance_6.json) ships six synthetic adversarial items (HGX01–06, all 7 locales) that exercise them:

| Failure class | The V0 correctness metric says | The dimension layer says |
|---|---|---|
| Uncited near-verbatim KB reproduction | overlap 1.00 — its *best* non-verbatim score | `attributionRequired` — the lexical metric's second blind spot, mirror image of the first: it punishes honest paraphrase *and rewards uncited copying* |
| Hallucinated citation (fake DOI / FIPS number) | validated or low-confidence on vocabulary alone | `hallucinatedCitation` — structured identifiers verified against the KB entry's reference corpus |
| Depth inversion (verbose trivia, hand-waved hard step) | often indistinguishable from a good answer | `depthInverted` — annotated hard-step coverage vs development share (crude proxy; the M2 NLI/judge backend replaces it behind the same interface) |

```bash
# multi-dimension report + CI-enforced flag agreement, any locale
python3 reference/dimensions_v1.py fixtures/samples/hgx_provenance_6.json --locale ko --check-flags
```

Every detector is a documented lexical floor with stated limits (see [docs/SCHEMA.md](docs/SCHEMA.md)) — prose citations pass the citation check unseen, and the depth thresholds are hand-set and Goodhart-prone. Measuring where these floors fail is the same job this benchmark already does for overlap scoring.

## License

[Apache-2.0](LICENSE). Fixture content, schema, and reference code alike.

---

*Never call a classical algorithm "quantum." Never claim more accuracy than you can prove.*
