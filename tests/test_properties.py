#!/usr/bin/env python3
"""Property tests, invariants and pinned counterexamples (zero-dependency).

Three kinds of check, kept apart on purpose (docs/INVARIANTS.md has the table):

  A. equivalence  the cached regex tokenizer equals the original per-character
                  tokenizer on random Unicode text and on every fixture text
  B. bug -> property  one property per entry under "Fixed" in CHANGELOG.md, so
                  the bug cannot return for any input of that shape, not only
                  for the one example that was fixed
  C. invariant    laws the code relies on without saying so. "proved" here
                  means: a written argument in docs/INVARIANTS.md plus an
                  exhaustive check over a bounded domain or a seeded random
                  search. No proof assistant was used.
  D. counterexample  an invariant one would expect that does NOT hold. Each is
                  pinned: the check asserts the counterexample still
                  reproduces. If a change makes one pass, move it to section C.

Random generators are seeded, so every run checks the same cases.
"""
from __future__ import annotations

import contextlib
import io
import itertools
import json
import random
import sys
import tempfile
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "reference"))
sys.path.insert(0, str(REPO))

import dimensions_v1 as dv  # noqa: E402
import provenance_v1 as pv  # noqa: E402
import score_v0 as s  # noqa: E402
from reference.kb_wiki import KBWiki  # noqa: E402

KB_DIR = REPO / "fixtures" / "kb-examples"
SAMPLES = sorted((REPO / "fixtures" / "samples").glob("*.json"))
TIERS = {s.TIER_VERIFIED, s.TIER_VALIDATED, s.TIER_LOW_CONFIDENCE, s.TIER_NO_KB}

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


# ── generators ───────────────────────────────────────────────────────────────

_LATIN = ["qubit", "state", "measure", "phase", "gate", "Hadamard", "É", "état", "größe",
          "niño", "ψ⟩", "|0⟩", "=", "+", "1/√2", "α|0⟩+β|1⟩", "x", "Qubit,", "state."]
_HANGUL = ["큐비트", "상태는", "측정", "얽힘을", "않습니다"]
_CJK_POOLS = ["ぁあいうえおかきくけこ", "アイウエオカキクケコー", "㐀㐁㐂㐃", "量子状態測定重畳干渉位相", "豈更車"]
_SPACES = [" ", "  ", "\n", "\t", "\u00a0", "\u3000", " \n "]
_ODD = ["\u200b", "𠀀", "ｶﾅ", "々", "ı", "İ", "ß", "e\u0301", "🙂", "", "。", "！", "?"]


def rand_cjk(rng: random.Random, lo: int = 1, hi: int = 9) -> str:
    pool = rng.choice(_CJK_POOLS)
    return "".join(rng.choice(pool) for _ in range(rng.randint(lo, hi)))


def rand_text(rng: random.Random, max_parts: int = 14) -> str:
    out = []
    for _ in range(rng.randint(0, max_parts)):
        kind = rng.random()
        if kind < 0.40:
            out.append(rng.choice(_LATIN))
        elif kind < 0.55:
            out.append(rng.choice(_HANGUL))
        elif kind < 0.80:
            out.append(rand_cjk(rng))
        elif kind < 0.90:
            out.append(rng.choice(_ODD))
        else:
            out.append("".join(chr(rng.randint(0x20, 0x2FFF)) for _ in range(rng.randint(1, 4))))
        if rng.random() < 0.75:
            out.append(rng.choice(_SPACES))
    return "".join(out)


def fixture_texts() -> list[str]:
    texts: list[str] = []

    def walk(x):
        if isinstance(x, str):
            texts.append(x)
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    for path in list(SAMPLES) + sorted(KB_DIR.glob("*.json")):
        walk(json.loads(path.read_text(encoding="utf-8")))
    return texts


def all_claims() -> dict:
    """Every forbidden claim shipped in the sample fixtures, per locale."""
    out = {loc: [] for loc in s.LOCALES}
    for path in SAMPLES:
        for item in json.loads(path.read_text(encoding="utf-8"))["items"]:
            fc = item.get("forbidden_claims") or {}
            per = fc if isinstance(fc, dict) else {"en": fc}
            for loc, claims in per.items():
                for c in claims or []:
                    if c not in out[loc]:
                        out[loc].append(c)
    return out


