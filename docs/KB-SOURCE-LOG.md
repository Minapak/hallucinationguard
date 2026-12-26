# KB source log

One dated section per pass. A pass copies entries from the owner's production knowledge base into
`fixtures/kb-examples/`, runs every gate in this repo, and compares the entry's statements with
official sources opened on that day.

What a pass does not do. It does not change an entry's text, grade, `asOfDate` or `verifiedBy`.
`verifiedBy` records human verification only (docs/SCHEMA.md). The cross-check is automated and is
recorded here and in each entry's `certaintyNote`. A source that could not be opened is listed as
such. An entry with a statement the sources contradict is held, not corrected.

## 2026-12-20

KB entries: 12 → 20. Every one of the 20 passes the wiki gate in all 7 locales (unverified queue 0).
The pinned scorer matrices did not change.

### Added (8)

| Entry | Grade | Cross-check result | Sources opened |
|---|---|---|---|
| `no_cloning` | established | Supported. Dieks 1982 seen by citation only. | Crossref 10.1038/299802a0; Stanford SEP *Quantum Entanglement and Information*; Preskill Ph229 ch. 4 (Caltech); MIT OCW 8.05 ch. 8; Watrous arXiv:2507.11536 |
| `quantum_teleportation` | established | Supported: one e-bit, two classical bits, Pauli correction, original destroyed. No opened source states the no-faster-than-light point for teleportation in those words. IBM writes the fourth correction as ZX; the entry writes XZ (same up to a global sign). | Crossref 10.1103/PhysRevLett.70.1895; IBM Quantum Learning *Quantum teleportation*; Preskill Ph229 ch. 4; MIT OCW 8.05 ch. 8 |
| `born_rule` | established | Rule and density-matrix form supported. Born 1926 confirmed as a bibliographic record only; the paper was not opened, so the link between the formula and that paper is unchecked. | Crossref 10.1007/BF01397477; IBM Quantum Learning *Quantum information*; Watrous arXiv:2507.11536; Preskill Ph219 ch. 2 |
| `oracle` | established | Supported. | Preskill Ph229 ch. 6; Stanford SEP *Quantum Computing*; MIT OCW 18.435J lecture 5; Watrous arXiv:2507.11536 |
| `phase_kickback` | established | Supported. One source for the general controlled-U form. | Watrous arXiv:2507.11536 lessons 5 and 7; IBM Quantum Learning *Deutsch's algorithm*; Preskill Ph229 ch. 6 |
| `hadamard_gate` | established | H\|0⟩ = \|+⟩ supported. H² = I follows from the opened sources; none writes it as an equation. | Stanford SEP *Quantum Computing*; Preskill Ph229 ch. 6; MIT OCW 18.435J lecture 5; IBM Quantum Learning |
| `magic_states` | timebound, asOfDate 2026-07-10 | Supported. arXiv:2409.17595 and arXiv:2512.13908 were still v1 preprints with no journal reference on arXiv. | nature.com 10.1038/s41586-025-09367-3; arXiv abstracts; Crossref |
| `qldpc_codes` | timebound, asOfDate 2026-07-10 | Partly. The Nature record (12 logical qubits, 288 physical qubits) is supported; the paper is pages 778–782. The `[[144,12,12]]` notation was not checked in the paper body. IBM's roadmap page lists Kookaburra under 2026 and Starling for 2029, and no delivery announcement for Kookaburra was found. The page does not call Starling's 200 qubits "logical". The ~67 µs decoding figure was not re-checked. | Crossref 10.1038/s41586-024-07107-7; ibm.com/roadmaps/quantum; IBM QDC 2026 post |

### Held (2), for the owner

| Entry | Why |
|---|---|
| `post_quantum_migration` | Two statements do not match the sources. (1) It says Chrome has defaulted to X25519MLKEM768 since Chrome 124 (April 2024). Chrome 124 shipped the Kyber hybrid; the ML-KEM hybrid is reported for Chrome 131 (November 2024). The Google post was reachable by date only, so the version numbers rest on search summaries. (2) It describes Executive Order 14412 as requiring PQC encryption and post-quantum authentication for sensitive federal systems. The order (91 FR 38483, 2026-06-22) sets PQC for key establishment by 2030-12-31 and for digital signatures by 2031-12-31, for high value assets and high-impact systems. Also newer than the entry: NIST IR 8547 became final on 2026-10-27. |
| `logical_qubit` | The text matches its sources (Λ = 2.14 ± 0.02, 291 µs, 448 atoms, Helios counts from vendor pages). The en `detailedExplanation` trips the forbidden-claim gate on "Error correction removes all errors regardless of physical error rate". This is a false block of the kind docs/KB-WIKI.md documents: token recall over a long text. The gate was not loosened to let it in. |

Not considered in this pass: `density_matrix` (established, but no DOI, so G1 queues it), and the
production entries whose translations are below the parity floors (for example `shor_algorithm`,
`bell_states`, `qft`).

