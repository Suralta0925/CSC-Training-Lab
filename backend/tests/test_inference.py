"""C5 inference: every key is re-derived with code written separately from the generators."""

import itertools
import random
import re

import pytest
from app.generators.analytical import inference as I
from app.generators.numerical.helpers import FAMILIES, FamilyGenerator
from app.validators.question import validate

GEN = FamilyGenerator()
LEAVES = sorted(k for k in FAMILIES if k.startswith("C5/"))
NONE = I.NONE_OPT


def draws(leaf, d, n=200):
    return [GEN.generate(f"C5/{leaf}", d, random.Random(s)) for s in range(n)]


def correct(q):
    return q.options[q.answer]


def test_nine_leaves():
    assert len(LEAVES) == 9


@pytest.mark.parametrize("leaf", LEAVES)
def test_valid_varied_and_difficulty_matters(leaf):
    seen = set()
    for d in (1, 2, 3):
        qs = draws(leaf[3:], d, 120)
        for q in qs:
            assert validate(q) == [], (leaf, q.stem, validate(q))
            assert q.explanations[q.answer]
            seen.add(q.content_hash())
    assert len(seen) >= 100, (leaf, len(seen))
    h1 = {q.content_hash() for q in draws(leaf[3:], 1)}
    h3 = {q.content_hash() for q in draws(leaf[3:], 3)}
    assert len(h1 & h3) / min(len(h1), len(h3)) < 0.3


# ---- deductive: enumerate the four possible worlds again, from the printed text ----
def test_deductive_recomputed():
    groups = [g[1] for g in I.GROUPS]
    preds = [(p[0], p[1]) for p in I.PREDS]
    kinds = set()
    for d in (1, 2, 3):
        for q in draws("Deductive reasoning", d):
            body = q.stem.removeprefix("Statements: ").removesuffix(" Which conclusion must be true?")
            rule, fact = re.match(r"((?:Every|No) [^.]+\.) (.+)", body).groups()
            univ = "ALL" if rule.startswith("Every") else "NONE"
            grp = next(g for g in groups if g in rule)
            p3 = next(p[0] for p in preds if rule.endswith(p[0] + "."))

            def world_ok(w):  # w = (in group, has property)
                return (not w[0] or w[1]) if univ == "ALL" else (not w[0] or not w[1])

            def reading(text):
                t = text.rstrip(".")
                if re.search(r" is not (a|an) ", t):
                    return lambda w: not w[0]
                if re.search(r" is (a|an) ", t):
                    return lambda w: w[0]
                if " does not " in t:
                    return lambda w: not w[1]
                assert t.endswith(p3), (t, p3)
                return lambda w: w[1]

            fact_f = reading(fact)
            worlds = [w for w in itertools.product((True, False), repeat=2) if world_ok(w) and fact_f(w)]
            assert worlds
            must = [o for o in q.options if o != NONE and all(reading(o)(w) for w in worlds)]
            must = [o for o in must if o != fact]
            right = correct(q)
            if right == NONE:
                assert must == [], (q.stem, must)
                kinds.add("none")
            else:
                assert must == [right], (q.stem, must, right)
                kinds.add("some")
            for i, o in enumerate(q.options):
                if i != q.answer and o != NONE:
                    assert not all(reading(o)(w) for w in worlds), (q.stem, o)
    assert kinds == {"none", "some"}


# ---- inductive ----
def test_inductive_recomputed():
    for d in (1, 2, 3):
        for q in draws("Inductive reasoning", d):
            n = int(re.search(r"A sample of (\d+)", q.stem)[1])
            m = re.search(r"checked\. (None of them|All of them|(\d+) of them)", q.stem)
            kk = 0 if m[1].startswith("None") else n if m[1].startswith("All") else int(m[2])
            right = correct(q)
            if n < 8:
                assert right.startswith("The sample is too small")
                continue
            ratio = kk / n
            lead = (
                "Nearly all"
                if ratio >= 0.9
                else "Most"
                if ratio >= 0.6
                else "About half"
                if ratio > 0.4
                else "Fewer than half"
                if ratio > 0.1
                else "Very few"
            )
            assert right.startswith(lead), (q.stem, right)
            assert "certain" not in right and "definitely" not in right
            assert sum(o.startswith("It is certain") for o in q.options) == 1


