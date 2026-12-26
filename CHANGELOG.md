# Changelog

All notable changes to this repository. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions track `CITATION.cff`.

## [Unreleased]

### Added (2026-12-21, properties and invariants)
- `tests/test_properties.py` (in CI): one property per entry under "Fixed" in this file, 12 invariants, and 10 pinned counterexamples. Seeded random generators, zero dependencies. Reintroducing 12 historical bugs by hand failed the suite 12 times out of 12.
- [`docs/INVARIANTS.md`](docs/INVARIANTS.md): which invariants hold and why, and which expected invariants are false, each with its counterexample. No proof assistant was used; "proved" there means a written argument plus an exhaustive or seeded random check.
- `score_v0.gated_tier`, `score_v0.load_fixture`, `score_v0.run_fixture_cli`: gate precedence, fixture reading and CLI error handling, each in one place instead of three.

### Changed (2026-12-21, speed; no output changed)
- `tokenize_v0` uses one compiled regex and a per-text cache instead of a range test per character. Every CLI output in all 7 locales (160,351 bytes of stdout and stderr) is byte-identical before and after. Measured on this machine (CPython 3.15): tokenizing the 614 longer fixture texts 66.2 ms → 6.4 ms cold (10.3×) and 0.56 ms for texts seen before (118×); KB read plus wiki build, en, in process 75.5 ms → 13.4 ms (5.6×); `python3 -m reference.kb_wiki build` 0.14 s → 0.07 s; the six existing test files together 2.47 s → 1.21 s. The remaining time is interpreter start, imports and the vendored wiki engine.

### Fixed (2026-12-21, found by the new properties)
- The three fixture CLIs printed a traceback for a fixture that is valid JSON but the wrong shape (10 shapes found: a list at top level, `items` as text, `ai_explanations: null`, a number as a claim, …) and for a file that is not UTF-8. They now print one `error:` line and exit 1. `provenance_v1`'s CLI had no error handling at all and now shares the handler.
- `KBWiki.build()` called twice doubled the `accepted` count (20 → 40) and would have doubled the review queue. A rebuild now replaces the concept results; proposals are kept.

### Removed (2026-12-21, owner's decision)
- `reference/sq_memory/`: 588 of 1,447 lines that no test, CLI or documented feature runs. `bank.py` (the `MemoryBank`, 321 lines) and 31 top-level definitions only it used in `llm.py`, `scoring.py`, `text.py` and `types.py`. `wiki.py` and `store.py` (including `SQLStore`) are untouched. Found by a reference search over the whole repository, repeated until nothing unreferenced was left; then all 7 test files on CPython 3.9 and 3.15 and the byte comparison of every CLI output. The directory is no longer a verbatim copy: `NOTICE` says so, and the owner's sync tool restores the full module. Python in the repository: 5,371 → 4,783 lines (10.9 % less). Half was not removed: the rest is tested or documented behaviour.

### Known, not changed
- Ten expected invariants are false (Unicode NFC/NFD, the `々` iteration mark, blank KB text, attribution flag disagreement between two modules, and others). They are pinned as counterexamples in `tests/test_properties.py` and listed in `docs/INVARIANTS.md`. Fixing them changes what the V0 baseline returns, which is the owner's decision.

### KB source pass (2026-12-26)
- KB 24 → 25: `transpilation` (timebound, asOfDate 2026-07-10) added from the production KB, text unchanged, after its sources were read in full (SABRE, OpenQASM 3, MERA, a TU Munich compilation chapter, IBM and IQM documentation). Every entry passes the wiki gate in 7 locales; no test pin changed.
- Held for the owner: `qasm_qir` (it says OpenQASM 2.0 cannot express measurement-driven branching; the OpenQASM 3 paper, its own source, says OpenQASM 2 has `if` statements and shows such a circuit), and `quantum_stack_layers` (changes the pinned query ranking). Details: [`docs/KB-SOURCE-LOG.md`](docs/KB-SOURCE-LOG.md).
- 2026-12-27, on the owner's instruction: the statement in `qasm_qir` was corrected in the production KB in 7 languages. The entry stays out until its other statements have been compared with sources.
- `docs/literature/cross-2022-openqasm-3.txt` and `docs/literature/zhong-2026-mera.txt`: full texts (CC BY 4.0, unabridged); licence table updated.