### Newer literature found, citation only

Nothing below is in an entry. Status is as seen on 2026-12-20.

| Item | Status | What it states |
|---|---|---|
| Babbush et al., arXiv:2603.28846 (2026) | preprint | 256-bit elliptic-curve discrete logarithm with fewer than 1,200 logical qubits and 90 million Toffoli gates; fewer than half a million physical qubits at 1e-3 error |
| NIST IR 8547 (final, 2026-10-27) | NIST report | quantum-vulnerable public-key algorithms deprecated after 2030 and disallowed after 2035 |
| Paetznick et al., Nature 654, 349–355 (2026), doi:10.1038/s41586-026-10628-y | peer reviewed | record confirmed on Crossref; its numbers were not read |
| Tham et al., arXiv:2606.06455 (2026) | preprint | 4 logical qubits in 18 physical qubits, qLDPC breakeven in some instances |
| Bhardwaj et al., arXiv:2607.28795 (2026) | preprint, simulation | high-rate qLDPC codes, [[300,60,14]] |
| FIPS 206 (FN-DSA) and the HQC standard | not published | IR 8547 final says both are under development |

### Not opened

Harvard: no harvard.edu course page was found or opened. MIT 8.370/8.371 and the Stanford SEP
entry on Bell's theorem were not fetched. The original papers (Wootters–Zurek, Dieks, Bennett et
al., Born) were checked as Crossref records only. federalregister.gov's HTML page sat behind a
bot check; its API record and full-text file were used.

## 2026-12-21

KB entries: 20 → 20. Two entries were added in the morning (20 → 22) and taken out again the same
day (22 → 20) by the owner's decision: from 2026-12-21 an entry is added only after its sources
were read in full, from the first page to the last, and today's teaching sources were read by
passage only (see "How the teaching sources were read today" below). Every one of the 20 passes
the wiki gate in all 7 locales (unverified queue 0). The pinned scorer matrices and the pinned
concatenation list did not change.

### Pending full read (2): passed the gates and a passage-level cross-check, not in the KB

These two return to the KB when Preskill Ph219 ch. 2, the Watrous lessons cited and the Stanford SEP
entries cited have been read in full and the verdicts below still hold. Nielsen & Chuang has no open
full text, so no verdict may rest on it.

| Entry | Grade | Cross-check result | Sources opened |
|---|---|---|---|
| `amplitude` | established | Supported: complex amplitudes, Born rule P(i) = \|cᵢ\|², normalization, global phase has no physical effect, relative phase matters for interference. MIT 8.04 states the rule for a wavefunction (probability density \|Ψ\|²), not for a discrete basis. The state-tomography sentence and the phrase "computing with amplitudes" were not found in an opened text. Nielsen & Chuang confirmed as a bibliographic record only; §1.2/§2.2 were not opened. | Crossref 10.1017/CBO9780511976667; Watrous arXiv:2507.11536 lesson 1; Preskill Ph219 ch. 2 (Caltech); IBM Quantum Learning *Quantum information*; MIT OCW 8.04 lecture 6 |
| `collapse` | established | Projection then renormalization supported (Preskill axiom 3 has the same formula; Watrous uses the word "collapses" and the same normalization). No faster-than-light signalling supported (Watrous lesson 2). Operational reading versus physical reading supported (SEP *Philosophical Issues in Quantum Theory* §2.3.2). Collapse is not decoherence: SEP says decoherence by itself does not solve the measurement problem. Partly: "all interpretations agree on the predicted statistics". SEP says hidden-variable theories reproduce the quantum probabilities, and classes dynamical-collapse theories (GRW, CSL) as rival theories that make different predictions. The sentence holds if those are not counted as interpretations; the owner may want to say so. "Irreversible in practice" was not found in those words. IBM's lesson 1 page does not state the post-measurement state. | Crossref 10.1017/CBO9780511976667; Preskill Ph219 ch. 2; Watrous arXiv:2507.11536 lessons 1 and 2; Stanford SEP *Philosophical Issues in Quantum Theory*, *Collapse Theories* (revised 2025-09-30), *The Role of Decoherence in Quantum Mechanics*; IBM Quantum Learning |

### Held (1), for the owner

| Entry | Why |
|---|---|
| `basis_state` | The sources support the text (orthonormal basis and expansion: SEP *Quantum Mechanics*, Preskill Ph219 ch. 2; plus and minus states: Watrous lesson 1, IBM Quantum Learning, which does not call them a basis). It passes the wiki gate in all 7 locales. With it in the KB, `tests/test_kb_wiki.py` fails: its concatenated en text trips the forbidden-claim gate, so the pinned list of concatenation false blocks (`grover_algorithm`, `measurement`, `quantum_error_correction`) would gain a fourth name. The pin was not changed, so the entry was removed again. Not checked: the 2ⁿ count as an explicit sentence, and the sentence on hardware encoding \|0⟩ as the ground state. |

