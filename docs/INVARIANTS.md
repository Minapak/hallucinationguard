# Invariants: what holds, what does not

Written 2026-12-21. Every row is checked by [`tests/test_properties.py`](../tests/test_properties.py) on every CI run.

What "proved" means here. No proof assistant was used. A row marked **argument + exhaustive** has a
short written argument and a check over every case of a bounded domain. A row marked
**argument + random** has the argument and a seeded random search (2,000 to 20,000 cases, the same
cases every run). A random search can miss a counterexample; the argument is what carries the claim.

A row in the second table is an invariant a reader would expect and that is **false**. The
counterexample is pinned: the test asserts it still reproduces. The scorer was not changed to remove
them, because `reference/score_v0.py` is the production V0 baseline and the product's port was
compared with it output for output (CHANGELOG, "Production status"). Changing what it returns is the
owner's decision, and it would have to be made in the product at the same time.

## Invariants that hold

| # | Invariant | Why it holds | Check |
|---|---|---|---|
| I1 | `0 ≤ one_sided_overlap ≤ 1` | The score is `len(KB ∩ A) / len(KB)` with `KB` non-empty, and `KB ∩ A ⊆ KB`. An empty `KB` returns 0.0 before the division. | argument + random (6,000) |
| I2 | `overlap(x, x) = 1` when `x` has a token, else 0 | `KB ∩ KB = KB`. | argument + random |
| I3 | `tokens(a + whitespace + b) = tokens(a) ∪ tokens(b)` | `str.split()` cuts at every whitespace run, so the chunks of the joined text are the chunks of `a` followed by the chunks of `b`; each chunk is tokenized on its own. | argument + random |
| I4 | Appending text after whitespace never lowers the overlap | From I3: the answer's token set only grows, so its intersection with `KB` only grows. | argument + random |
| I5 | The token set does not depend on word order, repetition or the kind of whitespace | From I3, and a set has no order or multiplicity. | argument + random |
| I6 | The three thresholds (0.30, 0.60, 0.85) cut exactly where the fractions 3/10, 3/5, 17/20 cut | IEEE 754 division is correctly rounded and the literal is the double nearest to the fraction, so a ratio equal to the fraction gives that same double and a smaller ratio gives a smaller one. | argument + exhaustive: every denominator 1 to 3,000, for all three thresholds |
| I7 | `classify` is total and consistent: four tiers only; `aiNoKBMatch` exactly when there is no KB text; `verifiedKnowledgeBase` exactly when the stripped strings are equal, with score 1.0; otherwise `aiValidatedAgainstKB` exactly when the overlap is ≥ 0.30 | Read off the four branches of the function. | argument + random (6,000) |
| I8 | The attribution flag implies tier `aiValidatedAgainstKB` and overlap ≥ 0.85 | It is the definition. | argument + random |
| I9 | The sentence splitter loses no text: its pieces, joined, are the input without whitespace; no piece is empty; a sentence-end character is always the last character of its piece | Every character lands in exactly one slice `[start, i+1)` or in the final slice; `strip()` removes whitespace only. | argument + random (4,000) |
| I10 | The gate returns the first claim, in list order, that fires on its own. Other claims in the list cannot change that | Each loop pass reads only the answer and one claim; the cached sentence list is a function of the answer alone. | argument + random (3,000) |
| I11 | The gate never raises, for any text, claim list and locale code, known or unknown | Unknown locales get empty cue lists; empty claims are skipped before the division. | argument + random |
| I12 | KB wiki bookkeeping: accepted and queued concepts partition the KB; a second `build()` changes no count; proposals survive a rebuild | **Was false until 2026-12-21**: `build()` appended, so `accepted` went from 20 to 40 on a rebuild. `build()` now replaces the concept results. | exhaustive: all 7 locales |
| B4 | Gate precedence: a flagged answer is never `aiValidatedAgainstKB`; `score_v0`, `dimensions_v1` and `provenance_v1` report the same tier | The three used to repeat the same three lines. They now call one function, `score_v0.gated_tier`. | random (3,000) + exhaustive: 29 items × 7 locales |
| A1–A4 | The cached regex tokenizer returns the same set as the original per-character tokenizer, and a caller that mutates the result cannot change a later result | `re.split` with one capturing group alternates non-CJK and CJK segments exactly as `itertools.groupby` did; the cache stores a frozenset and every call returns a new set. | random (20,000) + exhaustive: 4,165 fixture texts and every code point next to a range boundary |

