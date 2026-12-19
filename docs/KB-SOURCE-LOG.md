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