# ---- ordering inference ----
def closure(facts):
    rel = set(facts)
    changed = True
    while changed:
        changed = False
        for a, b in list(rel):
            for c, e in list(rel):
                if b == c and (a, e) not in rel:
                    rel.add((a, e))
                    changed = True
    return rel


def parse_order(stem):
    facts = []
    hi_words = {w for w, _ in I.COMPARES}
    lo_words = {w for _, w in I.COMPARES}
    for a, w, b in re.findall(r"([A-Z][a-z]+) is (\w+) than ([A-Z][a-z]+)\.", stem):
        facts.append((a, b) if w in hi_words else (b, a))
        assert w in hi_words | lo_words
    return facts


def test_ordering_recomputed():
    kinds = set()
    for d in (1, 2, 3):
        for q in draws("Inference", d):
            facts = closure(parse_order(q.stem))
            if "Which statement must be true" in q.stem:
                kinds.add("must")
                hi_words = {w for w, _ in I.COMPARES}

                def holds(o):
                    a, w, b = re.fullmatch(r"([A-Z][a-z]+) is (\w+) than ([A-Z][a-z]+)\.", o).groups()
                    return (a, b) in facts if w in hi_words else (b, a) in facts

                true = [o for o in q.options if holds(o)]
                assert true == [correct(q)], (q.stem, q.options)
                continue
            people = {p for f in facts for p in f}
            top = [p for p in people if not any((x, p) in facts for x in people)]
            bottom = [p for p in people if not any((p, x) in facts for x in people)]
            word = re.search(r"Who is the (\w+)\?", q.stem)[1]
            supers = {s[0]: "top" for s in I.SUPERLATIVE.values()} | {s[1]: "bottom" for s in I.SUPERLATIVE.values()}
            want = top if supers[word] == "top" else bottom
            assert want == [correct(q)], (q.stem, want)
            kinds.add(supers[word])
    assert kinds == {"must", "top", "bottom"}


# ---- assignment puzzles: solve again from the printed clues ----
def test_puzzles_have_one_solution_matching_the_key():
    for d in (1, 2, 3):
        for q in draws("Logical deductions", d, 150):
            head, rest = q.stem.split(" each have a different one of these: ", 1)
            people = re.split(r", | and ", head)
            items_text, clue_text = rest.split(". ", 1)
            items = [x.strip() for x in items_text.split(",")]
            clues = re.findall(
                r"([A-Z][a-z]+) (does not have|has) (?:the )?([\w ]+?)(?: folder| shift)?\.",
                clue_text.rsplit(" Wh", 1)[0] + ".",
            )
            assert len(people) == 4 and len(items) == 4 and clues
            sols = []
            for perm in itertools.permutations(items):
                give = dict(zip(people, perm))
                if all((give[p] == it) if v == "has" else (give[p] != it) for p, v, it in clues):
                    sols.append(give)
            assert len(sols) == 1, (q.stem, len(sols))
            sol = sols[0]
            m = re.search(r"Which one does ([A-Z][a-z]+) have\?", q.stem)
            if m:
                assert correct(q) == sol[m[1]]
            else:
                item = re.search(r"Who has (?:the )?([\w ]+?)(?: folder| shift)?\?", q.stem)[1]
                assert sol[correct(q)] == item


