"""C2 leaves reworked for variety and difficulty: every key is re-derived from the printed text with separate code."""

import itertools
import random
import re

import pytest
from app.generators.analytical import inference as I
from app.generators.numerical.helpers import FamilyGenerator
from app.validators.question import validate

GEN = FamilyGenerator()
LEAVES = [
    "C2/Propositions/Compound propositions",
    "C2/Logical equivalences/Contrapositive",
    "C2/Logical equivalences/Converse and inverse",
    "C2/Argument validity/Modus ponens",
    "C2/Argument validity/Modus tollens",
    "C2/Argument validity/Syllogisms",
]


def draws(leaf, d, n=250):
    return [GEN.generate(leaf, d, random.Random(s)) for s in range(n)]


def correct(q):
    return q.options[q.answer]


@pytest.mark.parametrize("leaf", LEAVES)
def test_valid_and_difficulty_changes_the_questions(leaf):
    for d in (1, 2, 3):
        for q in draws(leaf, d, 120):
            assert validate(q) == [], (leaf, q.stem, validate(q))
    h1 = {q.content_hash() for q in draws(leaf, 1)}
    h3 = {q.content_hash() for q in draws(leaf, 3)}
    assert len(h1 & h3) / min(len(h1), len(h3)) < 0.5
    assert len(h1 | h3 | {q.content_hash() for q in draws(leaf, 2)}) >= 100


# ---- conditionals: read the statement back into (p, q) whatever its wording, then rebuild the four forms ----
def read_conditional(text):
    t = text.strip().rstrip(".")
    m = re.fullmatch(r"If (.+?), then (.+)", t)
    if m:
        return m[1], m[2]
    m = re.fullmatch(r"Whenever (.+?), (.+)", t)
    if m:
        return m[1], m[2]
    m = re.fullmatch(r"(.+?) only if (.+)", t)
    if m:
        return m[1][0].lower() + m[1][1:], m[2]
    m = re.fullmatch(r"(.+?) if (.+)", t)
    return m[2], m[1][0].lower() + m[1][1:]


def neg_sets(pair_lists):
    """Every sentence maps to the set of sentences that negate it (curated pairs and the atom pairs both count)."""
    neg = {}

    def link(a, b):
        neg.setdefault(a.lower(), set()).add(b.lower())
        neg.setdefault(b.lower(), set()).add(a.lower())

    for pl in pair_lists:
        for p, q, np_, nq in pl:
            link(p, np_)
            link(q, nq)
    for pos, n in I.ATOMS:
        link(pos, n)
    return neg


def test_conditional_forms_recomputed_for_every_wording():
    from app.generators.analytical.logic import PHRASES

    neg = neg_sets([PHRASES])
    styles = set()
    for leaf, targets in (
        ("C2/Logical equivalences/Contrapositive", ["contrapositive"]),
        ("C2/Logical equivalences/Converse and inverse", ["converse", "inverse"]),
    ):
        for d in (1, 2, 3):
            for q in draws(leaf, d):
                shown = re.search(r"“(.+)”", q.stem)[1]
                p, c = (x.lower() for x in read_conditional(shown))
                target = re.search(r"the (contrapositive|converse|inverse) of", q.stem)[1]
                assert target in targets
                got = read_conditional(correct(q))
                got = tuple(x.lower() for x in got)
                if target == "converse":
                    assert got == (c, p), (q.stem, correct(q))
                elif target == "inverse":
                    assert got[0] in neg[p] and got[1] in neg[c], (q.stem, correct(q))
                else:
                    assert got[0] in neg[c] and got[1] in neg[p], (q.stem, correct(q))
                assert len(set(q.options)) == 4
                styles.add(
                    "std"
                    if shown.startswith("If ")
                    else "whenever"
                    if shown.startswith("Whenever")
                    else "only if"
                    if " only if " in shown
                    else "if"
                )
    assert styles == {"std", "whenever", "only if", "if"}