Still held from 2026-12-20, production files unchanged since: `post_quantum_migration`, `logical_qubit`.
Passed the gates today but not cross-checked (over the 3-per-day limit): `quantum_stack_layers`,
`spectroscopy`. Not candidates: `density_matrix`, `crosstalk`, `trotterization` (established, no DOI),
`copenhagen_interpretation`, `many_worlds_interpretation` (graded open), and 24 entries below the
translation-parity floors (for example `shor_algorithm`, `bell_states`, `qft`, `pauli_x`).

### Newer literature found, citation only

Nothing below is in an entry. Status is as seen on 2026-12-21. The two papers were read in full in
their arXiv versions (abstract to conclusion and appendix; reference lists and the XENONnT
supplemental material were not read). The journal versions were not opened.
The XENONnT text is CC BY 4.0 and is stored unabridged in
[literature/xenonnt-2026-spontaneous-quantum-collapse.txt](literature/xenonnt-2026-spontaneous-quantum-collapse.txt).
The Zhu et al. text is under arXiv's non-exclusive licence, which does not allow redistribution, so only its citation is kept.

| Item | Status | What the paper states |
|---|---|---|
| XENONnT Collaboration, "Challenging Spontaneous Quantum Collapse with XENONnT", Phys. Rev. Lett. 136, 120201 (2026), doi:10.1103/2jm3-4976; read as arXiv:2506.05507v2 (8 pages) | peer reviewed | Search for spontaneous X-ray emission at 1–140 keV in the first science run (exposure 1.16 t·y). No significant excess (0.3 σ). Markovian CSL: λ/r_C² < 3.0e-3 s⁻¹m⁻² at 90 % C.L., about 135 times stronger than the previous best limit; the values proposed by Ghirardi, Rimini and Weber (r_C = 1e-7 m, λ = 1e-16 s⁻¹) deviate from the best fit by 9.1 σ. Diósi–Penrose: R₀ > 4.9e-10 m at 90 % C.L., about 5 times stronger. Coloured or dissipative extensions remain open. The paper describes collapse models as non-linear, stochastic modifications of the Schrödinger equation, which matches the "partly" verdict in `collapse` |
| Zhu et al., "High-contrast Bragg atom interferometer for testing continuous spontaneous localization", Phys. Rev. A 113, 063317 (2026), doi:10.1103/1yz4-4gtb (journal record on Crossref); read as arXiv:2605.26860v1 (7 pages) | peer reviewed | Fringe contrast 99 % up to T = 60 ms and 49.7 % at T = 250 ms. After subtracting the simulated non-CSL contrast loss: λ_CSL ≤ 1.27e-5 s⁻¹ for r_C between 1e-6 m and 3e-4 m, about 4 times stronger than earlier atom-interferometer limits. The authors state it is an upper bound, not a proof of CSL |
| IBM Kookaburra (dated sentence in `qldpc_codes`) | search summary only | search results dated up to September 2026 report no delivery announcement; the entry's roadmap sentence is not contradicted, and not confirmed |

No magic-state experiment newer than Nature 645, 620–625 (2025) was found for `magic_states` (search summary only).

How the teaching sources were read today: Preskill Ph219 ch. 2 (about 50 pages), Watrous
arXiv:2507.11536 (498 pages) and the four Stanford SEP entries were downloaded whole, and the
passages on each statement were located by search and read. They were not read from the first page
to the last. MIT OCW 8.04 lecture 6 was read in its section 2 only.

### Not opened

Harvard: scholar.harvard.edu and physics.harvard.edu returned HTTP 403; no harvard.edu page was
opened. MIT OCW 8.05 chapter pages returned 404 or had no PDF link; only 8.04 lecture 6 was read.
Nielsen & Chuang was checked as a Crossref record only (Crossref gives the online date 2012-06-05).
The old Preskill address (theory.caltech.edu/~preskill) returned 404; the notes were read at
preskill.caltech.edu. ibm.com/roadmaps/quantum was not re-opened today.

## 2026-12-22

KB entries: 20 → 22. The two entries listed under "Pending full read" on 2026-12-21 were added after
their sources were read from the first page to the last. Every one of the 22 passes the wiki gate in
all 7 locales (unverified queue 0). The pinned scorer matrices and the pinned concatenation list did
not change.

### Added (2)

