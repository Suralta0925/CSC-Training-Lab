"""C1 analogies: the tables are well formed and every generated answer is re-derived from them independently."""

import random
import re
from collections import Counter

import pytest
from app.generators.analytical import analogy_data as D
from app.generators.numerical.helpers import FAMILIES, FamilyGenerator
from app.validators.question import validate

GEN = FamilyGenerator()
LEAVES = sorted(k for k in FAMILIES if k.startswith("C1/"))

TABLES = {
    "Synonym relationships": D.SYNONYMS,
    "Antonym relationships": D.ANTONYMS,
    "Part-to-whole relationships": D.PARTS,
    "Whole-to-part relationships": [(b, a) for a, b in D.PARTS],
    "Object-to-function relationships": D.FUNCTIONS,
    "Cause-and-effect relationships": D.CAUSES,
    "Tool-to-user relationships": D.TOOL_USERS,
    "Category-to-example relationships": D.CATEGORIES,
    "Worker-to-workplace relationships": D.WORKPLACES,
    "Object-to-characteristic relationships": D.CHARACTERISTICS,
}
CHAINS = {
    "Degree and intensity relationships": list(D.SCALES.values()),
    "Sequence and order relationships": list(D.CHAINS.values()),
}


def draws(leaf, d, n=150):
    return [GEN.generate(leaf, d, random.Random(s)) for s in range(n)]


def correct(q):
    return q.options[q.answer]


def parse(stem):
    """-> (a, b, c, d) with '?' where the question mark is, or ('pair', a, b)."""
    m = re.search(r'same relationship as "(.+?) : (.+?)"', stem)
    if m:
        return ("pair", m[1], m[2])
    stem = re.sub(r"^Complete the analogy \([^)]*\): ", "", stem)
    if "::" in stem:
        left, right = stem.split(" :: ")
        return tuple(x.strip() for x in left.split(" : ") + right.split(" : "))
    m = re.fullmatch(
        r'"(.+?)" is to (\?|"(.+?)") as "(.+?)" is to (\?|"(.+?)")\.(?: Which word completes the analogy\?)?', stem
    )
    assert m, stem
    return (m[1], m[3] or "?", m[4], m[6] or "?")


def test_tables_have_no_repeated_words():
    for name, tab in TABLES.items():
        if name == "Whole-to-part relationships":
            continue
        c = Counter(w for p in tab for w in p)
        assert [w for w, n in c.items() if n > 1] == [], name
        assert len(tab) >= 18, name
    for group in (D.CHAINS, D.SCALES):
        c = Counter(w for ch in group.values() for w in ch)
        assert [w for w, n in c.items() if n > 1] == []


def test_every_c1_leaf_is_generated():
    assert len(LEAVES) == 12
    assert set(LEAVES) == {f"C1/{k}" for k in list(TABLES) + list(CHAINS)}


@pytest.mark.parametrize("leaf", LEAVES)
def test_valid_and_varied(leaf):
    seen = set()
    for d in (1, 2, 3):
        for q in draws(leaf, d, 120):
            assert validate(q) == [], (leaf, q.stem, validate(q))
            assert q.explanations[q.answer]
            seen.add((q.stem, tuple(sorted(q.options))))
    assert len(seen) >= 150


@pytest.mark.parametrize("name", sorted(TABLES))
def test_table_answers_recomputed(name):
    pairs = set(TABLES[name])
    leaf = f"C1/{name}"
    kinds = set()
    for d in (1, 2, 3):
        for q in draws(leaf, d):
            p = parse(q.stem)
            if p[0] == "pair":
                kinds.add("pair")
                assert (p[1], p[2]) in pairs
                right = [o for o in q.options if tuple(o.split(" : ")) in pairs]
                assert right == [correct(q)], (q.stem, q.options)
                continue
            a, b, c, dd = p
            miss = "b" if b == "?" else "d"
            kinds.add(miss)
            full = [a, correct(q) if miss == "b" else b, c, correct(q) if miss == "d" else dd]
            assert (full[0], full[1]) in pairs and (full[2], full[3]) in pairs, q.stem
            for i, o in enumerate(q.options):
                if i == q.answer:
                    continue
                t = list(full)
                t[1 if miss == "b" else 3] = o
                assert (t[2], t[3]) not in pairs if miss == "d" else (t[0], t[1]) not in pairs, (q.stem, o)
    assert {"b", "d", "pair"} <= kinds


@pytest.mark.parametrize("name", sorted(CHAINS))
def test_chain_answers_recomputed(name):
    chains = CHAINS[name]
    where = {w: (ci, i) for ci, ch in enumerate(chains) for i, w in enumerate(ch)}
    consecutive = {(ch[i], ch[i + 1]) for ch in chains for i in range(len(ch) - 1)}
    leaf = f"C1/{name}"
    steps, backward = set(), False
    for d in (1, 2, 3):
        for q in draws(leaf, d, 250):
            p = parse(q.stem)
            if p[0] == "pair":
                assert (p[1], p[2]) in consecutive
                right = [o for o in q.options if tuple(o.split(" : ")) in consecutive]
                assert right == [correct(q)], (q.stem, q.options)
                continue
            a, b, c, dd = p
            miss = "b" if b == "?" else "d"
            full = [a, correct(q) if miss == "b" else b, c, correct(q) if miss == "d" else dd]
            (c1, i1), (c1b, i2), (c2, j1), (c2b, j2) = [where[w] for w in full]
            assert c1 == c1b and c2 == c2b and c1 != c2, q.stem
            assert i2 - i1 == j2 - j1 != 0, q.stem
            steps.add(abs(i2 - i1))
            backward |= i2 < i1
            ref_chain, ref = (c2, j1) if miss == "d" else (c1, i1)
            delta = (j2 - j1) if miss == "d" else (i2 - i1)
            for k, o in enumerate(q.options):
                if k == q.answer:
                    continue
                if o in where and where[o][0] == ref_chain:
                    assert where[o][1] - ref != delta, (q.stem, o)
    if name.startswith("Sequence"):
        assert steps == {1, 2, 3} and backward
    else:
        assert steps == {1} and not backward


def test_pair_questions_never_offer_a_confusable_relationship():
    deg = {(ch[i], ch[i + 1]) for ch in D.SCALES.values() for i in range(len(ch) - 1)}
    syn = set(D.SYNONYMS)
    for q in draws("C1/Synonym relationships", 3, 200):
        if "same relationship" in q.stem:
            assert not any(tuple(o.split(" : ")) in deg for o in q.options)
    for q in draws("C1/Degree and intensity relationships", 3, 200):
        if "same relationship" in q.stem:
            assert not any(tuple(o.split(" : ")) in syn for o in q.options)


def test_difficulty_changes_the_questions():
    for leaf in LEAVES:
        h1 = {q.content_hash() for q in draws(leaf, 1)}
        h3 = {q.content_hash() for q in draws(leaf, 3)}
        assert len(h1 & h3) / min(len(h1), len(h3)) < 0.2, leaf