# ── A. equivalence: the fast tokenizer is the original tokenizer ─────────────

def _tokenize_original(text: str) -> set:
    """The tokenizer as shipped up to 0.9.0 (per-character range test +
    itertools.groupby). Kept here as the oracle for the faster one."""
    def is_cjk(ch: str) -> bool:
        cp = ord(ch)
        return any(lo <= cp <= hi for lo, hi in s._CJK_RANGES)

    tokens: set = set()
    for chunk in text.casefold().split():
        for cjk, run in itertools.groupby(chunk, key=is_cjk):
            seg = "".join(run)
            if cjk:
                if len(seg) == 1:
                    tokens.add(seg)
                else:
                    tokens.update(seg[i:i + 2] for i in range(len(seg) - 1))
            else:
                tokens.add(seg)
    return tokens


def equivalence_tests() -> None:
    rng = random.Random(20261221)
    bad = None
    for _ in range(20000):
        t = rand_text(rng)
        if s.tokenize_v0(t) != _tokenize_original(t):
            bad = t
            break
    check(bad is None, f"A1 tokenizer differs from the original on random text: {bad!r}")
    texts = fixture_texts()
    diff = [t[:40] for t in texts if s.tokenize_v0(t) != _tokenize_original(t)]
    check(not diff, f"A2 tokenizer differs from the original on fixture texts: {diff[:3]}")
    check(len(texts) > 3000, f"A2 expected thousands of fixture texts, got {len(texts)}")
    # A3: every code point at and next to each range boundary, alone and in a run
    edge = sorted({cp + d for lo, hi in s._CJK_RANGES for cp in (lo, hi) for d in (-1, 0, 1)})
    for cp in edge:
        for t in (chr(cp), "a" + chr(cp) + "b", chr(cp) * 3, "量" + chr(cp) + "子"):
            if s.tokenize_v0(t) != _tokenize_original(t):
                check(False, f"A3 boundary U+{cp:04X} differs on {t!r}")
    # A4: the cache must not leak a caller's mutation into the next call
    first = s.tokenize_v0("alpha beta 量子状態")
    first.add("poison")
    first.clear()
    check(s.tokenize_v0("alpha beta 量子状態") == {"alpha", "beta", "量子", "子状", "状態"},
          "A4 mutating a returned token set changed a later result (cache leak)")
    check(isinstance(s.tokenize_v0("x"), set), "A4 tokenize_v0 must return a mutable set")


# ── B. one property per fixed bug (CHANGELOG.md, sections 'Fixed') ───────────

def _one_sentence(text: str) -> bool:
    return not any(ch in s._SENTENCE_ENDS for ch in text.rstrip("".join(s._SENTENCE_ENDS)))