| Entry | Grade | Cross-check result | Sources opened and read in full |
|---|---|---|---|
| `amplitude` | established | Supported: complex amplitudes, P(i) = \|cᵢ\|², normalization, global phase without physical effect, relative phase and interference (Preskill pp. 4, 8, 14). New today: estimating a state needs many identical copies measured along several axes (Preskill pp. 13, 22), so the state-tomography sentence is supported. Steering amplitude toward right answers is supported for Grover's algorithm (Watrous lesson 8), not as a statement about every algorithm. MIT 8.04 states the rule for a wavefunction, not for a discrete basis. The phrase "computing with amplitudes" was not found. | Preskill Ph219 ch. 2 (53 pages); Watrous arXiv:2507.11536 lessons 1, 2, 8 (82 of 498 pages); IBM Quantum Learning *Quantum information*; MIT OCW 8.04 lecture 6 (9 PDF pages) |
| `collapse` | established | Supported: projection and renormalization (Preskill eq. 2.8; Watrous p. 50), amplitudes not recoverable from one outcome ("irrevocably disturbs the state", Preskill p. 8), no faster-than-light signalling (Preskill §2.5.3; Watrous p. 50), no pre-existing value in one fixed basis (Preskill pp. 14, 16), collapse is not decoherence (SEP *Decoherence* §2.1). Partly (1): "all interpretations agree on the predicted statistics". SEP says collapse theories depart from the quantum probabilities in some conceivable experiments and calls them theories distinct from quantum mechanics, so the sentence holds only if they are not counted as interpretations. Partly (2): "an update of the quantum state description". SEP gives this as one of two readings; the other is a physical change of the system. The entry's main text does leave that question open. | Preskill Ph219 ch. 2; Watrous lessons 1, 2, 8; Stanford SEP *Philosophical Issues in Quantum Theory*, *Collapse Theories*, *The Role of Decoherence in Quantum Mechanics* (the last with its notes page; the notes pages of the first two were not read) |

Nielsen & Chuang, the `sourceRef` of both entries, could not be read in full (no open text). It was
confirmed as a Crossref record only, and no verdict rests on it.

### Held / needs owner

| Entry | Why |
|---|---|
| `magic_states` (already in the KB, timebound, asOfDate 2026-07-10) | A dated statement is out of date. The entry says that both cultivation results are preprints and "neither is peer-reviewed yet". The experiment (Rosenfeld et al., arXiv:2512.13908) has a Crossref record in Science 394, 1007–1012, published 2026-11-26, doi:10.1126/science.aee7961. The 2026-12-20 pass checked arXiv only, which still shows v1 without a journal reference, and missed it. The factor of 40 is unchanged. The proposal (arXiv:2409.17595) is still v1 without a journal reference on arXiv. The entry was not edited. The product KB carries the same text. |

Still held, production files unchanged since: `post_quantum_migration`, `logical_qubit`, `basis_state`.
Not picked today, because the day's reading went into the two pending entries: the other production
entries that meet the schema gates (for example `quantum_stack_layers`, `spectroscopy`, `transmon`,
`rabi_oscillation`, `t1_t2_coherence`).

### Newer literature found, citation only

Nothing below is in an entry. Status is as seen on 2026-12-22.

| Item | Status | What it states | How it was read |
|---|---|---|---|
| Rosenfeld et al., "Magic state cultivation on a superconducting quantum processor", Science 394, 1007–1012 (2026) | peer reviewed (Crossref record; science.org returned 403) | Error lower by about a factor of 40 against injection only; error bound 1(1)e-4, 8 % of attempts kept; grafted into a distance-5 code, where the error per cycle was 5.3 % against 0.8 % in simulation | arXiv:2512.13908v1 in full (28 pages with supplement), stored in [literature/rosenfeld-2025-magic-state-cultivation.txt](literature/rosenfeld-2025-magic-state-cultivation.txt) |
| Matsumoto, "Milligram-Scale Pendulum Competes with LIGO as a Probe of Collapse Noise at Audio Frequencies", arXiv:2611.37853v1 (2026-11-27) | preprint | 7.71 mg mirror, 10 s record: CSL strength below 1.66e-7 s⁻¹ (95 %) at r_C = 10 µm for a spectrum flat across 659–718 Hz. For white noise the XENONnT limit is far lower (3.7e-13 s⁻¹) | in full (8 pages) |
| "Sampling hard circuits with verifiably high fidelity", arXiv:2607.25941v3 (2026) | preprint | 64-qubit, depth-73 circuit with 314 T gates on 76 physical qubits, fidelity lower bound 0.349 (95 %). IBM's release of 2026-07-30 speaks of 70 logical qubits | abstract only, and the IBM press release |
| FIPS 206 (FN-DSA) | not published | NIST's FIPS 206 team announced a new plan on 2026-09-28: one signing procedure in fixed-point arithmetic. CSRC (page updated 2026-12-14) says standardization of Falcon and HQC is under way | pqc-forum message; passage of the CSRC project page |
| IBM Kookaburra (dated sentence in `qldpc_codes`) | roadmap page opened | still listed under 2026, Starling under 2029; no delivery announcement found. The entry is not contradicted | passages of ibm.com/roadmaps/quantum; search summary |

### Not opened

Nielsen & Chuang (no open text). The Science article (HTTP 403). Harvard: not tried today. The rest
of Watrous arXiv:2507.11536 (416 of 498 pages) was not read. csrc.nist.gov has no page at the address
tried for a FIPS 206 draft (404).