# ---- syllogisms: separate implementation using real sets over a small universe ----
def syl_valid(premises, concl):
    """Models are triples of subsets of the 8 regions; a region is one element."""
    universe = range(8)
    for chosen in itertools.product((False, True), repeat=8):
        els = [e for e in universe if chosen[e]]
        sets = [{e for e in els if e >> b & 1} for b in range(3)]  # bit b = membership of term b
        if all(check(f, sets[x], sets[y]) for f, x, y in premises) and not check(
            *concl[:1], sets[concl[1]], sets[concl[2]]
        ):
            return False
    return True


def check(form, X, Y):
    return {"A": X <= Y, "E": not (X & Y), "I": bool(X & Y), "O": bool(X - Y)}[form]


def read_stmt(text, terms):
    m = re.fullmatch(r"(All|No|Some) (\w+) are (not )?(\w+)\.", text)
    q, a, neg, b = m.groups()
    form = {"All": "A", "No": "E"}.get(q) or ("O" if neg else "I")
    return form, terms.index(a), terms.index(b)


def test_syllogisms_recomputed():
    seen = set()
    for d in (1, 2, 3):
        for q in draws("Syllogistic reasoning", d):
            p = q.stem.removeprefix("Premises: ").removesuffix(" Which conclusion follows?")
            s1, s2 = re.findall(r"(?:All|No|Some) \w+ are (?:not )?\w+\.", p)
            terms = list(dict.fromkeys(re.findall(r"\b([a-z]+s)\b", s1 + " " + s2)))
            assert len(terms) == 3
            # the middle term is the one in both premises
            mid = [t for t in terms if s1.count(t) + s2.count(t) == 2][0]
            others = [t for t in terms if t != mid]
            # first term of the conclusion is the subject of the premise that holds the 'minor' term; options reveal it
            cands = [o for o in q.options if o != NONE]
            subj_pred = {re.fullmatch(r"(?:All|No|Some) (\w+) are (?:not )?(\w+)\.", o).groups() for o in cands}
            assert len(subj_pred) == 1
            S, P = next(iter(subj_pred))
            assert {S, P} == set(others)
            idx = {t: i for i, t in enumerate([S, mid, P])}
            prem = [read_stmt(s1, [S, mid, P]), read_stmt(s2, [S, mid, P])]
            valid = [o for o in cands if syl_valid(prem, read_stmt(o, [S, mid, P]))]
            if correct(q) == NONE:
                assert valid == [], (q.stem, valid)
                seen.add("none")
            else:
                assert valid == [correct(q)], (q.stem, valid)
                seen.add("some")
    assert seen == {"none", "some"}


# ---- conditionals: truth tables over three atoms ----
SENT = {}
for _i, (pos, neg) in enumerate(I.ATOMS):
    SENT[I.cap(pos) + "."] = (_i, True)
    SENT[I.cap(neg) + "."] = (_i, False)


def parse_formula(text):
    t = text.strip()
    if t in SENT:
        a, v = SENT[t]
        return lambda m, a=a, v=v: m[a] == v
    m = re.fullmatch(r"If (.+), then (.+)\.", t)
    if m:
        p, q = (parse_formula(I.cap(x) + ".") for x in m.groups())
        return lambda mod, p=p, q=q: (not p(mod)) or q(mod)
    m = re.fullmatch(r"(.+) only if (.+)\.", t)
    if m:
        p, q = (parse_formula(I.cap(x) + ".") for x in m.groups())
        return lambda mod, p=p, q=q: (not p(mod)) or q(mod)
    raise AssertionError(t)


def split_sentences(body):
    out = re.findall(r"(?:If .+?, then .+?\.|[A-Z][^.]*?\.)", body)
    return out