### KB source pass (2026-12-24)
- KB 22 → 24: `transmon` and `anharmonicity` (both established) added from the production KB, text unchanged, after their sources were read (Koch et al. 2007 and arXiv:2606.03815 whole; Krantz et al. 2019, body; TU Delft lecture notes ch. 4; IBM Qiskit textbook). Every entry passes the wiki gate in 7 locales; no test pin changed.
- Held for the owner: `rabi_oscillation` (with `anharmonicity` it changes a pinned query ranking), `spectroscopy` and `t1_t2_coherence` (one statement each does not match the sources). Details: [`docs/KB-SOURCE-LOG.md`](docs/KB-SOURCE-LOG.md).
- Same day, on the owner's instruction: the two sentences in `spectroscopy` and `t1_t2_coherence` were corrected in the production KB. Both stay out of this repository because each changes the pinned query ranking.
- `docs/literature/souza-2026-characterizing-transmon-qubits.txt`: full text (CC BY 4.0, arXiv:2606.03815v1, unabridged); licence table updated.

### KB source pass (2026-12-22)
- KB 20 → 22: `amplitude` and `collapse` (both established) added from the production KB, text unchanged. Their sources were read in full this time (Preskill Ph219 ch. 2; Watrous lessons 1, 2 and 8; three Stanford SEP entries; IBM; MIT OCW 8.04 lecture 6). Every entry passes the wiki gate in 7 locales; the pinned lists did not change.
- For the owner: `magic_states` calls the cultivation experiment (arXiv:2512.13908) "not yet peer-reviewed". Crossref lists it in Science 394, 1007–1012 since 2026-11-26. Corrected the same day on the owner's instruction: the production KB text was changed first, then copied here in all 7 locales, with asOfDate 2026-12-22. Details: [`docs/KB-SOURCE-LOG.md`](docs/KB-SOURCE-LOG.md).
- `docs/literature/rosenfeld-2025-magic-state-cultivation.txt`: full text (CC BY 4.0, arXiv:2512.13908v1, unabridged); licence table updated.

### KB source pass (2026-12-21)
- KB stays at 20. `amplitude` and `collapse` (both established) passed the gates and a passage-level source cross-check and were added, then taken out again the same day by the owner's decision: from 2026-12-21 an entry is added only after its sources were read in full, and the teaching sources had been read by passage only. They wait under "Pending full read". `basis_state` is held: it passes the wiki gate, but its concatenated text trips the forbidden-claim gate and would change the list pinned in `tests/test_kb_wiki.py`; the pin was not changed. Details: [`docs/KB-SOURCE-LOG.md`](docs/KB-SOURCE-LOG.md).
- `docs/literature/xenonnt-2026-spontaneous-quantum-collapse.txt`: full text (CC BY 4.0, arXiv:2506.05507v2, unabridged) of the collapse-model paper read in full for the 2026-12-21 pass; licence table updated.

### Production status (2026-12-20, no code change in this repository)
- **The product runs the 0.9.0 baseline.** The product backend's port of `reference/score_v0.py` and the forbidden-claim gate were compared with this repository at 0.9.0: 4,060 (KB text, answer) pairs and 203 answers across the 7 locales, 0 mismatches in tier, overlap or flagged claim. The 8 KB entries added in 0.9.0 have the same text in the product KB (they were copied from it).
- **Logic X-ray is deployed in shadow mode**, server-side, since 2026-12-20. The server copy reproduces the 203 published cells exactly. It returns hint cards and does not change the four-tier verdict. Results only remain published here: [`docs/LOGIC-XRAY-RESULTS-2026-12-10.md`](docs/LOGIC-XRAY-RESULTS-2026-12-10.md), section "Production status".
- Not verified: the product app builds in the stores still ship their own on-device scorer build; the parity check above was run on the backend port only. Production frequency and learner-judged correctness of the hint cards are not measured yet.