### Update, same day: `magic_states` corrected

On the owner's instruction the production text was corrected and the entry was copied here again
(7 locales, citation, asOfDate 2026-07-10 → 2026-12-22; grade and `verifiedBy` unchanged).

- What it says now: the cultivation experiment is peer reviewed (Science 394, 1007–1012); the proposal
  (arXiv:2409.17595) and its cost claim are still a preprint; the experiment does not show that cost.
- Science record: the publisher's article page opened in a browser (it had returned 403 to curl).
  It gives accepted 2026-10-01, online 2026-10-15, in print 2026-11-26. PubMed 42879532 and Crossref
  agree. Read there: record, editor's summary, abstract, references. The full text is paywalled and
  was not read; arXiv v1 was read in full. The article's reference list still cites the proposal as arXiv.
- Translations: a second automated review found no wrong fact and proposed wording fixes in 6 locales,
  which were applied. No native speaker has reviewed them (ROADMAP M3).

## 2026-12-24

KB entries: 22 → 24. Every one of the 24 passes the wiki gate in all 7 locales (unverified queue 0).
The pinned scorer matrices, the pinned concatenation list and the pinned query ranking did not change.
No pass was run on 2026-12-23 (no section in this log and no commit).

### Added (2)

| Entry | Grade | Cross-check result | Sources opened and read |
|---|---|---|---|
| `transmon` | established | Supported: one Josephson junction shunted by a large capacitor (Krantz p. 5; Koch p. 3), unequal levels from the junction's nonlinearity, levels above \|1⟩ that "physically exist" (Krantz p. 6), charge dispersion falling exponentially with E_J/E_C (Koch eq. 2.5), the name "transmission-line shunted plasma oscillation qubit" (Koch p. 1), gates by microwave pulses, T1 that differs between qubits and changes over hours (Bland Table 1, Fig. 1). A 40 ns gate is within the sources (Krantz: CPHASE 30–60 ns; Bland: 40 ns pulse). 2.7 K / 0.015 K = 180 (NASA WMAP page: 2.725 K, passage only). Partly (1): "trades charge dispersion for coherence". The sources say what is given up is anharmonicity (Koch p. 5: the gain "has to be paid by a loss in anharmonicity"). Partly (2): "roughly 15 millikelvin". The sources give about 9 to 20 mK; none states 15. The analogy that calls the refrigerator the coldest spot in the universe was not checked. | Koch et al. 2007, arXiv:cond-mat/0703002v2 (all 21 pages); Krantz et al. 2019, arXiv:1904.06560v5 (body, pp. 1–55 of 67; the rest is the reference list); Ciani, DiVincenzo, Terhal, TU Delft, arXiv:2312.05329v2 ch. 4 (pages read 26 of 142); IBM Qiskit textbook *Introduction to Transmon Physics*; Souza et al., arXiv:2606.03815v1 (19 pages); Bland et al., arXiv:2503.14798v1 (21 pages) |
| `anharmonicity` | established | Supported: α = ω12 − ω01, negative for a transmon (Koch eqs. 2.10, 2.12; Krantz p. 6; Delft eq. 4.39), quartic term of the potential, an evenly spaced oscillator cannot be used as a qubit because a resonant drive climbs the ladder (Delft p. 62), short pulses overlap the 1→2 transition (Krantz p. 30). 200–300 MHz supported (Krantz p. 30, Souza p. 2, Delft p. 62); Krantz p. 6 gives 100–300 MHz as a design range. About 5 % is arithmetic (250 MHz / 5 GHz). "Sole spectral handle" was not found in those words. | the same, without Bland. Patra and Raina, arXiv:2604.21565, cited by the entry, was not opened |

The journal versions of Koch (Phys. Rev. A 76, 042319) and Krantz (Appl. Phys. Rev. 6, 021318) were
confirmed as Crossref records; the arXiv versions were read.

### Held / needs owner

