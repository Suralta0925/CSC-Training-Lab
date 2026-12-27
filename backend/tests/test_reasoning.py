"""C4 critical reasoning: structure of the hand-written arguments, the role of every option, and the rule-based hidden premises."""

import itertools
import random
import re

import pytest
from app.generators.analytical import inference as I
from app.generators.analytical.reasoning_data import ARGS
from app.generators.numerical.helpers import FAMILIES, FamilyGenerator
from app.validators.question import validate

GEN = FamilyGenerator()
LEAVES = sorted(k for k in FAMILIES if k.startswith("C4/"))
UNIVERSAL_WORDS = ("always", "every", "whenever", "wherever", "any ", "never", "permanently")
ALL_IRRELEVANT = {a["irrelevant"] for a in ARGS}


def has(term, text):
    return term.lower() in text.lower()


def draws(name, d, n=200):
    return [GEN.generate(f"C4/{name}", d, random.Random(s)) for s in range(n)]


def correct(q):
    return q.options[q.answer]


def wrongs(q):
    return [o for i, o in enumerate(q.options) if i != q.answer]


def plain(c):
    return c[3:4].upper() + c[4:]


def role(a, text):
    """Which field of argument `a` an option text came from."""
    fixed = {
        "premise": a["premise"],
        "conclusion": plain(a["conclusion"]),
        "bridge": a["bridge"],
        "strong": a["strong"],
        "weaken": a["weaken"],
        "strengthen": a["strengthen"],
        "over": a["over"],
        "sup0": a["sup"][0],
        "sup1": a["sup"][1],
        "denial": f"There is no connection between {a['x']} and {a['y']}.",
        "extreme": f"Nothing other than {a['x']} can bring about {a['y']}.",
    }
    for name, val in fixed.items():
        if text == val:
            return "sup" if name.startswith("sup") else name
    if text in ALL_IRRELEVANT:
        return "irrelevant"
    raise AssertionError(f"unknown option: {text!r}")


def find_arg(stem):
    found = [a for a in ARGS if a["premise"] in stem]
    assert len(found) == 1, stem
    return found[0]


# ---------------------------------------------------------------- the hand-written data


def test_every_argument_is_well_formed():
    assert len(ARGS) >= 18
    assert len({a["premise"] for a in ARGS}) == len(ARGS)
    for a in ARGS:
        x, y = a["x"], a["y"]
        assert has(x, a["premise"]) and not has(x, a["conclusion"]), a["premise"]
        assert has(y, a["conclusion"]) and not has(y, a["premise"]), a["premise"]
        assert a["conclusion"].startswith("So ")
        assert has(x, a["bridge"]) and has(y, a["bridge"]), a["premise"]
        assert has(x, a["strong"]) and has(y, a["strong"]), a["premise"]
        assert any(w in a["strong"].lower() for w in UNIVERSAL_WORDS), a["strong"]
        assert not any(w in a["bridge"].lower() for w in ("always", "every", "never", "whenever")), a["bridge"]
        assert has(x, a["weaken"]) or has(y, a["weaken"])
        assert has(x, a["strengthen"]) or has(y, a["strengthen"])
        assert not has(x, a["irrelevant"]) and not has(y, a["irrelevant"])
        assert len(a["sup"]) == 2 and all(not has(y, s) for s in a["sup"])
        assert a["over"] not in a["premise"]
        sentences = [
            a["bridge"],
            a["strong"],
            a["weaken"],
            a["strengthen"],
            a["irrelevant"],
            a["over"],
            *a["sup"],
            a["premise"],
        ]
        assert len(set(sentences)) == len(sentences)


def test_irrelevant_sentences_do_not_contain_any_other_argument_terms():
    for a in ARGS:
        for b in ARGS:
            if a is not b:
                assert not has(a["x"], b["irrelevant"]) and not has(a["y"], b["irrelevant"]), (a["x"], b["irrelevant"])


def test_eight_leaves():
    assert len(LEAVES) == 8