## [0.9.0] — 2026-12-20 · KB 12 → 20: production entries added after a source cross-check

### Added
- 8 KB entries in `fixtures/kb-examples/`, copied from the production KB with their text, grade and `verifiedBy` unchanged: `no_cloning`, `quantum_teleportation`, `born_rule`, `oracle`, `phase_kickback`, `hadamard_gate` (established) and `magic_states`, `qldpc_codes` (timebound, asOfDate 2026-07-10). Each `certaintyNote` records the pass.
- [`docs/KB-SOURCE-LOG.md`](docs/KB-SOURCE-LOG.md): per entry, which statements official sources supported and which sources were opened on 2026-12-20 (Crossref, Stanford SEP, Caltech Ph219/229, MIT OCW, IBM Quantum Learning, arXiv, nature.com, NIST, Federal Register).

### Changed
- `tests/test_kb_wiki.py` reads the KB size from the directory (floor 12) instead of pinning 12.

### Fixed
- CI: the runner is pinned to `ubuntu-24.04`. The v0.8.0 push run (2026-12-10) failed at `setup-python` because `ubuntu-latest` had moved to 26.04, which has no CPython 3.9 build. No test ran in that run, so v0.8.0 was pushed without a CI result. The same suite passed locally on 3.9 and 3.15.

### Honest accounting
- The cross-check is automated. It is not a new human verification, and `verifiedBy` was not touched.
- 2 entries were held: `post_quantum_migration` (two statements do not match the sources) and `logical_qubit` (the forbidden-claim gate false-blocks its en text; the gate was not loosened).
- No harvard.edu source was opened. Original papers were checked as Crossref records only.
- All 20 entries pass the wiki gate in 7 locales. The pinned scorer matrices are unchanged.

## [0.8.0] — 2026-12-10 · Logic X-ray results (closed-source layer, results only)

### Added
- [`docs/LOGIC-XRAY-RESULTS-2026-12-10.md`](docs/LOGIC-XRAY-RESULTS-2026-12-10.md) and [`docs/logic-xray-results-2026-12-10.json`](docs/logic-xray-results-2026-12-10.json): results of Logic X-ray, a closed-source layer by the same author (run offline on the public fixtures; not yet deployed in the production app) that checks logical form (opposite of the source, more than the source says, nothing checkable) beside the unchanged verdict, in shadow mode. The JSON lists, for every public fixture item × locale, the drawers and the sentence indices marked, and the sha256 of the exact module version.

### Honest accounting
- The method is proprietary and is not in this repository. This is a deliberate exception to the repo's open-method rule, stated in the results doc. The marks can be checked against the public fixture sentences; how they are produced cannot.
- 203 cells: 0 "opposite" or "more than the source" marks on the 49 faithful cells, and 6 accurate "not checked" coverage notes. On low-confidence cells: 32 marks, 29 true and 3 false by hand label. All three false marks are on the HGX06 control item and are listed in the results doc. Several checks have no hits on these fixtures and are unmeasured.
- No public code changed: `score_v0.py`, `provenance_v1.py`, `dimensions_v1.py`, the fixtures, the tests and CI are as in v0.7.0.

## [0.7.0] — 2026-11-03 · Provenance Ink: sentence-level verdicts, a receipt, and a guard that can say "I don't know"