| Entry | Why |
|---|---|
| `rabi_oscillation` | The sources support it (Krantz pp. 28–29, Souza pp. 9 and 14, IBM Qiskit textbook *Calibrating qubits using Qiskit Pulse*), and it passes the wiki gate in all 7 locales. Added together with `anharmonicity`, it makes `tests/test_kb_wiki.py` fail: for "what does measurement do to a qubit" the top page becomes `superposition` instead of `qubit`. Each of the two passes without the other (all 8 combinations of today's three entries were run). The pin was not changed. `anharmonicity` was kept because its primary source was read in full; Rabi 1937 (Phys. Rev. 51, 652) was confirmed as a Crossref record only. The formula sin²(Ωt/2) follows from Krantz eqs. 62 and 93, and no source writes it as an equation. |
| `spectroscopy` | It says qubit spectroscopy "is the first experiment in every calibration sequence". Souza et al. (pp. 6–8) first optimise the amplifier, then find the readout resonator, and only then the qubit. The IBM notebook does start with the qubit frequency. Its `sourceRef`, Krantz et al., contains neither that statement nor the 4–8 GHz range (Krantz: 3–6 GHz, typically 5 GHz); Souza and the Delft notes do give 4–8 GHz. The JWST part was not checked. |
| `t1_t2_coherence` | It says "2025 lab records approaching 1 ms". Bland et al., Nature 647, 343–348 (published 2025-11-05), report T1 up to 1.68 ms, with a time average of 1.0 ms in the best qubit (read in the arXiv version of March 2025). |

Still held, production files unchanged since: `post_quantum_migration`, `logical_qubit`, `basis_state`.

### Pending full read (1)

| Entry | What is missing |
|---|---|
| `quantum_stack_layers` | Passes the wiki gate in all 7 locales. Its `sourceRef`, Krantz et al., was read today and supports the parts (gates as unitaries, pulses, CZ = diag(1, 1, 1, −1), gate times), but it does not describe a four-layer stack. OpenQASM 3 (arXiv:2104.14722, CC BY 4.0, pages read 0 of 60) and a teaching source on the stack have to be read first. |

`quantum_stack_layers` and `spectroscopy` are the remaining foundations candidates, so today's two
additions are hardware entries.

### Newer literature found, citation only

Nothing below is in an entry. Status is as seen on 2026-12-24.

| Item | Status | What it states | How it was read |
|---|---|---|---|
| Bland et al., "Millisecond lifetimes and coherence times in 2D transmon qubits", Nature 647, 343–348 (2025), doi:10.1038/s41586-025-09687-4 | peer reviewed (Crossref record; the journal version was not opened) | Tantalum on high-resistivity silicon: T1 up to 1.68 ± 0.10 ms; 45 qubits with mean time-averaged Q of 9.7e6; single-qubit gate error (6.4 ± 0.3)e-5 at 40 ns; T1 varies in time (mean span 36 %) | arXiv:2503.14798v1 in full (21 pages); its title differs from the journal title |
| Souza et al., "A Tutorial for Characterizing Transmon Qubits", arXiv:2606.03815v1 (2026) | preprint | Order of work for a tunable transmon chip: amplifier, resonator, flux sweet spot and qubit frequency, Rabi, anharmonicity, readout, coupling, errors | in full (19 pages), stored in [literature/souza-2026-characterizing-transmon-qubits.txt](literature/souza-2026-characterizing-transmon-qubits.txt) |
| Bahrami et al., "High-fidelity single qubit gates enabled by high-coherence transmons in the charge sensitive regime", arXiv:2612.10217v1 (2026-12-07) | preprint | T1 up to 4.58 ms and Hahn echo time up to 4.60 ms at 1.3 GHz; single-qubit gate error down to 1.24e-5. The authors deliberately move away from the deep charge-insensitive regime | abstract only |
| "High-fidelity two-qubit gates with transmon qubits using bipolar flux pulses and tunable couplers", Phys. Rev. Applied 26 (2026), doi:10.1103/ghq6-pyjw | peer reviewed | not read; its numbers are not quoted | Crossref record only |
| IBM Kookaburra (dated sentence in `qldpc_codes`) | roadmap page opened | ibm.com/roadmaps/quantum still names Kookaburra under 2026 and Starling for 2029, so the entry is not contradicted. A trade article (postquantum.com, 2026-11-13) says IBM's updated development roadmap no longer names it; that roadmap was not opened. No delivery announcement was found. The entry's asOfDate is 2026-07-10 | IBM page whole; article in part; search summary |
| Magic state cultivation proposal, arXiv:2409.17595 (dated sentence in `magic_states`) | preprint | still v1 without a journal reference on arXiv; the entry is not contradicted | arXiv abstract page |
| FIPS 206 (FN-DSA) and HQC (dated sentence in `ml_kem`) | not published | CSRC (page updated 2026-12-14): standardization of Falcon and HQC is under way; the entry is not contradicted | passage of the CSRC project page |

### Not opened

Rabi 1937 and the journal versions of Koch, Krantz and Bland (Crossref records only). Patra and Raina,
arXiv:2604.21565. The other chapters of the TU Delft notes (116 of 142 pages). Harvard, Stanford, Caltech
and MIT OpenCourseWare: no course page was opened today; Krantz et al. is by MIT authors but is a review
article. No IBM Quantum Learning lesson on transmons was found; the older Qiskit textbook was used.

### Update, same day: `spectroscopy` and `t1_t2_coherence` corrected in the product KB

On the owner's instruction the two sentences listed under "Held / needs owner" were corrected in the
production text in 7 languages (grade, `sourceRef` and `verifiedBy` unchanged).

- `spectroscopy` now says that qubit spectroscopy is an early calibration step, done after the readout
  resonator is found. The same claim was corrected in the analogy, a takeaway, a question and the
  `certaintyNote`, which had credited it to Krantz et al.
- `t1_t2_coherence` now says that one lab device reached up to 1.68 ms in 2025 (Bland et al.).
- Neither entry was added here. Both pass the wiki gate in all 7 locales, but each of them alone, on top
  of the 24 entries, fails the same pinned query ranking as `rabi_oscillation`. The pin was not changed.
  Three candidates now wait on it, so whether to keep it as it is is a decision for the owner.
- The corrected translations were not reviewed by a native speaker (ROADMAP M3).

## 2026-12-26

KB entries: 24 → 25. Every one of the 25 passes the wiki gate in all 7 locales (unverified queue 0).
The pinned scorer matrices, the pinned concatenation list and the pinned query ranking did not change.
No pass was run on 2026-12-25 (no section in this log and no commit).

### Added (1)

| Entry | Grade | Cross-check result | Sources opened and read in full |
|---|---|---|---|
| `transpilation` | timebound, asOfDate 2026-07-10 | Supported: devices run only a native gate set, so circuits are rewritten (IBM; TU Munich §2.1.1); two-qubit gates only between connected qubits on superconducting chips (SABRE p. 3; TU Munich p. 11); SWAP insertion, SWAP = three CNOTs, and its cost in gates, time and error (SABRE pp. 3–4; IBM; TU Munich p. 7); cancellation of redundant gates (OpenQASM 3 p. 28 for paired `h` gates; IBM for back-to-back CNOTs); a barrier forbids reordering across it (OpenQASM 3 pp. 11, 27–28); error rates differ per qubit and per connection and are used to choose the layout (MERA §3; IBM; IQM); the layout is stored as an object (IBM); Qiskit levels 0–3 (IBM). Partly (1): the native set "is not fixed chip physics but is defined by calibration". IQM limits the gates to those available in the current calibration set, and IBM lists "dropping a gate for some duration of time due to calibration issues" as a version change. But IBM also gives each processor family a limited native set, and TU Munich ties native gates to the physical behaviour of the platform. Partly (2): transpiling stays on one level while compiling goes down. IBM defines transpilation as rewriting for the device; TU Munich and MERA call the same steps compilation. Partly (3): "roughly 70% of quantum developers", "more than 4 trillion circuits". IBM's release of 2026-06-02 says "nearly 70 percent" and "over 4 trillion"; this is IBM's own claim. The 2023 survey behind the older figure gives 68.8 % of its respondents. Partly (4): values "drift daily". MERA found one kind of error (mid-circuit measurement) largely stable for more than 24 hours, with small fluctuations. For trapped ions and neutral atoms connectivity can also be changed by moving the qubits (TU Munich), which the entry does not mention. The etymologies were not checked. | SABRE, arXiv:1809.02573v2 (13 pages); OpenQASM 3, arXiv:2104.14722v2 (60 pages); MERA, arXiv:2511.10921v2 (9 pages); TU Munich compilation chapter (36 pages); RWTH Aachen seminar slides (35); IBM Quantum documentation (4 pages); IQM Qiskit guide; IBM release of 2026-06-02 (PR Newswire copy) |

The Leanpub book in the entry's `sourceRef` was not opened, and no verdict rests on it.

### Held / needs owner

| Entry | Why |
|---|---|
| `qasm_qir` | Passes every gate and test, but a statement is contradicted by its own `sourceRef`. The entry says OpenQASM 2.0 "cannot express real-time, measurement-driven branching (dynamic circuits)" and, in a misconception, "mid-circuit-measurement-driven control flow". Cross et al. say OpenQASM 2 has `if` statements that compare a classical register and conditionally run a single gate (pp. 10–11, 19), and print an OpenQASM 2 circuit that measures qubits and then conditions gates on the results (p. 21). What OpenQASM 2 lacks is loops, `else`, blocks of several instructions and classical computation (pp. 19–20). The QIR Alliance adopters and the vendor-format sentence were not checked. |
| `quantum_stack_layers` (was under "Pending full read") | OpenQASM 3 was read in full, and it does describe levels from algorithm to pulses. But the entry, added alone on top of the 24, makes `tests/test_kb_wiki.py` fail: for "what does measurement do to a qubit" the top page becomes `superposition` instead of `qubit`. The pin was not changed. |
| `spectroscopy`, `t1_t2_coherence` | Their production files changed on 2026-12-26 (evidence notes only), so they were tested again. Each still fails the same pinned query ranking. |

The same test was run for every production entry that meets the schema gates and was not held with an
unchanged file: 20 entries, each alone on top of the 24. 4 pass (`transpilation`, `qasm_qir`,
`mid_circuit_measurement`, `pulse_optimization`). 13 fail the pinned query ranking only: `calibration`,
`drag_pulse`, `fast_feedback_fpga`, `gate_fidelity`, `leakage`, `lindblad_equation`, `microwave_pulse`,
`native_gates`, `quantum_stack_layers`, `qubit_routing`, `randomized_benchmarking`, `spectroscopy`,
`t1_t2_coherence`. 2 fail the ranking and the wiki lint: `hybrid_quantum_classical`, `topological_qubit`.
1 fails the lint only: `solver_cross_validation`. So one pinned query now blocks 15 of the 20, and
whether to keep it as it is remains a decision for the owner.

Still held, production files unchanged since: `post_quantum_migration`, `logical_qubit`, `basis_state`,
`rabi_oscillation`.

### Next candidates (2): pass every gate and test, not cross-checked yet

| Entry | What is missing |
|---|---|
| `mid_circuit_measurement` | Sources for the latency figures, for "many 2024–2025 commercial machines" lacking QND readout by default, and for the 28 % reduction in two-qubit gates. OpenQASM 3 and MERA were read in full today. |
| `pulse_optimization` | Khaneja et al. 2005 (its `sourceRef`), a source on automatic differentiation for pulses, and the GradPulse repository. None was opened today. |

### Newer literature found, citation only

Nothing below is in an entry. Status is as seen on 2026-12-26.

| Item | Status | What it states | How it was read |
|---|---|---|---|
| Zhong et al., MERA, arXiv:2511.10921v2 (2026-10-23) | accepted at ICCAD 2026 (arXiv page and paper; no Crossref record for its DOI yet) | Mid-circuit measurement error per qubit 0.05–42.58 % (mean 3.42 %) on a 127-qubit IBM Eagle and 0–14.04 % (mean 1.19 %) on a 156-qubit Heron; average fidelity 24.94 % (repeat-until-success) and 80.48 % (qubit reuse, QASMBench) higher than Qiskit level 3 in simulation | in full, stored in [literature/zhong-2026-mera.txt](literature/zhong-2026-mera.txt) |
| Wang, Gupta et al., "Automating Coherent-Error Compensation with a Learned Quantum Compiler", arXiv:2612.41425v1 (2026-12-24) | preprint | Learned compiler on three IBM Heron r2 processors: mean residual infidelity 1.7 to 3.0 times lower than without correction on 32 held-out 11-qubit circuits per device | abstract only |
| Stephen, Hart et al., "Experimental advantages from tunable space-time tradeoffs in quantum circuits", arXiv:2612.27216v1 (2026-12-16) | preprint | On a 98-qubit trapped-ion processor, 8 ancilla qubits with mid-circuit measurement halve the runtime and the error per step of 64-qubit circuits | abstract, and the Quantinuum post of 2026-12-17 |
| "A code-agnostic streaming AI decoder for real-time quantum error correction", arXiv:2612.33981v1 (2026-12-21) | preprint, simulation | 3.9 to 18.3 µs per round for surface, colour and bivariate bicycle codes on one GPU | abstract only |
| IBM Kookaburra (dated sentence in `qldpc_codes`) | roadmap page opened | ibm.com/roadmaps/quantum still names Kookaburra under 2026 and Starling for 2029; no delivery announcement found. The entry is not contradicted | passages of the IBM page; search summary |
| Magic state cultivation proposal, arXiv:2409.17595 (dated sentence in `magic_states`) | preprint | still v1 without a journal reference; the entry is not contradicted | arXiv abstract page |
| FIPS 206 (FN-DSA) and HQC (dated sentence in `ml_kem`) | not published | CSRC (page updated 2026-12-14): standardization of Falcon and HQC is under way; the entry is not contradicted | passages of the CSRC project page; search summary |

### Not opened

The Leanpub book; the ACM versions of OpenQASM 3 and SABRE (Crossref records only); MIT, Stanford,
Harvard and Caltech (no course page on transpilation was found in one search, and none was opened).
The arXiv API answered 429 twice, so new papers were found in arXiv's quant-ph listing for
2026-12-21 to 2026-12-25 (725 titles) and by web search. The IBM newsroom address tried returned 404;
the PR Newswire copy of the release was read instead.

### Update, 2026-12-27: `qasm_qir` corrected in the product KB

On the owner's instruction the statement listed under "Held / needs owner" was corrected in the
production text in 7 languages (grade, `sourceRef`, `asOfDate` and `verifiedBy` unchanged).

- `qasm_qir` now says that OpenQASM 2.0 has an `if` that compares a classical register with a number and
  runs a single gate, and that it lacks `else`, loops, branches of several instructions and real-time
  classical computation (Cross et al., pp. 10–11 and 19–21). The analogy, a misconception, a takeaway
  and the first question were corrected in the same way.
- The entry was not added here. Tried on top of the 25 entries, it passes the wiki gate in all 7 locales
  and every test. Its other statements (that this limit made the format fragment, the QIR Alliance and
  its adopters, vendor formats, MLIR) have not been compared with sources yet, so it joins the next
  candidates.
- The corrected translations were not reviewed by a native speaker (ROADMAP M3).