def test_conditionals_recomputed():
    seen = set()
    for d in (1, 2, 3):
        for q in draws("Conditional reasoning", d):
            body = q.stem.removesuffix(" Which conclusion must be true?").removesuffix(" Which statement must be true?")
            prem = [parse_formula(s) for s in split_sentences(body)]
            texts = split_sentences(body) + [o for o in q.options if o != NONE]
            used = sorted(
                {a for a, (pos, neg) in enumerate(I.ATOMS) if any(pos in t.lower() or neg in t.lower() for t in texts)}
            )
            models = [dict(zip(used, bits)) for bits in itertools.product((True, False), repeat=len(used))]
            models = [m for m in models if all(p(m) for p in prem)]
            assert models

            def must(o):
                return all(parse_formula(o)(m) for m in models)

            opts = [o for o in q.options if o != NONE]
            right = [o for o in opts if must(o)]
            if correct(q) == NONE:
                assert right == [], (q.stem, right)
                seen.add("none")
            else:
                assert right == [correct(q)], (q.stem, right, correct(q))
                seen.add("some")
    assert seen == {"none", "some"}


# ---- cause and effect: compare rates ----
def test_cause_effect_rates():
    kinds = set()
    for d in (1, 2, 3):
        for q in draws("Cause-and-effect conclusions", d):
            nums = list(map(int, re.findall(r"\d+", q.stem)))
            n1, k1, n2, k2 = nums
            r1, r2 = k1 / n1, k2 / n2
            right = correct(q)
            if r1 == r2:
                assert right.startswith("The two groups had the same rate")
                kinds.add("same")
            elif r1 > r2:
                assert (
                    "were more likely" in right
                    and " who " in right
                    and right.index(" who ") < right.index("were more likely")
                )
                first = q.stem.split("who ")[1].split(",")[0]
                assert first in right
                kinds.add("a")
            else:
                second = q.stem.split("Of ")[2].split(" who ")[1].split(",")[0]
                assert second in right
                kinds.add("b")
            assert sum("caused" in o for o in q.options) == 1 and "caused" not in right
            if d == 3 and (k1 - k2) * (r1 - r2) < 0:
                kinds.add("raw-trap")
    assert {"same", "a", "b", "raw-trap"} <= kinds


# ---- evidence ----
def read_series(stem):
    body = stem.split("): ", 1)[1].split(". Which")[0]
    pairs = re.findall(r"([A-Za-z]+) (\d+)", body)
    return [p for p, _ in pairs], [int(v) for _, v in pairs]


def evaluate(text, P, V):
    """True/False for statements the numbers decide, None when the numbers cannot decide."""
    val = dict(zip(P, V))
    m = re.search(r"was highest in (\w+)\.", text)
    if m and "of the whole" not in text:
        return val[m[1]] == max(V)
    m = re.search(r"was lowest in (\w+)\.", text)
    if m:
        return val[m[1]] == min(V)
    m = re.search(r"in (\w+) was (\d+) (higher|lower) than in (\w+)\.", text)
    if m:
        a, diff, w, b = m.groups()
        return (val[a] - val[b] == int(diff)) if w == "higher" else (val[b] - val[a] == int(diff))
    m = re.fullmatch(r"(\w+) and (\w+) together had (\d+) \w+\.", text)
    if m:
        return val[m[1]] + val[m[2]] == int(m[3])
    m = re.search(r"(rose|fell) in every period shown", text)
    if m:
        pairs = list(zip(V, V[1:]))
        return all(b > a for a, b in pairs) if m[1] == "rose" else all(b < a for a, b in pairs)
    if "did not move in the same direction" in text:
        pairs = list(zip(V, V[1:]))
        return not (all(b > a for a, b in pairs) or all(b < a for a, b in pairs))
    return None


def test_supported_and_unestablished_recomputed():
    for d in (1, 2, 3):
        for q in draws("Identifying conclusions supported by evidence", d):
            P, V = read_series(q.stem)
            res = [evaluate(o, P, V) for o in q.options]
            assert res.count(True) == 1 and res[q.answer] is True, (q.stem, q.options, res)
            assert res.count(False) == 2 and res.count(None) == 1
        for q in draws("Identifying conclusions that cannot be established", d):
            P, V = read_series(q.stem)
            res = [evaluate(o, P, V) for o in q.options]
            assert res.count(True) == 3 and res[q.answer] is None, (q.stem, q.options, res)