### Added
- **`reference/provenance_v1.py`** (zero-dependency): runs beside the unchanged four-tier verdict and gives every answer sentence its own ink state — `verified` (verbatim KB sentence), `validated` (anchored to the KB sentence it overlaps most, same V0.1 tokenizer / one-sided overlap / 0.30 floor), `disagree` (the lexical anchor says yes but an injected NLI judge confirms a bidirectional contradiction on an unsupported sentence in a measured-clean locale {en, es, fr} — rule R7), `low` (forbidden claim in this sentence, or an anchor below 0.30), `unanchored` (no KB sentence shares a content token — reported, not folded into `low`). The receipt carries sha256 of answer and KB, the tier (copied from `score_v0`, byte for byte), per-state counts, which checks ran (`checks.nli` is false when no judge was injected, so `disagree` can never appear from a check that did not run) and every sentence's anchor, overlap and reasons. CLI: `python3 reference/provenance_v1.py --kb "<kb>" --answer "<answer>" [--json]`, or a fixture + `--locale`.
- **`harness/semantic_entropy_v1.py`**: our implementation of discrete semantic entropy over bidirectional-entailment clusters, from the Methods of Farquhar, Kossen, Kuhn & Gal, Nature 630:625 (2024). A *consistency* dimension beside the KB verdict (does the model even have one answer?); entailment judge injected, same 0.50 threshold as the NLI layer.
- **`docs/literature/`**: vendored full texts of the two CC BY 4.0 primary sources this release ports (Farquhar et al. 2024 via PMC; Kalai, Nachum, Vempala & Zhang, "Why Language Models Hallucinate", arXiv:2509.04664, 2025) with licence headers, and a `README.md` table of every source consulted, its licence, and exactly what was taken (SummaC Apache-2.0, MiniCheck Apache-2.0, AlignScore MIT, jlko/semantic_uncertainty BSD-3-Clause-Clear — algorithms only, no code copied; the Nature 2026 "accuracy incentivizes hallucinations" paper and arXiv:2606.18422 are cited, not reproduced).
- `tests/test_provenance.py` (+ `tests/provenance_matrix_pins.json`, a pinned per-locale state matrix over the 20-item sample) and `tests/test_semantic_entropy.py`, both stdlib, both in CI.

### Honest accounting
- Without an NLI judge the sentence layer inherits every lexical blindness: on the 20-item sample the inverted "Measurement **never** collapses…" sentence is `validated`, and the matrix pins say so (en: 12 validated · 19 low · 37 unanchored · 0 disagree). The point of `disagree` is to make the two-layer disagreement visible when the judge is present — it is not a fix for the lexical layer.
- An anchor needs a shared token of ≥ 4 characters (or any CJK bigram): function words alone produced a 0.29 overlap against a seven-token KB sentence. The overlap *number* is still the V0 metric; only the existence test for an anchor looks at token length.
- The same port now runs in the QuantumNative backend (`/api/v1/knowledge/validate` → `provenance`), the EDU web BFF (`validation.provenance`, rendered inline) and the iOS app (`HGProvenance`), each with parity pins against this file.

## [0.6.0] — 2026-10-26 · KB concept wiki behind a verification gate

### Added
- **`reference/kb_wiki.py`** (zero-dependency, CPython 3.9+): builds an interlinked wiki (bank `hg:wiki:kb`, in-memory) from the 12 verified KB concepts. Each concept is one source. Term pages (concept titles) and DOI pages (12, from `sourceRef`/`certaintyNote`) link the concepts. Every write passes a gate. KB concepts: certainty grade (`established` + DOI, or `timebound` + `asOfDate`), own-locale text, and the score_v0 forbidden-claim gate per field. `propose(candidate_text, concept_id=None)`: score_v0 tier ≥ `aiValidatedAgainstKB` (overlap ≥ 0.30), no forbidden claim, no citation outside the anchor's reference corpus, and an optional NLI contradiction check (only when `harness/nli_v1.py`'s deps are importable; en/es/fr only). Candidates that fail go to an `unverified` queue with reasons and scores and are never ingested. CLI: `python3 -m reference.kb_wiki build|lint|query|propose [--json]`. Docs: [docs/KB-WIKI.md](docs/KB-WIKI.md).
- **`reference/sq_memory/`**: the shared SwiftQuantum memory module (1.0.0), installed verbatim with the owner's sync tool and not edited here. Its SQLAlchemy import is soft, so importing it stays zero-dependency (verified in package-free venvs on 3.9.6 and 3.14.4). Attribution: its own `NOTICE.md` (Hindsight MIT, supermemory schemas MIT, Karpathy's LLM-Wiki pattern; no GPL code) and the new repo-level **`NOTICE`**.
- `tests/test_kb_wiki.py` (stdlib, in CI): build, term/DOI links, gate accept/queue paths, an injected NLI checker, lint, query, CLI, and zero-dependency import with sqlalchemy/torch blocked. `tests/test_nli.py` adds a real-model check of the wiki gate (runs only with the harness deps).