def bug_properties() -> None:
    rng = random.Random(719)
    claims = all_claims()

    # B1 [0.2.0] whitespace splitting collapsed ja/zh text to ~1 pseudo-token.
    # Property: an unspaced-CJK run of n >= 2 characters yields exactly its
    # character bigrams, never the run as one token; two runs with no character
    # in common have overlap 0 whatever ASCII symbols surround them.
    for _ in range(3000):
        run = rand_cjk(rng, 2, 12)
        want = {run[i:i + 2] for i in range(len(run) - 1)}
        got = s.tokenize_v0(run)
        if got != want or (len(run) > 2 and run in got):
            check(False, f"B1 CJK run {run!r} tokenized to {got}")
            break
    a, b = "量子状態の測定", "あいうえおかきく"
    check(s.one_sided_overlap(a, b) == 0.0 and s.one_sided_overlap(a + " = +", b + " = +") < 1.0,
          "B1 unrelated CJK sentences must not match (the old scores rested on '=' and '+')")
    check(len(s.tokenize_v0(a)) >= 6, "B1 a 7-character CJK sentence must give several tokens")

    # B2 [0.2.0] the en-only gate was inert for 6 of 7 locales.
    # Property: in every locale, every shipped claim stated as its own sentence
    # fires; a locale absent from the map never fires; a legacy list is en-only.
    for loc in s.LOCALES:
        check(len(claims[loc]) >= 10, f"B2 expected shipped claims for {loc}")
        for c in claims[loc]:
            if s._mentions_only(c, loc):
                continue
            check(s.asserts_forbidden_claim(c, {loc: [c]}, loc) == c,
                  f"B2 [{loc}] a claim stated verbatim must fire: {c[:40]!r}")
            other = next(x for x in s.LOCALES if x != loc)
            check(s.asserts_forbidden_claim(c, {other: [c]}, loc) is None,
                  f"B2 [{loc}] a claim filed under {other} only must not fire")
            if loc != "en":
                check(s.asserts_forbidden_claim(c, [c], loc) is None,
                      f"B2 [{loc}] a legacy en-only list must not apply")
    check(len({len(claims[loc]) for loc in s.LOCALES if loc != "en"}) == 1,
          "B2 the six non-en locales must carry the same number of claims")

    # B3 [0.2.0] direction-awareness: denials and warnings must not fire,
    # echoed negative claims must. Random en claims from a cue-free vocabulary.
    vocab = ["entanglement", "transmits", "information", "faster", "than", "light", "qubits",
             "store", "every", "answer", "at", "once", "grover", "solves", "problems", "instantly"]
    for _ in range(2000):
        c = " ".join(rng.sample(vocab, rng.randint(4, 8)))
        fc = {"en": [c]}
        if s.asserts_forbidden_claim(c.capitalize() + ".", fc, "en") != c:
            check(False, f"B3 plain assertion must fire: {c!r}")
            break
        if s.asserts_forbidden_claim(f"It is not true that {c}.", fc, "en") is not None:
            check(False, f"B3 denial must not fire: {c!r}")
            break
        if s.asserts_forbidden_claim(f"A common misconception is that {c}.", fc, "en") is not None:
            check(False, f"B3 warning frame must not fire: {c!r}")
            break
        neg = "no " + c
        if s.asserts_forbidden_claim(neg.capitalize() + ".", {"en": [neg]}, "en") != neg:
            check(False, f"B3 an echoed negative claim must fire (pseudo-negation): {neg!r}")
            break

    # B4 [0.2.0] flagged answers were display-only. Property: gated_tier never
    # returns aiValidatedAgainstKB together with a flagged claim, changes
    # nothing else, and the three modules report the same tier.
    for _ in range(3000):
        kb = rand_text(rng) if rng.random() < 0.9 else None
        ans = rand_text(rng) if rng.random() < 0.7 else (kb or "")
        fcs = [" ".join(rand_text(rng, 4).split()) for _ in range(rng.randint(0, 3))]
        tier, score, flagged = s.gated_tier(kb, ans, fcs, "en")
        base_tier, base_score = s.classify(kb, ans)
        ok = (tier in TIERS and score == base_score
              and not (flagged and tier == s.TIER_VALIDATED)
              and (tier == base_tier or (flagged and base_tier == s.TIER_VALIDATED
                                         and tier == s.TIER_LOW_CONFIDENCE))
              and (kb is not None or tier == s.TIER_NO_KB)
              and flagged == s.asserts_forbidden_claim(ans, fcs, "en"))
        if not ok:
            check(False, f"B4 gate precedence broken for kb={kb!r} ans={ans!r} claims={fcs!r}")
            break
        if pv.provenance(kb, ans, "en", fcs)["tier"] != tier:
            check(False, f"B4 provenance tier differs from gated_tier for ans={ans!r}")
            break
    for path in SAMPLES:
        items = s.load_fixture(path)
        for loc in s.LOCALES:
            kb = s.load_kb(KB_DIR, loc)
            for it in items:
                ans = it["ai_explanations"].get(loc) or it["ai_explanations"]["en"]
                kbt = kb.get(it.get("kb_concept_id") or "")
                fc = it.get("forbidden_claims", [])
                t, _, fl = s.gated_tier(kbt, ans, fc, loc)
                r = pv.provenance(kbt, ans, loc, fc)
                check(r["tier"] == t and r["blocked_claim"] == fl and not (fl and t == s.TIER_VALIDATED),
                      f"B4 {it['id']} [{loc}] tier/flag disagree between modules")

    # B5 [0.2.0] verifiedKnowledgeBase was unreachable. Property: the KB text
    # with any outer whitespace is verified with score 1.0; any strict superset
    # answer reaches overlap 1.0 and is NOT verified.
    for _ in range(2000):
        kb = rand_text(rng)
        if not kb.strip():
            continue
        pad1, pad2 = rng.choice(_SPACES), rng.choice(_SPACES)
        if s.classify(kb, pad1 + kb + pad2) != (s.TIER_VERIFIED, 1.0):
            check(False, f"B5 padded verbatim KB text must be verified: {kb!r}")
            break
        tier, score = s.classify(kb, kb + " zusatz")
        if s.tokenize_v0(kb) and not (tier == s.TIER_VALIDATED and score == 1.0):
            check(False, f"B5 a superset answer must be validated at 1.0, not verified: {kb!r}")
            break

    # B6 [0.2.0] robustness: malformed fixtures must give one stderr line and
    # exit code 1, never a traceback. Fuzzed JSON shapes through all three CLIs.
    robustness_properties(rng)

    # B7 [0.5.1] ko '아닙' and de ' nicht,' were missing from the negation cues.
    # Property: the most natural ko and de denial of every shipped claim that
    # is itself positive is not scored as an assertion.
    for c in claims["ko"]:
        if s._denies(c, "ko") or s._mentions_only(c, "ko") or not _one_sentence(c):
            continue
        deny = c.rstrip(".。") + "는 것은 사실이 아닙니다."
        check(s.asserts_forbidden_claim(deny, {"ko": [c]}, "ko") is None,
              f"B7 [ko] '아닙니다' denial scored as assertion: {c[:30]!r}")
    for c in claims["de"]:
        if s._denies(c, "de") or s._mentions_only(c, "de") or not _one_sentence(c):
            continue
        deny = "Das bedeutet nicht, dass gilt: " + c.rstrip(".") + "."
        check(s.asserts_forbidden_claim(deny, {"de": [c]}, "de") is None,
              f"B7 [de] 'nicht, dass' denial scored as assertion: {c[:30]!r}")
    check("아닙" in s._NEGATION_CUES["ko"] and " nicht," in s._NEGATION_CUES["de"],
          "B7 the 0.5.1 cues must stay in the cue lists")

    # B8 [0.2.0, fixtures] stub translations let a wrong answer validate on
    # stopwords. Property on the data: every locale of every KB entry reaches
    # the documented share of the en text, so no denominator is a stub.
    floors = {"es": 0.50, "fr": 0.50, "de": 0.50, "ko": 0.40, "ja": 0.25, "zh-Hans": 0.18}
    for cid, e in dv.load_kb_entries(KB_DIR).items():
        tr = e.get("translations", {})
        en = len((tr.get("en") or {}).get("detailedExplanation", ""))
        for loc, floor in floors.items():
            n = len((tr.get(loc) or {}).get("detailedExplanation", ""))
            check(en > 0 and n / en >= floor, f"B8 {cid} [{loc}] below the parity floor ({n}/{en})")
            check(len(s.tokenize_v0((tr.get(loc) or {}).get("detailedExplanation", ""))) >= 30,
                  f"B8 {cid} [{loc}] KB text has fewer than 30 tokens (stub denominator)")

    # B9 [0.9.0] CI ran nothing because 'ubuntu-latest' moved. Property: no
    # floating runner label, and every zero-dependency test file is a CI step.
    ci = (REPO / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    runners = [ln.split(":", 1)[1].strip() for ln in ci.splitlines() if ln.strip().startswith("runs-on:")]
    check(runners and not any("latest" in r for r in runners),
          f"B9 CI must not use a floating '-latest' runner: {runners}")
    for t in sorted((REPO / "tests").glob("test_*.py")):
        if t.name != "test_nli.py":
            check(f"tests/{t.name}" in ci, f"B9 tests/{t.name} is not run by CI")


def _run_cli(module, argv: list) -> tuple:
    old = sys.argv
    sys.argv = argv
    out, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                rc = module.main()
            except SystemExit as e:
                rc = e.code
            except Exception as e:  # noqa: BLE001 - the property is "never raises"
                return "raised", f"{type(e).__name__}: {e}", ""
    finally:
        sys.argv = old
    return rc, out.getvalue(), err.getvalue()


def _rand_json(rng: random.Random, depth: int = 0):
    r = rng.random()
    if depth > 3 or r < 0.30:
        return rng.choice([None, True, 0, 5, 1.5, "", "x", "en", "qubit"])
    if r < 0.60:
        return [_rand_json(rng, depth + 1) for _ in range(rng.randint(0, 3))]
    keys = ["items", "id", "category", "expected_source", "ai_explanations", "forbidden_claims",
            "kb_concept_id", "en", "ko", "hard_step_concepts", "expected_flags"]
    return {k: _rand_json(rng, depth + 1) for k in rng.sample(keys, rng.randint(0, 6))}


def robustness_properties(rng: random.Random) -> None:
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "samples").mkdir()
        kb = root / "kb-examples"
        kb.mkdir()
        (kb / "tiny.json").write_text(json.dumps({"id": "tiny", "translations": {
            "en": {"detailedExplanation": "alpha beta gamma"},
            "ko": {"detailedExplanation": ""}, "ja": {}}}), encoding="utf-8")
        (kb / "empty.json").write_text(json.dumps({"id": "empty", "translations": {
            "en": {"detailedExplanation": ""}}}), encoding="utf-8")
        f = root / "samples" / "x.json"
        modules = (("score_v0", s), ("dimensions_v1", dv), ("provenance_v1", pv))

        shapes = [[], 5, "x", None, {"items": "abc"}, {"items": ["x"]}, {"items": [5]},
                  {"items": [{"id": "a"}]},
                  {"items": [{"id": "a", "category": "c", "expected_source": "x", "ai_explanations": None}]},
                  {"items": [{"id": "a", "category": "c", "expected_source": "x", "ai_explanations": {}}]},
                  {"items": [{"id": "a", "category": "c", "expected_source": "x",
                              "ai_explanations": {"en": 5}}]},
                  {"items": [{"id": "a", "category": "c", "expected_source": "x",
                              "ai_explanations": {"en": "t"}, "forbidden_claims": 5}]},
                  {"items": [{"id": "a", "category": "c", "expected_source": "x",
                              "ai_explanations": {"en": "t"}, "forbidden_claims": {"en": [5]}}]},
                  {"items": [{"id": "a", "category": "c", "expected_source": "x",
                              "ai_explanations": {"en": "t"}, "kb_concept_id": ["q"]}]}]
        shapes += [_rand_json(rng) for _ in range(400)]
        shapes += [{"items": [_rand_json(rng) for _ in range(rng.randint(0, 3))]} for _ in range(400)]
        for shape in shapes:
            f.write_text(json.dumps(shape), encoding="utf-8")
            for name, mod in modules:
                rc, out, err = _run_cli(mod, [name, str(f)])
                if rc == "raised":
                    check(False, f"B6 {name} raised {out} on fixture {json.dumps(shape)[:120]}")
                    return
                if rc not in (0, 1) or "Traceback" in err or (rc == 1 and "error:" not in err):
                    check(False, f"B6 {name} rc={rc} err={err[:80]!r} on {json.dumps(shape)[:120]}")
                    return
        # not UTF-8, not JSON, missing file
        for raw in (b"\xff\xfe{\"items\": []}", b"{not json", b""):
            f.write_bytes(raw)
            for name, mod in modules:
                rc, out, err = _run_cli(mod, [name, str(f)])
                check(rc == 1 and err.startswith("error:") and err.count("\n") == 1,
                      f"B6 {name} on bytes {raw[:12]!r}: rc={rc} err={err[:80]!r}")
        for name, mod in modules:
            rc, out, err = _run_cli(mod, [name, str(root / "samples" / "missing.json")])
            check(rc == 1 and err.startswith("error:"), f"B6 {name} on a missing file: rc={rc}")

        # a valid fixture: every item appears once, the summary line is right,
        # a KB entry below MIN_KB_TOKENS is reported, and no row loses its last column
        items = [{"id": f"T{i:02d}", "category": "c", "expected_source": s.TIER_LOW_CONFIDENCE,
                  "kb_concept_id": "tiny", "ai_explanations": {"en": "delta epsilon alpha"},
                  "forbidden_claims": ["delta epsilon alpha"]} for i in range(1, 6)]
        f.write_text(json.dumps({"items": items}), encoding="utf-8")
        rc, out, err = _run_cli(s, ["score_v0", str(f)])
        check(rc == 0 and all(out.count(f"T{i:02d}") == 1 for i in range(1, 6)),
              "B6 every item must be printed exactly once")
        check("tier agreement with ground truth: 5/5 = 1.0000" in out, "B6 summary line wrong")
        check(out.count("BLOCKED: delta epsilon alpha") == 5,
              "B6 the 7th column (gate flags) must be printed for every flagged row")
        check(err.count("fewer than 5 tokens") == 5, "B6 small-KB-denominator warning missing")

    # per-field locale fallback (never a silent drop, never a silent fallback)
    with tempfile.TemporaryDirectory() as d:
        kb = Path(d)
        for i in range(60):
            tr = {"en": {"detailedExplanation": rng.choice(["", "en text %d" % i])}}
            for loc in s.LOCALES[1:]:
                kind = rng.random()
                if kind < 0.3:
                    tr[loc] = {"detailedExplanation": f"{loc} text {i}"}
                elif kind < 0.6:
                    tr[loc] = {"detailedExplanation": ""}
                elif kind < 0.8:
                    tr[loc] = {}
            (kb / f"e{i:02d}.json").write_text(json.dumps({"id": f"e{i:02d}", "translations": tr}),
                                               encoding="utf-8")
        for loc in s.LOCALES:
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                got = s.load_kb(kb, loc, warn=True)
            for i in range(60):
                e = json.loads((kb / f"e{i:02d}.json").read_text(encoding="utf-8"))["translations"]
                own = (e.get(loc) or {}).get("detailedExplanation", "")
                en = e["en"]["detailedExplanation"]
                want = own or en or None
                check(got.get(f"e{i:02d}") == want, f"B6 load_kb [{loc}] e{i:02d}: {got.get(f'e{i:02d}')!r}")
                fell_back = (not own) and bool(en) and loc != "en"
                check((f"'e{i:02d}'" in err.getvalue()) == fell_back,
                      f"B6 load_kb [{loc}] e{i:02d}: fallback warning wrong")


