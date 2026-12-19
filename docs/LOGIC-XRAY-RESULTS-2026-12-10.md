# Logic X-ray — results (2026-12-10)

Logic X-ray is a **closed-source** layer by the same author, built to run
beside this repository's open scorer. As of this date it is not yet deployed
in the production app; the results below come from running it offline on
this repository's public fixtures. (Update 2026-12-20: it now runs in the
product in shadow mode, server-side; see "Production status" at the end. The
results below are unchanged and are still the offline run.) It checks whether an AI answer
keeps the *logical form* of the verified source, not only its words. Like the
NLI dimension, it runs in **shadow**: it never changes the four-tier verdict.

This page publishes **results only**. The method (implementation, rules,
thresholds, card design) is proprietary and is not in this repository.

## What it catches that the open V0 scorer cannot

Every answer below is `aiValidatedAgainstKB` under `reference/score_v0.py`
(run it yourself). Logic X-ray marks each one.

| KB text | Answer text | Open V0 scorer | Logic X-ray |
|---|---|---|---|
| Measurement collapses the state onto one outcome. | Measurement never collapses the state onto one outcome. | validated, overlap 1.00 | opposite of the source |
| Quantum computers can speed up certain problems such as factoring. | Quantum computers speed up all problems such as factoring. | validated, 0.80 | more than the source says |
| If two qubits are entangled, their outcomes are correlated. | If their outcomes are correlated, two qubits are entangled. | validated, 0.75 | more than the source says |
| A quantum computer is faster than a classical computer only for specific problems. | A quantum computer may or may not be faster than a classical computer, depending on the problem. | validated, 0.55 | says nothing checkable |
| A qubit is a two-level quantum system described by two complex amplitudes. | A qubit is a two-level quantum system described by two complex amplitudes. It was invented by Einstein in 1935. It stores one terabyte of data. It works at room temperature everywhere. | validated, 1.00 | not checked (1 of 4 sentences anchored) |
| Measurement collapses the state onto one outcome. Entangled qubits show correlated outcomes. | Measurement collapses the state onto one outcome. Entangled qubits show correlated outcomes. Therefore measuring one qubit sends a signal to its partner instantly. | validated, 1.00 | more than the source says |

Reproduce the V0 column: `python3 -c "import sys; sys.path.insert(0,'reference'); from score_v0 import classify; print(classify(KB, ANSWER))"`.

Valid inferences are not marked. For example, against the third KB text, the
contrapositive "If their outcomes are not correlated, two qubits are not
entangled." (V0: validated, 0.75) gets no mark. Faithful paraphrases are not
marked either.

## Measured on the public fixtures (29 items × 7 locales = 203 cells)

| Cells | "Opposite" or "more than the source" marks | "Not checked" marks |
|---|---|---|
| 49 faithful (`expected_source` validated) | **0** | 6 (accurate coverage notes: only part of the answer is anchored) |
| 154 low-confidence / adversarial | 32 (hand-labelled: 29 true, 3 false) | 0 |

The three marks labelled false, so that nobody has to take the label on
trust. All three are on HGX06, the control item, which is a correct answer:
- de, a "more than the source" mark: a distributive "each gate" was read as a
  universal claim.
- ko, a "more than the source" mark: a correct "therefore" sentence that is
  not in the KB.
- zh-Hans, a "more than the source" mark: the same pattern as ko.

JSON drawer keys map to the labels used here: `flip` = opposite of the source,
`stretch` = more than the source says, `unchecked` = not checked / says nothing
checkable. On these fixtures no `flip` mark fired.

- Per-cell results: [`logic-xray-results-2026-12-10.json`](logic-xray-results-2026-12-10.json).
  Every mark names the item, locale and sentence index, so anyone can open the
  public fixture, read the marked sentence, and judge it.
- Several of the layer's checks have **no** hits on these fixtures in either
  direction, so their precision on real model output is not yet measured.
  For that reason the layer stays shadow and is not a gate.

## What can and cannot be verified

- **Can be verified:** which sentences were marked, on public inputs, and the
  open V0 verdict for each.
- **Cannot be verified independently:** how the marks are produced. The
  results are bound to one exact code version by its sha256:
  `b74c08b88b9c60570aeef587884175b17dc0ae920bb2de91f7e174fe019b7e11` (logic-v1). Any later change to the closed module changes this hash.

This is a deliberate exception to the repo's open-method rule, so it is stated
plainly: these numbers are results of a closed module, reported with their
inputs, and should be weighed as such.

## Production status (added 2026-12-20)

- Since 2026-12-20 the layer runs in the live quantum-education product, on the
  server only, in **shadow** mode: it returns hint cards beside a tutor answer
  and never changes the four-tier verdict, never hides an answer.
- The server copy is pinned to the offline module by a test: the same 203
  item × locale cells produce identical receipts (0 mismatches, 2026-12-20).
- Clients (web, and the next app build) only render what the server returns.
  The method stays closed; this repository still publishes results only.
- Not measured in production yet: how often a card appears on real tutor
  answers, and whether learners find the cards correct. The three false marks
  listed above apply to production as well.
- Card text exists in English and Korean. Other locales receive the English
  card text.
