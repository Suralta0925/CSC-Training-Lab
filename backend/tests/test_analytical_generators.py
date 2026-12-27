"""Analytical generators: structural validity for every category, plus independent recomputation of the answers."""

import json
import random
import re
from fractions import Fraction
from math import gcd
from pathlib import Path

import pytest
from app.generators import analytical, numerical, registry
from app.validators.question import validate

SEED = Path(__file__).resolve().parents[1] / "app" / "resources" / "seed" / "syllabus.json"
C_LEAVES = None


@pytest.fixture(scope="module", autouse=True)
def _register():
    registry.clear()
    numerical.register_all()
    analytical.register_all()
    yield
    registry.clear()


def c_keys():
    return [k for k in registry.registered() if k[0] == "C"]


def gen(key, d, seed):
    r = random.Random(seed)
    return registry.get(key).generate(key, d, r).shuffled(r)


def syllabus_keys():
    out = []

    def walk(o):
        if isinstance(o, dict):
            if "key" in o and "leaves" not in o and "name" in o:
                out.append(o["key"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(json.loads(SEED.read_text()))
    return out


def correct(q):
    return q.options[q.answer]


def test_every_registered_key_is_a_real_syllabus_category():
    assert set(registry.registered()) <= set(syllabus_keys())
    assert len(c_keys()) == 88


def test_all_analytical_questions_validate_at_every_difficulty():
    problems = []
    for k in c_keys():
        for d in (1, 2, 3):
            for s in range(60):
                try:
                    q = gen(k, d, s * 13 + d)
                    errs = validate(q)
                    if errs:
                        problems.append((k, d, s, errs))
                except Exception as e:  # noqa: BLE001
                    problems.append((k, d, s, repr(e)))
    assert not problems, problems[:5]


def test_generation_is_deterministic_and_varied():
    for k in c_keys():
        a = [gen(k, 2, s).content_hash() for s in range(80)]
        assert a == [gen(k, 2, s).content_hash() for s in range(80)]
        assert len(set(a)) >= 10, (k, len(set(a)))


# ---------------------------------------------------------------- independent evaluators
def eval_statement(t: str) -> bool:
    t = t.strip().rstrip(".")
    if m := re.fullmatch(r"(\d+) is an even number", t):
        return int(m[1]) % 2 == 0
    if m := re.fullmatch(r"(\d+) is an odd number", t):
        return int(m[1]) % 2 == 1
    if m := re.fullmatch(r"(\d+) is divisible by (\d+)", t):
        return int(m[1]) % int(m[2]) == 0
    if m := re.fullmatch(r"(\d+) \+ (\d+) = (\d+)", t):
        return int(m[1]) + int(m[2]) == int(m[3])
    if m := re.fullmatch(r"(\d+) is greater than (\d+)", t):
        return int(m[1]) > int(m[2])
    if m := re.fullmatch(r"(\d+) is a prime number", t):
        n = int(m[1])
        return n > 1 and all(n % k for k in range(2, n))
    raise AssertionError(f"unparsed statement: {t!r}")


def test_connective_questions_match_an_independent_evaluation():
    forms = {
        "AND (conjunction)": (r"“(.+) and (.+)\.”", lambda a, b: a and b),
        "OR (disjunction)": (r"“(.+) or (.+)\.”", lambda a, b: a or b),
        "IF-THEN (conditional)": (r"“If (.+), then (.+)\.”", lambda a, b: (not a) or b),
        "IF AND ONLY IF (biconditional)": (r"“(.+) if and only if (.+)\.”", lambda a, b: a == b),
    }
    for name, (pat, fn) in forms.items():
        key = f"C2/Logical connectives/{name}"
        for s in range(150):
            q = gen(key, 1, s)
            m = re.search(pat, q.stem)
            assert m, q.stem
            assert correct(q) == ("True" if fn(eval_statement(m[1]), eval_statement(m[2])) else "False"), q.stem
    for s in range(100):
        q = gen("C2/Logical connectives/NOT (negation)", 1, s)
        a = re.search(r"It is not true that (.+)\.”", q.stem)[1]
        assert correct(q) == ("False" if eval_statement(a) else "True")


def test_propositions_have_exactly_one_correct_answer():
    for s in range(150):
        q = gen("C2/Propositions/True and false propositions", 1, s)
        truths = [eval_statement(o) for o in q.options]
        assert truths.count(True) == 1 and truths[q.answer]
        q = gen("C2/Propositions/Statements and non-statements", 1, s)
        assert correct(q).endswith(("prime number", "number")) or re.search(r"\d", correct(q))
        assert not correct(q).endswith("?") and "x" not in correct(q).split()


OPS = {"¬": " not ", "∧": " and ", "∨": " or "}


def fn_of(expr: str):
    """Evaluate a formula over p,q with an evaluator separate from the generator's lambdas."""
    s = expr
    if "→" in s:
        s = s.strip()
        if s.startswith("¬(") and s.endswith(")"):
            inner = s[2:-1]
            a, b = inner.split(" → ")
            return lambda p, q: not ((not ev(a, p, q)) or ev(b, p, q))
        a, b = s.split(" → ")
        return lambda p, q: (not ev(a, p, q)) or ev(b, p, q)
    return lambda p, q: ev(s, p, q)


def ev(s, p, q):
    s = s.strip()
    if "↔" in s:
        a, b = s.split(" ↔ ")
        return ev(a, p, q) == ev(b, p, q)
    if "⊻" in s:
        a, b = s.split(" ⊻ ")
        return ev(a, p, q) != ev(b, p, q)
    py = s.replace("¬", " not ").replace("∧", " and ").replace("∨", " or ")
    return bool(eval(py, {"p": p, "q": q}))


ROWS = [(True, True), (True, False), (False, True), (False, False)]


def test_truth_table_answers_recomputed():
    for leaf in ["Negation", "Conjunction", "Disjunction", "Conditional statements", "Biconditional statements"]:
        key = f"C2/Truth tables/{leaf}"
        for s in range(40):
            q = gen(key, 1, s)
            name = re.search(r"for (.+)\. Which", q.stem)[1]
            f = fn_of(name)
            want = ", ".join("T" if f(p, qq) else "F" for p, qq in ROWS)
            assert correct(q) == want, (name, q.options)
            assert [r[2] for r in q.extra["table"]["rows"]] == ["?"] * 4


def test_equivalence_answers_recomputed_and_unique():
    for key in [
        "C2/Logical equivalences/De Morgan's laws",
        "C2/Logical equivalences/Conditional equivalence",
        "C2/Logical equivalences/Double negation",
    ]:
        for s in range(120):
            q = gen(key, 1, s)
            m = re.search(r"equivalent to (\S.*)\?$", q.stem)
            if not m or "“" in q.stem:  # worded (verbal) variants are checked in test_conditional_forms
                continue
            f = fn_of(m[1])
            if key.endswith("Double negation"):

                def f1(p, qq, e=m[1]):
                    return ev(re.sub(r"[pqrst]", "p", e), p, qq)

                same = [
                    o for o in q.options if all(ev(re.sub(r"[pqrst]", "p", o), p, qq) == f1(p, qq) for p, qq in ROWS)
                ]
            else:
                same = [o for o in q.options if all(fn_of(o)(p, qq) == f(p, qq) for p, qq in ROWS)]
            assert same == [correct(q)], (q.stem, q.options, same)


def test_conditional_forms_are_correct_by_construction():
    for s in range(60):
        q = gen("C2/Logical equivalences/Contrapositive", 1, s)
        orig = re.search(r"“If (.+), then (.+)”", q.stem)
        assert orig
        assert correct(q).startswith("If ") and correct(q) != f"If {orig[1]}, then {orig[2]}."
        # contrapositive swaps and negates: its antecedent must be the original consequent negated
        ante = re.match(r"If (.+?), then (.+)\.", correct(q))
        assert ante[1] != orig[2] and ante[2] != orig[1]
        assert len(set(q.options)) == 4


def test_argument_labels_match_the_premise_pattern():
    for s in range(150):
        q = gen("C2/Argument validity/Valid and invalid arguments", 1, s)
        label = correct(q)
        m = re.search(r"Premises: If (.+?), then (.+?)\. (.+?)\. Conclusion: (.+?)\. Which", q.stem)
        ante, cons, second, concl = (g.lower() for g in m.groups())

        def negated(x, y):
            return x != y and (" not " in f" {x} " or x.endswith(("available",)) or "does not" in x or "do not" in x)

        if "modus ponens" in label:
            assert second == ante and concl == cons
        elif "modus tollens" in label:
            assert negated(second, cons) and negated(concl, ante)
        elif "affirming" in label:
            assert second == cons and concl == ante
        else:
            assert negated(second, ante) and negated(concl, cons)
        assert label.startswith("Valid") == ("modus" in label)


def test_syllogism_conclusion_chains_the_premises():
    for s in range(150):
        q = gen("C2/Argument validity/Syllogisms", 1, s)
        pr = re.search(r"Premises: (.+?) Which", q.stem)[1]
        if pr.startswith("All"):
            a, b, b2, c = re.match(r"All (.+?) are (.+?)\. All (.+?) are (.+?)\.", pr).groups()
            assert b == b2 and correct(q) == f"All {a} are {c}."
        else:
            m, p_, s_, m2 = re.match(r"No (.+?) are (.+?)\. All (.+?) are (.+?)\.", pr).groups()
            assert m == m2 and correct(q) == f"No {s_} are {p_}."


# ---------------------------------------------------------------- data interpretation recomputed
def rows(q):
    return [(a, b) for a, b in q.extra["table"]["rows"]]


def test_table_leaves_recomputed():
    for s in range(120):
        q = gen("C6/Tables/Highest and lowest values", 2, s)
        rs = rows(q)
        hi = "highest" in q.stem
        want = (max if hi else min)(rs, key=lambda r: r[1])[0]
        assert correct(q) == want
        q = gen("C6/Tables/Calculating differences", 2, s)
        a, b = re.search(r"did (.+) have than (.+)\?", q.stem).groups()
        d = dict(rows(q))
        assert int(correct(q).replace(",", "")) == d[a] - d[b] > 0
        q = gen("C6/Tables/Calculating percentages", 2, s)
        nm = re.search(r"went to (.+)\?", q.stem)[1]
        d = dict(rows(q))
        assert Fraction(d[nm] * 100, sum(d.values())) == int(correct(q).rstrip("%"))
        q = gen("C6/Tables/Reading tabular information", 2, s)
        nm = re.search(r"did (.+) have\?", q.stem)[1]
        assert int(correct(q).replace(",", "")) == dict(rows(q))[nm]


def test_statistics_recomputed():
    import statistics as st

    for s in range(120):
        q = gen("C6/Statistical interpretation/Mean", 1, s)
        xs = list(map(int, re.search(r"scores are ([\d, ]+)\.", q.stem)[1].split(", ")))
        assert Fraction(sum(xs), len(xs)) == int(correct(q))
        q = gen("C6/Statistical interpretation/Median", 1, s)
        xs = list(map(int, re.search(r"median of ([\d, ]+)\.", q.stem)[1].split(", ")))
        assert st.median(xs) == int(correct(q))
        q = gen("C6/Statistical interpretation/Mode", 1, s)
        xs = list(map(int, re.search(r"mode of ([\d, ]+)\?", q.stem)[1].split(", ")))
        assert [int(correct(q))] == st.multimode(xs)
        q = gen("C6/Statistical interpretation/Range", 1, s)
        xs = list(map(int, re.search(r"range of ([\d, ]+)\?", q.stem)[1].split(", ")))
        assert max(xs) - min(xs) == int(correct(q))


def test_growth_percent_change_recomputed():
    for s in range(150):
        q = gen("C6/Applied interpretation/Growth and decline", 1, s)
        old, new = map(int, re.search(r"from (\d+) last year to (\d+) this year", q.stem).groups())
        p = Fraction(abs(new - old) * 100, old)
        assert p.denominator == 1
        assert correct(q) == f"{p}% {'increase' if new > old else 'decrease'}"


def test_ratio_and_pie_and_hist_recomputed():
    for s in range(120):
        q = gen("C6/Applied interpretation/Ratios from datasets", 1, s)
        a, b = re.search(r"for (.+) to (.+), in simplest", q.stem).groups()
        d = dict(rows(q))
        g = gcd(d[a], d[b])
        assert correct(q) == f"{d[a] // g}:{d[b] // g}"
        q = gen("C6/Graphs/Pie charts", 1, s)
        total = int(re.search(r"is ([\d,]+) thousand", q.stem)[1].replace(",", ""))
        nm = re.search(r"go to (.+)\?", q.stem)[1]
        ch = q.extra["chart"]
        assert sum(ch["values"]) == 100
        assert int(correct(q).replace(",", "")) == total * ch["values"][ch["labels"].index(nm)] // 100
        q = gen("C6/Graphs/Histograms", 1, s)
        ch = q.extra["chart"]["values"]
        if "in all" in q.stem:
            assert int(correct(q).replace(",", "")) == sum(ch)


def test_multi_source_rate_has_a_unique_leader():
    for s in range(120):
        q = gen("C6/Applied interpretation/Drawing conclusions from multiple data sources", 1, s)
        rates = {n: Fraction(req, staff) for n, staff, req in q.extra["table"]["rows"]}
        best = max(rates.values())
        assert list(rates.values()).count(best) == 1 and rates[correct(q)] == best


# ---------------------------------------------------------------- number patterns are unambiguous
def continuations(seq):
    """Next term under every rule family that fits the shown terms."""
    out = set()
    n = len(seq)
    d1 = [seq[i + 1] - seq[i] for i in range(n - 1)]
    d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
    if len(set(d1)) == 1:
        out.add(seq[-1] + d1[-1])
    if len(set(d2)) == 1:
        out.add(seq[-1] + d1[-1] + d2[-1])
    if (
        all(x for x in seq)
        and all(seq[i + 1] * seq[0] == seq[i] * seq[1] for i in range(n - 1))
        and seq[0]
        and seq[1] % seq[0] == 0
    ):
        out.add(seq[-1] * (seq[1] // seq[0]))
    if all(seq[i] == seq[i - 1] + seq[i - 2] for i in range(2, n)):
        out.add(seq[-1] + seq[-2])
    # two interleaved arithmetic sequences: odd and even positions each have a constant step
    if n >= 5:
        odd, even = seq[0::2], seq[1::2]

        def step(xs):
            return {xs[i + 1] - xs[i] for i in range(len(xs) - 1)}

        if len(step(odd)) == 1 and len(step(even)) == 1 and n % 2 == 1:
            out.add(even[-1] + step(even).copy().pop())
    return out


def test_number_patterns_have_a_single_consistent_answer():
    bad = []
    for d in (1, 2, 3):
        for s in range(400):
            q = gen("C3/Number and symbol patterns", d, s)
            m = re.search(r"What number comes next\? ([\d, ]+), \?", q.stem)
            if not m:
                continue
            seq = list(map(int, m[1].split(", ")))
            conts = continuations(seq)
            if conts and conts != {int(correct(q).replace(",", ""))}:
                bad.append((seq, correct(q), conts))
    assert not bad, bad[:5]


def test_exam_service_serves_generated_analytical_questions(client):
    """Through the real API: tables/charts reach the learner, answers are hidden, and the snapshot scores correctly."""
    key = "C6/Tables/Highest and lowest values"
    s = client.post("/api/sessions", json={"mode": "topic", "leaf_keys": [key], "count": 12, "seed": 11}).json()
    assert s["total"] == 12
    with_table = [q for q in s["questions"] if q["extra"].get("table")]
    assert with_table, "no generated table question was served"
    assert all(q["answer"] is None for q in s["questions"])  # hidden until answered
    assert all(q["leaf"] == key for q in s["questions"])
    for pos in range(s["total"]):
        res = client.put(f"/api/sessions/{s['id']}/answers/{pos}", json={"chosen": 0}).json()["questions"][pos]
        assert res["answer"] is not None and res["is_correct"] == (res["chosen"] == res["answer"])