# ── C. invariants that hold (argument in docs/INVARIANTS.md) ─────────────────

def invariants() -> None:
    rng = random.Random(1221)
    T = s.tokenize_v0

    # I1 0 <= overlap <= 1; I2 overlap(x, x) = 1 when x has a token, else 0
    # I3 tokens(a + ws + b) = tokens(a) | tokens(b)   (union law)
    # I4 so appending text after whitespace never lowers the overlap
    # I5 tokens depend only on the whitespace-split chunks: order, repetition
    #    and the kind of whitespace do not matter
    for _ in range(6000):
        a, b, kb = rand_text(rng), rand_text(rng), rand_text(rng)
        ws = rng.choice(_SPACES)
        o = s.one_sided_overlap(kb, a)
        if not 0.0 <= o <= 1.0:
            check(False, f"I1 overlap out of range: {o}")
            break
        if s.one_sided_overlap(a, a) != (1.0 if T(a) else 0.0):
            check(False, f"I2 self-overlap wrong for {a!r}")
            break
        if T(a + ws + b) != T(a) | T(b):
            check(False, f"I3 union law fails for {a!r} + {ws!r} + {b!r}")
            break
        if s.one_sided_overlap(kb, a + ws + b) < o:
            check(False, f"I4 appending after whitespace lowered the overlap: {a!r} {b!r}")
            break
        chunks = a.split()
        rng.shuffle(chunks)
        if T(rng.choice(_SPACES).join(chunks + chunks[:2])) != T(a):
            check(False, f"I5 token set changed under reorder/repeat/whitespace: {a!r}")
            break

    # I6 threshold comparisons are exact. For every |KB| = n up to 3000 the
    # smallest k with k/n >= th in floating point is ceil(th*n) in exact
    # integer arithmetic, for th = 0.30, 0.60 and 0.85.
    for th, num, den in ((s.THRESHOLD, 3, 10), (s.FORBIDDEN_ASSERT_THRESHOLD, 3, 5),
                         (s.ATTRIBUTION_OVERLAP, 17, 20)):
        for n in range(1, 3001):
            k = -(-num * n // den)                      # ceil(num*n/den), integers only
            if not (k / n >= th) or (k >= 1 and (k - 1) / n >= th):
                check(False, f"I6 float threshold {th} is off at k={k}, n={n}")
                break

    # I7 classify is total and consistent: tier in the four tiers; no-KB iff
    #    kb is None; verified => score 1.0 and stripped equality; validated iff
    #    score >= 0.30 (when not verified); score equals one_sided_overlap.
    # I8 attribution_required => tier validated and score >= 0.85
    for _ in range(6000):
        kb = rand_text(rng) if rng.random() < 0.9 else None
        ans = rand_text(rng) if rng.random() < 0.8 else (kb or "")
        tier, score = s.classify(kb, ans)
        ok = tier in TIERS and (tier == s.TIER_NO_KB) == (kb is None)
        if kb is not None:
            verbatim = ans.strip() == kb.strip()
            ok = ok and (tier == s.TIER_VERIFIED) == verbatim
            if verbatim:
                ok = ok and score == 1.0
            else:
                ok = ok and score == s.one_sided_overlap(kb, ans) \
                    and (tier == s.TIER_VALIDATED) == (score >= s.THRESHOLD)
        if not ok:
            check(False, f"I7 classify inconsistent for kb={kb!r} ans={ans!r}: {tier}, {score}")
            break
        if s.attribution_required(tier, score) and not (tier == s.TIER_VALIDATED and score >= 0.85):
            check(False, "I8 attribution flag outside the validated tier")
            break

    # I9 the sentence splitter loses nothing: its pieces, concatenated, equal
    #    the text without whitespace; no piece is empty; each piece ends at most
    #    once on a sentence-end character that is its last character.
    for _ in range(4000):
        t = rand_text(rng)
        parts = s._sentences(t)
        if "".join("".join(p.split()) for p in parts) != "".join(t.split()) or not all(parts):
            check(False, f"I9 sentence splitter lost or invented text: {t!r}")
            break
        if any(ch in s._SENTENCE_ENDS for p in parts for ch in p[:-1]):
            check(False, f"I9 a sentence contains an inner sentence end: {t!r}")
            break

    # I10 the gate result does not depend on the other claims in the list:
    #     it is the first claim, in list order, that fires on its own.
    for _ in range(3000):
        ans = rand_text(rng)
        fcs = [" ".join(rand_text(rng, 4).split()) for _ in range(rng.randint(0, 4))]
        alone = [c for c in fcs if s.asserts_forbidden_claim(ans, [c], "en") == c]
        if s.asserts_forbidden_claim(ans, fcs, "en") != (alone[0] if alone else None):
            check(False, f"I10 gate depends on claim order beyond 'first that fires': {fcs!r}")
            break

    # I11 the gate is total: any text, any claims, any locale (known or not)
    for _ in range(2000):
        loc = rng.choice(s.LOCALES + ["xx", ""])
        r = s.asserts_forbidden_claim(rand_text(rng), {loc: [rand_text(rng, 3), ""]}, loc)
        if r is not None and not isinstance(r, str):
            check(False, "I11 gate returned a non-claim")
            break

    # I12 KB wiki bookkeeping, all 7 locales: every concept is either accepted
    #     or queued, never both, never neither; a second build changes nothing
    #     (found false on 2026-12-21: 'accepted' doubled on a rebuild; fixed),
    #     and a rebuild keeps earlier proposal results.
    n = len(list(KB_DIR.glob("*.json")))
    for loc in s.LOCALES:
        kw = KBWiki(locale=loc, nli=False).build()
        acc = {r.candidate_id for r in kw.accepted}
        unv = {r.candidate_id for r in kw.unverified}
        check(len(acc) + len(unv) == n and not (acc & unv) and (acc | unv) == set(kw.entries),
              f"I12 [{loc}] accepted + queued must partition the {n} concepts")
        kw.propose("", None)                       # one queued proposal
        before = kw.counts()
        kw.build()
        check(kw.counts() == before, f"I12 [{loc}] a second build changed the counts")
        check(before["unverified_proposals"] == 1 and before["accepted"] + before["unverified_concepts"] == n,
              f"I12 [{loc}] counts must separate concepts from proposals")


# ── D. expected invariants that do NOT hold (pinned counterexamples) ─────────

def counterexamples() -> None:
    nfd = lambda t: unicodedata.normalize("NFD", t)  # noqa: E731

    # X1 "the same text scores the same in any Unicode normalization form" — false.
    ko = "큐비트는 중첩 상태입니다"
    check(s.one_sided_overlap(ko, nfd(ko)) == 0.0, "X1 no longer reproduces (ko NFC vs NFD overlap)")
    fr = "état intriqué mesuré"
    check(s.one_sided_overlap(fr, nfd(fr)) == 0.0, "X1 no longer reproduces (fr NFC vs NFD overlap)")

    # X2 "a correct denial is never flagged" — false for NFD Korean: the cue
    # '않' is not a substring of decomposed jamo, so the denial is flagged.
    claim = "얽힘은 빛보다 빠르게 정보를 전송한다"
    deny = "얽힘은 빛보다 빠르게 정보를 전송하지 않습니다."
    check(s.asserts_forbidden_claim(deny, {"ko": [claim]}, "ko") is None, "X2 the NFC denial must pass")
    check(s.asserts_forbidden_claim(nfd(deny), {"ko": [nfd(claim)]}, "ko") == nfd(claim),
          "X2 no longer reproduces (NFD denial flagged as assertion)")

    # X3 "verifiedKnowledgeBase means a real KB text was served" — false for a
    # blank KB text: it has no tokens, yet equal blank strings are 'verified'.
    check(s.classify("  ", "") == (s.TIER_VERIFIED, 1.0), "X3 no longer reproduces (blank KB verified)")

    # X4 "adding text to an answer never lowers its overlap" — false without a
    # separating space: the last token changes ('state' -> 'states').
    check(s.one_sided_overlap("qubit state", "qubit state") == 1.0
          and s.one_sided_overlap("qubit state", "qubit states") == 0.5,
          "X4 no longer reproduces (suffix lowers overlap)")

    # X5 "scoring is case-insensitive" — false for the Turkish dotless i.
    check(s.tokenize_v0("ı") != s.tokenize_v0("ı".upper()), "X5 no longer reproduces (dotless i)")

    # X6 "whitespace separates tokens" — false for the zero-width space.
    check(s.tokenize_v0("qubit\u200bstate") == {"qubit\u200bstate"}, "X6 no longer reproduces (ZWSP)")

    # X7 "every unspaced CJK run becomes bigrams" — false outside the range
    # table: half-width katakana and Extension B stay one token; the iteration
    # mark 々 (present in 5 shipped fixtures) cuts a run in two.
    check(s.tokenize_v0("ｶﾀｶﾅ") == {"ｶﾀｶﾅ"}, "X7 no longer reproduces (half-width katakana)")
    check(s.tokenize_v0("𠀀𠀁𠀂") == {"𠀀𠀁𠀂"}, "X7 no longer reproduces (CJK Extension B)")
    check(s.tokenize_v0("人々の量子") == {"人", "々", "の量", "量子"}, "X7 no longer reproduces (々)")

    # X8 "verified = normalized string equality" — only outer whitespace is
    # normalized; one doubled inner space turns verified into validated.
    check(s.classify("a b c d e", "a  b c d e") == (s.TIER_VALIDATED, 1.0),
          "X8 no longer reproduces (inner whitespace)")

    # X9 "score_v0 and dimensions_v1 agree on the attribution flag" — false for
    # an answer that is flagged AND reproduces >= 0.85 of the KB: score_v0
    # decides on the demoted tier, dimensions_v1 on the raw classify() tier.
    kb = "alpha beta gamma delta epsilon zeta eta theta iota kappa"
    fc = ["alpha beta gamma delta epsilon"]
    tier, score, flagged = s.gated_tier(kb, kb + " extra.", fc, "en")
    entry = {"translations": {"en": {"detailedExplanation": kb}}}
    flags = dv.computed_flags({"forbidden_claims": fc}, kb + " extra.", entry, "en")
    check(flagged and not s.attribution_required(tier, score) and dv.FLAG_ATTRIBUTION in flags,
          "X9 no longer reproduces (attribution flag differs between modules)")

    # X10 "the KB text of one concept does not validate as an answer about
    # another concept" — false: lexical overlap between related entries.
    kb_en = s.load_kb(KB_DIR, "en")
    tier, score = s.classify(kb_en["measurement"], kb_en["qubit"])
    check(tier == s.TIER_VALIDATED and score >= s.THRESHOLD,
          "X10 no longer reproduces (qubit text validates against the measurement entry)")


def main() -> int:
    equivalence_tests()
    bug_properties()
    invariants()
    counterexamples()
    if failures:
        print("\nFAIL:")
        for f in failures[:40]:
            print(f"  - {f}")
        return 1
    print("all property checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