@pytest.mark.parametrize("leaf", LEAVES)
def test_valid_varied_and_difficulty_matters(leaf):
    name = leaf[3:]
    seen = set()
    for d in (1, 2, 3):
        for q in draws(name, d, 120):
            assert validate(q) == [], (leaf, q.stem, validate(q))
            assert q.explanations[q.answer]
            seen.add(q.content_hash())
    assert len(seen) >= 150, (leaf, len(seen))
    h1 = {q.content_hash() for q in draws(name, 1)}
    h3 = {q.content_hash() for q in draws(name, 3)}
    assert len(h1 & h3) / min(len(h1), len(h3)) < 0.2


# ---------------------------------------------------------------- roles of the options


def test_explicit_versus_implicit():
    labels = {
        "explicit": "Explicit",
        "implicit": "Implicit",
        "contradicts": "Neither: it contradicts",
        "unrelated": "Neither: it has nothing",
    }
    kinds = set()
    for d in (1, 2, 3):
        for q in draws("Explicit versus implicit statements", d):
            a = find_arg(q.stem)
            if "How does the following statement relate" in q.stem:
                stated = re.search(r'"(.+)"$', q.stem)[1]
                kind = {a["premise"]: "explicit", plain(a["conclusion"]): "explicit", a["bridge"]: "implicit"}.get(
                    stated
                ) or ("contradicts" if stated.startswith("There is no connection") else "unrelated")
                assert correct(q).startswith(labels[kind]), q.stem
                kinds.add(kind)
            elif "implied" in q.stem or "taking for granted" in q.stem:
                assert role(a, correct(q)) == "bridge"
                assert {role(a, w) for w in wrongs(q)} <= {"premise", "conclusion", "irrelevant"}
                assert all(w not in q.stem for w in wrongs(q) if role(a, w) == "irrelevant")
                kinds.add("implied")
            else:
                assert role(a, correct(q)) in ("premise", "conclusion")
                assert {role(a, w) for w in wrongs(q)} == {"bridge", "denial", "irrelevant"}
                assert all(w not in q.stem for w in wrongs(q))
                kinds.add("stated")
    assert kinds == {"explicit", "implicit", "contradicts", "unrelated", "implied", "stated"}


@pytest.mark.parametrize(
    "name,right,allowed",
    [
        ("Unstated assumptions", "bridge", {"denial", "irrelevant", "extreme", "premise", "conclusion"}),
        ("Necessary assumptions", "bridge", {"irrelevant", "denial", "extreme", "strong", "strengthen"}),
        ("Sufficient assumptions", "strong", {"irrelevant", "denial", "bridge", "strengthen", "sup"}),
    ],
)
def test_assumption_leaves(name, right, allowed):
    for d in (1, 2, 3):
        for q in draws(name, d):
            a = find_arg(q.stem)
            assert role(a, correct(q)) == right, q.stem
            got = {role(a, w) for w in wrongs(q)}
            assert got <= allowed, (q.stem, got)
            assert len(wrongs(q)) == 3
            assert all(w not in q.stem for w in wrongs(q) if role(a, w) == "irrelevant")


def test_necessary_never_offers_the_sufficient_rule_as_the_answer_and_vice_versa():
    for q in draws("Necessary assumptions", 3):
        a = find_arg(q.stem)
        assert correct(q) != a["strong"]
    for q in draws("Sufficient assumptions", 3):
        a = find_arg(q.stem)
        assert correct(q) != a["bridge"]


def test_evaluating_arguments():
    seen = set()
    for d in (1, 2, 3):
        for q in draws("Evaluating arguments", d):
            a = find_arg(q.stem)
            weaken = "WEAKENS" in q.stem or "doubt" in q.stem
            want, other = ("weaken", "strengthen") if weaken else ("strengthen", "weaken")
            assert role(a, correct(q)) == want, q.stem
            got = [role(a, w) for w in wrongs(q)]
            assert other in got and set(got) - {other} <= {"irrelevant", "sup"}
            assert len(set(wrongs(q))) == 3
            seen.add(want)
    assert seen == {"weaken", "strengthen"}