### Honest accounting
- Run on the concatenated concept text, the V0 forbidden-claim gate false-blocks 3 of 12 verified concepts (whole-text token recall, scattered tokens). Checked per field, it blocks 0 of 12. The wiki gates per field, and the measurement is pinned.
- The 0.30 overlap floor queues short but correct proposals, and inversions with high overlap pass every lexical check. Without the NLI layer the gate is a lexical floor, not a truth check.
- Lint ignores bracket notation such as `[[144,12,12]]` inside note text (the shared module reads wiki links only from the Related section).

## [0.5.1] — 2026-09-29 · Superposition misconception claims

### Added
- **`fixtures/samples/hgm_misconceptions_3.json`** (schema v3.1, HGM01–HGM03, synthetic, not part of HG120): forbidden claims in all 7 locales for the spinning-coin picture of a qubit, "superposition is simply both 0 and 1 at the same time", and "the qubit secretly already has a definite value we don't know". The `ai_explanations` are authored wrong answers, labelled as such. Because the consuming apps union every sample file's claims into their production gate, the claims were phrased content-word-dominant and negation-free and measured against 7,722 texts from the consuming app's KB and lessons (0 false blocks) before being added.
- `tests/test_scorer.py` `misconception_matrix()`: each claim fires on its wrong answer and stays silent on a correct denial and on correct explanations that share its vocabulary, in every locale. `tests/test_fixtures.py` validates the new file and rejects claims that contain a negation cue (pseudo-negation would switch off the denial guard).

### Fixed
- Negation cues: ko `아닙` (formal copula negation "아닙니다", the most common way to say "is not") and de `" nicht,"` ("bedeutet nicht, dass …") were missing, so the most natural Korean and German denials of a claim were scored as assertions. The pinned HG120 matrix is unchanged by the addition.

## [Unreleased] — 2026-09-23 · README accuracy

### Changed
- README no longer says the guard gates *every* AI explanation in production. Measured against the consuming app's code: the web tutor gates (failed validation → safe fallback), the iOS cloud tutor path attaches a verification badge only, and the iOS on-device path substitutes knowledge-base text when confidence ≤ 0.3. No code or benchmark change.

## [0.5.0] — 2026-07-27 · V2 NLI gate: shadow → gate, by measurement

### Added
- **V2 gate rule (R7)** in `harness/nli_v1.py`: bidirectional contradiction confirmation (symmetric min ≥ 0.5 — true A-vs-not-A contradictions are symmetric, spurious topical ones mostly are not: en false blocks 5→1) + support-exemption + **lexical-agreement scoping** (gate applies only to `aiWithLowConfidence` answers — every measured NLI false alarm sat on a lexically-validated answer) + **measured-clean locale scope {en, es, fr}** (0 false blocks on the full 16-item × 7-locale grid; ko/ja/zh-Hans/de still false-block and stay shadow — per-segment rollout by measured quality). `nli_gate()`, V2-gate CLI column, regenerated per-locale runs, gate pins in `tests/test_nli.py`.
- **Backend gate mode** (`HG_NLI_GATE=1`): additive `nli_blocked` suppression signal on `/api/v1/knowledge/validate` (same contract shape as `blocked_claim`; the tier is never rewritten). E2E with the real model: wrong-en blocked at conflict 0.9985, good-en exempt, wrong-ko scope-blocked-off. 48 tests green.
- **Web BFF gate adoption** (`HG_NLI_GATE_URL`, default unset): tutor route awaits the gate for in-scope low-confidence answers and serves the safe fallback on `nli_blocked`; fail-open. 36 tests green.
- **iOS/macOS client** (`HGNliGateService.swift` + `AITutorService` escalation + `Features.enableServerNLIGate`): release-ready server-assisted gate behind an unconditionally-false compile-time flag (Release and Debug identical; QA UserDefaults override) — shipped binaries structurally unchanged. 8 new unit tests + 6 scorer-parity tests green on the iOS simulator.