# ---- modus ponens and tollens: truth table over the two atoms, with every extra premise treated as unrelated ----
def test_modus_ponens_and_tollens_recomputed():
    from app.generators.analytical.logic import CPAIRS

    neg = neg_sets([CPAIRS])

    def val(sentence, p, c, w):
        """truth of a sentence in world w = (p, c); None when it says nothing about p or c"""
        if sentence == p:
            return w[0]
        if sentence == c:
            return w[1]
        if sentence in neg[p]:
            return not w[0]
        if sentence in neg[c]:
            return not w[1]
        return None

    for leaf in ("C2/Argument validity/Modus ponens", "C2/Argument validity/Modus tollens"):
        for d in (1, 2, 3):
            for q in draws(leaf, d):
                body = re.fullmatch(
                    r"Premises: (.+?) (Which conclusion follows necessarily\?|What can be validly concluded\?|Which statement must be true\?)",
                    q.stem,
                )[1]
                sentences = re.findall(r"(?:Whenever|If)[^.]*\.|[A-Z][^.]*\.", body)
                assert " ".join(sentences) == body
                conds = [s for s in sentences if s.startswith(("If ", "Whenever ")) or " only if " in s or " if " in s]
                assert len(conds) == 1, q.stem
                p, c = (x.lower() for x in read_conditional(conds[0]))
                facts = [s.rstrip(".").lower() for s in sentences if s != conds[0]]
                worlds = [
                    w
                    for w in itertools.product((True, False), repeat=2)
                    if ((not w[0]) or w[1]) and all(val(f, p, c, w) in (True, None) for f in facts)
                ]
                assert worlds, q.stem
                for o in q.options:
                    if o == "No conclusion follows.":
                        continue
                    o_low = o.rstrip(".").lower()
                    verdicts = [val(o_low, p, c, w) for w in worlds]
                    holds = all(v is True for v in verdicts)
                    assert holds == (o == correct(q)), (q.stem, o, correct(q))
                if correct(q) != "No conclusion follows.":
                    assert any(val(correct(q).rstrip(".").lower(), p, c, w) is not None for w in worlds)


# ---- compound propositions ----
def classify(text):
    t = text.strip()
    if t.startswith(("It is not true that", "It is false that")):
        return "negation"
    if " if and only if " in t or " exactly when " in t or " precisely when " in t:
        return "biconditional"
    if t.startswith("If ") or " only if " in t or " provided that " in t:
        return "conditional"
    if t.startswith(("Either ", "At least one of these")) or " or " in t:
        return "disjunction"
    if t.startswith("Both ") or " and " in t or ", but " in t:
        return "conjunction"
    raise AssertionError(t)


def test_compound_kind_recomputed():
    seen = {1: set(), 2: set(), 3: set()}
    for d in (1, 2, 3):
        for q in draws("C2/Propositions/Compound propositions", d):
            text = re.search(r"“(.+)” What kind", q.stem)[1]
            assert classify(text) == correct(q), (text, correct(q))
            assert len(set(q.options)) == 4
            seen[d].add(correct(q))
            if d == 1:
                assert "negation" not in q.options
    assert seen[1] == {"conjunction", "disjunction", "conditional", "biconditional"}
    assert "negation" in seen[2] and "negation" in seen[3]


# ---- syllogisms at difficulty 3: separate set-based check ----
def holds(form, X, Y):
    return {"A": X <= Y, "E": not (X & Y), "I": bool(X & Y), "O": bool(X - Y)}[form]


def read_stmt(text):
    m = re.fullmatch(r"(All|No|Some) (.+?) are (not )?(.+)\.", text)
    return ({"All": "A", "No": "E"}.get(m[1]) or ("O" if m[3] else "I")), m[2], m[4]


def follows(prem, concl, terms):
    for chosen in itertools.product((False, True), repeat=8):
        els = [e for e in range(8) if chosen[e]]
        sets = {t: {e for e in els if e >> i & 1} for i, t in enumerate(terms)}
        if all(holds(f, sets[a], sets[b]) for f, a, b in prem) and not holds(concl[0], sets[concl[1]], sets[concl[2]]):
            return False
    return True


def test_syllogisms_at_every_difficulty_recomputed():
    outcomes = set()
    for d in (1, 2, 3):
        for q in draws("C2/Argument validity/Syllogisms", d):
            prem_text = re.fullmatch(r"Premises: (.+?) Which conclusion follows necessarily\?", q.stem)[1]
            prem = [read_stmt(x.strip()) for x in re.findall(r"[^.]+\.", prem_text)]
            assert len(prem) == 2
            terms = list(dict.fromkeys(t for _, a, b in prem for t in (a, b)))
            assert len(terms) == 3
            options = [o for o in q.options if o != I.NONE_OPT]
            valid = [o for o in options if follows(prem, read_stmt(o), terms)]
            if correct(q) == I.NONE_OPT:
                assert valid == [], (q.stem, valid)
                outcomes.add("none")
            else:
                assert valid == [correct(q)], (q.stem, valid, correct(q))
                outcomes.add("some")
    assert outcomes == {"none", "some"}