The properties B1 to B9 in the test file are of the same kind, one per entry under "Fixed" in
[CHANGELOG.md](../CHANGELOG.md). Reintroducing each of 12 historical bugs by hand (whitespace-only
tokenizer, en-only gate, no negation guard, no framing guard, display-only gate, unreachable
verified tier, verified by overlap 1.0, no fixture shape check, cue lists before 0.5.1, silent KB
drop, a nudged threshold, a splitter that drops terminators) made the suite fail 12 times out of 12.

## Expected invariants that do not hold (pinned counterexamples)

| # | Expected | Counterexample | Effect |
|---|---|---|---|
| X1 | The same text scores the same in any Unicode normalization form | `큐비트는 중첩 상태입니다` in NFC against itself in NFD: overlap 0.0. Same for `état intriqué mesuré`. | An answer typed or pasted in decomposed form (macOS file names, some input methods) scores as if it shared nothing with the KB. All 23 fixture files are NFC, so the published numbers are not affected. |
| X2 | A correct denial is never flagged | The Korean denial `…전송하지 않습니다.` in NFD is flagged as asserting the claim: the cue `않` is not a substring of decomposed jamo. In NFC it passes. | A false block, the safe direction for a guard. |
| X3 | `verifiedKnowledgeBase` means a real KB text was served | `classify("  ", "")` returns `verifiedKnowledgeBase`, 1.0. | `load_kb` drops empty text but keeps whitespace-only text. No shipped entry is blank. |
| X4 | Adding text to an answer never lowers its overlap | `"qubit state"` against `"qubit states"`: 0.5. It holds only after whitespace (I4). | Part of the documented naive tokenizer (no stemming). |
| X5 | Scoring is case-insensitive | `ı` and its uppercase `I` give different tokens. | Turkish only; no supported locale. |
| X6 | Whitespace separates tokens | A zero-width space (U+200B) does not: `qubit` + U+200B + `state` stays one token. | Text copied from web pages can carry it. |
| X7 | Every unspaced CJK run becomes character bigrams | Half-width katakana and CJK Extension B stay one token. The iteration mark `々` (U+3005) is outside the range table and cuts a run: `人々の量子` gives `人`, `々`, `の量`, `量子`. | `々` occurs in 5 shipped fixtures, so ja scores there rest on slightly different tokens than the documented rule says. |
| X8 | `verifiedKnowledgeBase` is "normalized string equality" | Only outer whitespace is stripped. One doubled inner space gives `aiValidatedAgainstKB` at 1.0. | The KB answer re-wrapped by a client is no longer labelled as verified. |
| X9 | `score_v0` and `dimensions_v1` agree on the attribution flag | An answer that is flagged and also reproduces ≥ 0.85 of the KB: `score_v0` prints no attribution note (it decides on the demoted tier), `dimensions_v1` raises `attributionRequired` (it decides on the raw tier). | The two reports disagree on such an answer. No shipped item is of this kind. |
| X10 | The KB text of one concept does not validate as an answer about another concept | The `qubit` text against the `measurement` entry (en): 0.40. Over the 20 entries on 2026-12-21, 83 of 2,660 ordered pairs across the 7 locales validate: fr 35, es 28, en 9, de 6, ja 5, ko 0, zh-Hans 0. | The lexical floor cannot tell related concepts apart. This is the benchmark's central finding, measured here on the KB itself. |

Two more were found on 2026-12-21 and fixed instead of pinned, because the fix changes no score:

- Ten shapes of valid-JSON-but-wrong fixture (a list at top level, `items` as text, `ai_explanations: null`, a number as a claim, and so on) and a file that is not UTF-8 made the three fixture CLIs print a traceback. 0.2.0 had promised one stderr line and exit code 1. `score_v0.load_fixture` now checks the shapes, and `provenance_v1`'s CLI, which had no error handling, shares the same handler. Property B6 fuzzes 800 random shapes through the three CLIs.
- The rebuild double count (I12).

## Not done

Unicode normalization (X1, X2), the `々` range (X7) and the attribution disagreement (X9) are worth
fixing, but each changes what the baseline returns for some input. They are listed here for the owner.