def test_evidence_versus_assumption():
    seen = set()
    for d in (1, 2, 3):
        for q in draws("Distinguishing evidence from assumptions", d):
            a = find_arg(q.stem)
            if "EVIDENCE" in q.stem or "fact the author gives" in q.stem:
                right, bad = "premise", {"bridge", "conclusion", "irrelevant", "strong"}
            elif "ASSUMPTION" in q.stem or "take for granted" in q.stem:
                right, bad = "bridge", {"premise", "conclusion", "irrelevant", "strengthen"}
            else:
                assert "CONCLUSION" in q.stem or "wants you to accept" in q.stem
                right, bad = "conclusion", {"premise", "bridge", "irrelevant", "strong"}
            assert role(a, correct(q)) == right, q.stem
            assert {role(a, w) for w in wrongs(q)} <= bad
            seen.add(right)
    assert seen == {"premise", "bridge", "conclusion"}


def test_unsupported_claims():
    seen = set()
    for d in (1, 2, 3):
        for q in draws("Identifying unsupported claims", d):
            a = find_arg(q.stem)
            if "NOT supported" in q.stem or "goes beyond" in q.stem:
                assert role(a, correct(q)) == "over"
                assert {role(a, w) for w in wrongs(q)} == {"sup", "premise"}
                seen.add("not")
            else:
                assert role(a, correct(q)) == "sup"
                assert {role(a, w) for w in wrongs(q)} <= {"over", "denial", "extreme", "irrelevant"}
                seen.add("yes")
    assert seen == {"not", "yes"}


# ---------------------------------------------------------------- hidden premises: re-derived by enumeration


def read(sentence):
    """sentence -> constraint over a world (in group, has property), or None for an unrelated sentence."""
    s = sentence.rstrip(".")
    groups = [g[1] for g in I.GROUPS]
    arts = [g[0] for g in I.GROUPS]
    preds = [p[0] for p in I.PREDS]
    for g in groups:
        for p in preds:
            if s == f"Every {g} {p}":
                return lambda w: (not w[0]) or w[1]
            if s == f"No {g} {p}":
                return lambda w: (not w[0]) or (not w[1])
            if s == f"At least one {g} {p}":
                return lambda w: True
    for art in arts:
        for p in preds:
            if s == f"Everyone who {p} is {art}":
                return lambda w: (not w[1]) or w[0]
    if re.fullmatch(r"(Mr\.|Ms\.) \w+ is not (a|an) .+", s):
        return lambda w: not w[0]
    if re.fullmatch(r"(Mr\.|Ms\.) \w+ is (a|an) .+", s):
        return lambda w: w[0]
    if re.fullmatch(r"(Mr\.|Ms\.) \w+ does not .+", s):
        return lambda w: not w[1]
    for p in preds:
        if re.fullmatch(rf"(Mr\.|Ms\.) \w+ {re.escape(p)}", s):
            return lambda w: w[1]
    return lambda w: True  # arrived early, born in the same province, worked in the building: no bearing


def test_hidden_premise_is_the_one_option_that_makes_the_conclusion_follow():
    worlds_all = list(itertools.product((True, False), repeat=2))
    for d in (1, 2, 3):
        for q in draws("Recognizing hidden premises", d):
            m = re.fullmatch(
                r"Argument: (.+?) Therefore, (.+?\.) Which statement is the hidden premise that must be added for the conclusion to follow\?",
                q.stem,
            )
            assert m, q.stem
            given = [read(x.strip()) for x in re.findall(r"(?:(?:Mr|Ms)\.|[^.])+\.", m[1])]
            concl = read(m[2])

            def follows(extra):
                ws = [w for w in worlds_all if all(g(w) for g in given) and extra(w)]
                return bool(ws) and all(concl(w) for w in ws)

            assert not follows(lambda w: True), q.stem  # the argument really is incomplete
            ok = [o for o in q.options if follows(read(o))]
            assert ok == [correct(q)], (q.stem, ok, correct(q))