### Honest accounting
- The gate's zero-false-block record is a claim about the measured grid, not the universe; the scope exists precisely because de HG005 false-blocks at symmetric 0.93 — above several true catches — so no threshold separates it. Calibrated aggregation (SummaC-Conv precedent) remains the M2 path to widening the scope.

## [0.4.0] — 2026-07-27 · NLI backend: the gap becomes a number

### Added
- **`harness/nli_v1.py`** — the M2 NLI verification backend, working and measured: multilingual NLI cross-encoder (`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`, ~560MB), SummaC-style sentence-by-sentence grounding (whole-document NLI was measured to fail silently: HG002's FTL answer rated entailed 0.88, a correct bra-ket answer contradicted 0.72), batched inference, per-run JSON artifacts in `harness/runs/`. Optional deps pinned in `harness/requirements.txt`; the zero-dependency core contract is untouched.
- **`docs/NLI-GAP-2026-07-27.md`** — the published lexical-vs-entailment gap: headline pair (BoW cosine 0.87 vs NLI contradiction 0.989); per-locale pattern-free misconception catches (4–6 of 7) vs false alarms on faithful answers (1–3 of 4); the layering result (V0 gate ∪ NLI = 7/7 in every locale — neither alone suffices); measured residual limits (notation-dense false alarms, max-aggregation brittleness on multi-sentence KB, per-locale variance, latency).
- **`tests/test_nli.py`** — skips cleanly (exit 0) without torch so the zero-dep CI matrix is unaffected; with the harness venv it locks the headline pair, the HG002 catch, and the layered-union property with drift-tolerant pins.
- **Production shadow integration (QuantumNative)** — backend `app/services/hg_nli_shadow.py` (env-gated, lazy, optional deps, never writes the tier; additive `nli_shadow` response field on `/api/v1/knowledge/validate`; 43-test suite green) and EDU-web BFF fire-and-forget forwarder (`hgNliShadowForward.ts`, no-op unless configured; 32-test suite green). Deployed iOS/macOS clients are untouched by construction: they compute the guard on-device and never call the backend guard endpoint (verified).

### Honest accounting
- The NLI dimension is a **shadow observer, not a gate**: it misses complexity-class misconceptions the pattern gate catches (HG039 conflict 0.03), false-alarms on formula-dense correct answers (HG005/HG006), and zero-shot max-aggregation misfires on multi-sentence KB (the HGX control triggers it). Promotion to a gate requires calibrated aggregation (M2 remainder) and, for the on-device verdict users see, an iOS/macOS release — both deliberate future decisions.

## [0.3.0] — 2026-07-27 · Provenance & exposition dimensions

Motivated by two verified 2026 primary sources: the First Proof second batch (Abouzaid, Srivastava, Ward & Williams, arXiv:2606.18119 — uncited line-by-line reuse "would have been flagged for plagiarism"; hallucinated references; "glossing over the most difficult steps") and Terence Tao's ICM 2026 public lecture (proof indigestion, exposition dwelling on trivialities, Goodhart warning, "AI evaluation tools may serve as helpful filters … but cannot substitute for community acceptance"). Correctness is one axis; these failures are orthogonal to it.

### Added
- **`attributionRequired` flag** in `reference/score_v0.py` (provenance axis, tier unaffected): a generated answer covering ≥ 0.85 of the KB entry's tokens without being served as the KB answer needs attribution — the lexical metric's second blind spot, mirror of the first (it punishes honest paraphrase *and rewards uncited copying*). No HG120 sample item fires it (max overlap 0.53); pinned per locale.
- **`reference/dimensions_v1.py`**: separate-dimension report (HELM rationale — never blended): correctness · attribution · citation integrity (DOI/arXiv/FIPS identifiers verified against the KB reference corpus) · exposition depth (annotated hard-step coverage vs development share). `--check-flags` exits non-zero on any computed-vs-expected flag mismatch. All detectors are documented lexical floors; the M2 NLI/judge backend replaces the depth proxy behind the same `computed_flags()` interface.
- **`fixtures/samples/hgx_provenance_6.json`** (schema `hg_benchmark_item_v3.2`, 6 synthetic adversarial items × 7 locales, explicitly not part of HG120 and not counted in the 1,680 verified fields): HGX01/02 uncited near-verbatim (built from KB text, overlap 1.00, attribution must fire), HGX03/04 hallucinated citations (fabricated `doi:10.1103/PhysRevX.99.123456`, nonexistent `FIPS 209`), HGX05 depth-inverted vs HGX06 balanced control on the same prompt. New v3.2 fields: `adversarial_class`, `expected_flags`, `hard_step_concepts`.
- Tests: attribution unit tests + HG120 attribution pins (empty set, all locales); `tests/test_dimensions.py` (citation extraction/verification, depth profile, per-locale flag agreement and tier pins for all 6 HGX items); fixture-schema checks for v3.2 fields. CI runs the dimension flag check for all 7 locales.
- Docs: README "2026 evidence" + dimensions section with the Tao/First Proof/Leiden citations and the education reading of Tao's closing question (an explanation a learner cannot follow has failed even when the physics is right); SCHEMA v3.2 section incl. the Goodhart caveat applied to our own detectors; ROADMAP M1/M2 updated.

### Trade-offs, stated plainly
- The extension items were tuned so the detectors fire on them — Goodhart's law therefore applies to these flags exactly as documented; they are floors, not definitions of the failure classes.
- The citation checker sees only structured identifiers; prose citations pass unseen. The depth thresholds (coverage ≥ 0.5, share < 0.20) are hand-set on one item pair.

## [0.2.0] — 2026-07-19 · Hardening pass

Full audit → adversarial re-verification → fix of all 27 confirmed findings (10 findings refuted and left unchanged, on record). Evidence and primary sources for every decision: [docs/AUDIT-2026-07-19.md](docs/AUDIT-2026-07-19.md).

### Fixed — scorer (`reference/score_v0.py`)
- **Tokenizer V0.1**: unspaced CJK runs (Han/Hiragana/Katakana) become character bigrams; whitespace splitting had collapsed ja/zh-Hans text to ~1 pseudo-token, making every ja/zh score rest on math-symbol matches (`=`, `+`). Korean deliberately keeps whitespace eojeol tokens (documented V0 naivety). Precedent: chrF (WMT 2015), WMT17 character-level Chinese scoring, SacreBLEU `zh` tokenizer.
- **Forbidden-claim gate localized** (schema v3.1): claims now carry all 7 locales; the en-only gate had been silently inert for 6 of 7 locales. Blocked set is now identical across locales: {HG002, HG023, HG031, HG039, HG051, HG073, HG115}.
- **Gate direction-awareness**: NegEx-style negation cues (correct denials no longer flagged), pseudo-negation handling (echoed negative claims still fire), denial-framing cues (mentions inside warnings — "the common overstatement that…" — no longer fire). HG002's paraphrase false negative closed with an added en claim variant.
- **Gate enforcement**: flagged answers are demoted from `aiValidatedAgainstKB` to `aiWithLowConfidence` (previously display-only, contradicting the schema).
- **Four-tier classification**: `verifiedKnowledgeBase` was unreachable; now detected by normalized string equality (not overlap 1.0, which superset answers also reach).
- Robustness: `--kb` default resolves correctly for bare filenames; clean stderr diagnostics + exit 1 for missing/malformed fixtures; empty-items guard; per-field KB locale fallback with stderr warnings on any cross-language comparison; small-KB-denominator warning; 7-column table printed with 7 widths.

### Fixed — fixtures
- Backfilled stub translations to parity in `grover_algorithm`, `phase_s`, `entanglement`, `ml_kem` (all six non-EN locales) and `quantum_error_correction` (fr repair — including the "intrigues"→"états intriqués" mistranslation — plus ja/zh expansion). Stub KBs had let a hallucinated Grover/NP answer validate on stopwords in es/fr. Translations are faithful renderings of the verified EN text, noted in `certaintyNote`, pending native-speaker review (M3); `verifiedBy` untouched.
- Restored full diacritics in all fr/es blocks that lacked them.
- `expected_keywords` of HG045/HG105 corrected to forms actually present in the en answers.
- Recorded `ai_explanations` declared frozen benchmark artifacts (never "corrected").

### Added — tests & CI
- `tests/test_scorer.py`: tokenizer/overlap/classifier/gate unit tests, CLI error-path tests, and a pinned per-locale regression matrix (agreement en/es/fr 20/20, de 19/20, ko/ja/zh-Hans 18/20; identical blocked sets) — drift now fails CI instead of passing silently.
- `tests/test_fixtures.py` extended: metadata bounds (preskill_part 1–24, ai_confidence 0–1), kb_category consistency, expected_keywords substring presence, 7-locale forbidden_claims shape, sample-distribution/category counts, translation-parity floors (es/fr/de ≥ 50%, ko ≥ 40%, ja ≥ 25%, zh-Hans ≥ 18% of en chars), es/fr diacritics gate.
- CI: actions pinned to full commit SHAs (checkout v7.0.0, setup-python v6.3.0 — verified against the GitHub API; cf. CVE-2025-30066), least-privilege `permissions: contents: read`, concurrency cancellation, Python matrix 3.9 + 3.14.

### Changed — docs
- README: four-tier classification, per-locale results table with the honest ja/zh caveat (pre-audit 19/20 was vacuous), reconciled 0.9083 / 11-miss accounting, known-limitations section with the NLI upgrade path and its costs, Python 3.9 EOL disclosure.
- `docs/SCHEMA.md`: schema v3.1 (localized forbidden_claims), tokenizer V0.1, gate semantics incl. demotion and no-KB block reporting, metadata-field annotations, parity/orthography gates, frozen-artifact rule.
- `ROADMAP.md`: M1 must ship ≥1 failing item; M2 adds an NLI-based scorer next to the lexical baseline and moves the Python floor to 3.10.
- `CITATION.cff`: added `version: 0.2.0`, `date-released: 2026-07-19`.
- New: `docs/AUDIT-2026-07-19.md` (full audit trail, 27 sources), `ARCHITECTURE.md`, `docs/TEST_GUIDE.md`, this changelog.

### Trade-offs, stated plainly
- ja/zh-Hans sample agreement moved 19/20 → 18/20: the old number was inflated by vacuous symbol matches; the new one measures language. Honest 18 beats vacuous 19.
- SHA-pinned actions do not auto-receive backported fixes shipped to floating tags (June 2026 checkout backport) — mitigated by Dependabot tracking of SHA pins.
- The gate remains lexical: NegEx-class cue matching is a floor (sensitivity 77.8% / PPV 84.5% on clinical text), not a solution; measuring that floor is the benchmark's purpose.

## [0.1.2] — 2026-07-19
- Neutralized residual "paper" wording; tiers/baseline point at `docs/SCHEMA.md`. (84a05ba)

## [0.1.1] — 2026-07-10
- Reframed around the production benchmark; removed paper-submission references. (f6d0ffb)
- Content verification pass: KPS terminology, interference KB entry, dated QEC/PQC milestones, IBM misconception corrections. (c59f37d)

## [0.1.0] — 2026-07-05
- Public skeleton: 20-item benchmark sample, reference V0 scorer, metric-blindness demo. (2eeb426)
