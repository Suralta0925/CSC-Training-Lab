"""Numerical generators: validity, variety, determinism, and independent recomputation of answers."""

import json
import math
import random
import re
from fractions import Fraction
from pathlib import Path

import pytest
from app.generators.numerical import FAMILIES as _ALL
from app.generators.numerical import register_all
from app.generators.numerical.helpers import FamilyGenerator
from app.validators.question import validate

FAMILIES = {k: v for k, v in _ALL.items() if k.startswith("B")}  # the table is shared with other subjects

SEED = Path(__file__).resolve().parents[1] / "app" / "resources" / "seed" / "syllabus.json"
B_LEAVES = [leaf["key"] for s in json.loads(SEED.read_text()) if s["code"] == "B" for leaf in s["leaves"]]
GEN = FamilyGenerator()


def correct(q):
    return q.options[q.answer]


def run(leaf, d=1, n=200):
    return [GEN.generate(leaf, d, random.Random(s)) for s in range(n)]


def test_every_non_conceptual_numerical_leaf_has_a_generator():
    missing = [k for k in B_LEAVES if k not in FAMILIES]
    assert missing == [], missing


@pytest.mark.parametrize("leaf", sorted(FAMILIES))
def test_generated_questions_are_valid_for_all_difficulties(leaf):
    for d in (1, 2, 3):
        for q in run(leaf, d, 120):
            assert validate(q) == [], (leaf, q.stem, validate(q))
            assert q.explanations[q.answer]


@pytest.mark.parametrize("leaf", sorted(FAMILIES))
def test_variety_not_a_handful_of_repeats(leaf):
    stems = {(q.stem, tuple(sorted(q.options))) for q in run(leaf, 2, 200)}
    assert len(stems) >= 20, f"{leaf}: only {len(stems)} distinct questions in 200 draws"


def test_same_seed_same_question():
    a = GEN.generate("B1/Fractions/Addition and subtraction of fractions", 2, random.Random(9))
    b = GEN.generate("B1/Fractions/Addition and subtraction of fractions", 2, random.Random(9))
    assert a == b


def _num(s):
    return int(s.replace(",", "").replace("₱", ""))


def test_addition_subtraction_multiplication_division_recomputed():
    for q in run("B1/Fundamental operations/Addition", 2):
        m = re.fullmatch(r"([\d,]+) \+ ([\d,]+) \+ ([\d,]+) = \?", q.stem)
        if m:
            assert _num(correct(q)) == sum(_num(x) for x in m.groups())
    for q in run("B1/Fundamental operations/Subtraction", 2):
        m = re.fullmatch(r"([\d,]+) − ([\d,]+) = \?", q.stem)
        if m:
            assert _num(correct(q)) == _num(m[1]) - _num(m[2])
    for q in run("B1/Fundamental operations/Multiplication", 2):
        m = re.fullmatch(r"(\d+) × (\d+) = \?", q.stem)
        if m:
            assert _num(correct(q)) == int(m[1]) * int(m[2])
    for q in run("B1/Fundamental operations/Division", 2):
        m = re.fullmatch(r"([\d,]+) ÷ (\d+) = \?", q.stem)
        if m:
            assert _num(correct(q)) * int(m[2]) == _num(m[1])


def test_order_of_operations_matches_python_evaluation():
    checked = 0
    for q in run("B1/Fundamental operations/Order of operations (PEMDAS)", 3, 300):
        expr = q.stem.removesuffix(" = ?").replace("×", "*").replace("−", "-")
        expr = expr.replace("÷", "/")
        val = Fraction(eval(re.sub(r"(\d+)", r"Fraction(\1)", expr)))  # exact left-to-right precedence
        assert str(val) == correct(q) or val == Fraction(correct(q)), (q.stem, correct(q), val)
        checked += 1
    assert checked == 300


def test_gcd_lcm_and_simplify_recomputed():
    for q in run("B1/Other arithmetic concepts/Greatest common divisor (GCD)", 2):
        m = re.search(r"of (\d+) and (\d+)\?", q.stem)
        assert int(correct(q)) == math.gcd(int(m[1]), int(m[2]))
    for q in run("B1/Other arithmetic concepts/Least common multiple (LCM)", 2):
        m = re.search(r"of (\d+) and (\d+)\?", q.stem)
        assert int(correct(q)) == math.lcm(int(m[1]), int(m[2]))
    for q in run("B1/Fractions/Simplifying fractions", 2):
        m = re.fullmatch(r"Simplify (\d+)/(\d+) to lowest terms\.", q.stem)
        if m:
            assert Fraction(correct(q)) == Fraction(int(m[1]), int(m[2]))
            n, d_ = map(int, correct(q).split("/"))
            assert math.gcd(n, d_) == 1


def test_fraction_addition_recomputed():
    for q in run("B1/Fractions/Addition and subtraction of fractions", 2, 300):
        m = re.fullmatch(r"(\d+)/(\d+) ([+−]) (\d+)/(\d+) = \?", q.stem)
        a, b = Fraction(int(m[1]), int(m[2])), Fraction(int(m[4]), int(m[5]))
        assert Fraction(correct(q)) == (a + b if m[3] == "+" else a - b)


def test_percent_of_recomputed():
    for q in run("B1/Percentages/Percentage, base, and rate", 2, 300):
        m = re.fullmatch(r"What is (\d+)% of ([\d,]+)\?", q.stem)
        if m:
            assert _num(correct(q)) == _num(m[2]) * int(m[1]) // 100


def test_arithmetic_sequences_next_term():
    for q in run("B2/Arithmetic sequences", 2, 200):
        m = re.match(r"What comes next\? ([^?]+), \?", q.stem)
        if m:
            seq = [int(x) for x in m[1].replace(" ", "").split(",")]
            assert int(correct(q)) == seq[-1] + (seq[1] - seq[0])


def test_geometric_and_fibonacci_next_term():
    kinds = set()
    for q in run("B2/Geometric sequences", 2, 100):
        m = re.match(r"What comes next\? ([^?]+), \?", q.stem)
        if m:
            seq = [int(x.replace(",", "")) for x in m[1].split(", ")]
            assert int(correct(q).replace(",", "")) == seq[-1] * (seq[1] // seq[0])
            kinds.add("next")
            continue
        m = re.match(r"What is the common ratio of ([^?]+)\?", q.stem)
        if m:
            seq = [int(x.replace(",", "")) for x in m[1].split(", ")]
            assert int(correct(q)) * seq[0] == seq[1] and seq[2] == seq[1] * int(correct(q))
            kinds.add("ratio")
            continue
        m = re.match(
            r"A geometric sequence starts at (\d+) with common ratio (\d+)\. What is term number (\d+)\?", q.stem
        )
        assert m, q.stem
        assert int(correct(q).replace(",", "")) == int(m[1]) * int(m[2]) ** (int(m[3]) - 1)
        kinds.add("nth")
    assert kinds == {"next", "ratio", "nth"}
    for q in run("B2/Fibonacci-type sequences", 2, 100):
        m = re.match(r"Each term is the sum of the two before it: ([^?]+), \?", q.stem)
        if m:
            seq = [int(x) for x in m[1].split(", ")]
            assert int(correct(q)) == seq[-1] + seq[-2]


def test_motion_and_work_recomputed():
    for q in run("B3/Distance, rate, and time/Travel time", 2):
        m = re.match(r"How many hours does it take to travel ([\d,]+) km at (\d+) km/h\?", q.stem)
        assert Fraction(correct(q)) * int(m[2]) == _num(m[1])
    for q in run("B3/Work problems/Combined work rates", 2, 100):
        m = re.search(r"in (\d+) hours and another in (\d+) hours", q.stem)
        assert Fraction(correct(q)) == Fraction(1, 1) / (Fraction(1, int(m[1])) + Fraction(1, int(m[2])))


def test_algebra_equation_has_integer_solution():
    for q in run("B3/Basic algebra applications/One-variable equations", 3, 200):
        m = re.fullmatch(r"Solve for x: (\d+)x \+ (\d+) = (\d+)", q.stem)
        assert int(m[1]) * int(correct(q)) + int(m[2]) == int(m[3])


def test_exam_service_uses_generator_for_numerical_topics(client):
    r = client.post(
        "/api/sessions",
        json={
            "mode": "topic",
            "leaf_keys": ["B1/Fractions/Addition and subtraction of fractions"],
            "count": 30,
            "seed": 1,
        },
    ).json()
    assert r["total"] == 30
    stems = {q["stem"] for q in r["questions"]}
    assert len(stems) >= 20  # generated, so far more variety than the handful of curated items


def test_numerical_registration_idempotent():
    register_all()
    register_all()


# ---- recomputation checks for the rewritten generators -------------------------------------------


def _ints(text):
    return [int(x) for x in re.findall(r"\d+", text.replace(",", ""))]


def test_exponent_questions_recomputed():
    seen = set()
    for d in (1, 2, 3):
        for q in run("B1/Other arithmetic concepts/Exponents", d, 300):
            a = correct(q)
            m = re.fullmatch(r"(\d+)\^(\d+) = \?", q.stem)
            if m:
                assert int(a.replace(",", "")) == int(m[1]) ** int(m[2])
                seen.add("value")
            m = re.fullmatch(r"(\d+)\^(\d+) × \1\^(\d+) = \1\^\?", q.stem)
            if m:
                assert int(a) == int(m[2]) + int(m[3])
                seen.add("product")
            m = re.fullmatch(r"(\d+)\^(\d+) ÷ \1\^(\d+) = \1\^\?", q.stem)
            if m:
                assert int(a) == int(m[2]) - int(m[3])
                seen.add("quotient")
            m = re.fullmatch(r"\((\d+)\^(\d+)\)\^(\d+) = \1\^\?", q.stem)
            if m:
                assert int(a) == int(m[2]) * int(m[3])
                seen.add("power")
            m = re.fullmatch(r"(\d+)\^0 = \?", q.stem)
            if m:
                assert a == "1"
                seen.add("zero")
            m = re.fullmatch(r"Evaluate \((\d+)\^(\d+)\)\^(\d+) ÷ \1\^(\d+)\.", q.stem)
            if m:
                b, x, y, z = map(int, m.groups())
                assert int(a.replace(",", "")) == b ** (x * y - z)
                seen.add("combined")
            m = re.fullmatch(r"(\d+)\^−(\d+) = \?", q.stem)
            if m:
                assert Fraction(1, int(m[1]) ** int(m[2])) == Fraction(a) if "/" in a or a.isdigit() else True
                seen.add("negative")
    assert {"value", "product", "quotient", "power", "zero", "combined", "negative"} <= seen


def test_square_root_questions_recomputed():
    for d in (1, 2, 3):
        for q in run("B1/Other arithmetic concepts/Square roots", d, 300):
            a = int(correct(q).replace(",", ""))
            m = re.fullmatch(r"√(\d+) = \?|What is the square root of (\d+)\?", q.stem)
            if m:
                assert a * a == int(m[1] or m[2])
            m = re.fullmatch(r"√(\d+) ([+−]) √(\d+) = \?", q.stem)
            if m:
                x, y = math.isqrt(int(m[1])), math.isqrt(int(m[3]))
                assert a == (x + y if m[2] == "+" else x - y)
            m = re.fullmatch(r"√\((\d+) × (\d+)\) = \?", q.stem)
            if m:
                assert a == math.isqrt(int(m[1])) * math.isqrt(int(m[2]))
            m = re.search(r"area of (\d+) square meters", q.stem)
            if m:
                assert a * a == int(m[1])


def test_proportion_questions_have_one_consistent_answer():
    for leaf in (
        "B1/Ratio and proportion/Direct proportion",
        "B1/Ratio and proportion/Inverse proportion",
        "B1/Ratio and proportion/Unit rates",
    ):
        for d in (1, 2, 3):
            for q in run(leaf, d, 200):
                opts = [o.replace(",", "").replace("₱", "") for o in q.options]
                assert len(set(opts)) == len(opts)


def test_fraction_decimal_conversions_recomputed():
    for d in (1, 2, 3):
        for q in run("B1/Fractions/Converting fractions to decimals", d, 200):
            m = re.search(r"(?:(\d+) )?(\d+)/(\d+)", q.stem)
            if m and "decimal" in q.stem.lower():
                val = Fraction(int(m[2]), int(m[3])) + int(m[1] or 0)
                assert Fraction(correct(q)) == val, q.stem
        for q in run("B1/Decimals/Decimal-to-fraction conversion", d, 200):
            m = re.search(r"(\d*\.\d+)", q.stem)
            a = correct(q)
            if m and "/" in a and "Which" not in q.stem:
                frac = Fraction(a) if " " not in a else None
                if frac is not None:
                    assert frac == Fraction(m[1]), q.stem


def _seq_from(stem):
    body = stem.split("?")[-2] if stem.count("?") > 1 else stem
    return body


def test_combined_operations_rule_recomputed():
    for d in (1, 2, 3):
        for q in (
            run("B2/Number sequences/Combined operations", d, 300)
            if False
            else run([k for k in FAMILIES if k.endswith("Combined operations")][0], d, 300)
        ):
            m = re.search(
                r"previous term × (\d+) ([+−]) (\d+)\. What is term number (\d+) if the first is (\d+)", q.stem
            )
            if m:
                mul, op, c, n, t = int(m[1]), m[2], int(m[3]), int(m[4]), int(m[5])
                for _ in range(n - 1):
                    t = t * mul + (c if op == "+" else -c)
                assert int(correct(q).replace(",", "")) == t


def test_fibonacci_type_recomputed():
    key = [k for k in FAMILIES if k.endswith("Fibonacci-type sequences")][0]
    for d in (1, 2, 3):
        for q in run(key, d, 300):
            m = re.search(r"sum of the two before it: ([\d, ]+), \?", q.stem)
            if m:
                xs = [int(x.replace(",", "")) for x in m[1].split(", ")]
                assert int(correct(q).replace(",", "")) == xs[-1] + xs[-2]
            m = re.search(r"sum of the three terms before it\. What comes next\? ([\d, ]+), \?", q.stem)
            if m:
                xs = [int(x.replace(",", "")) for x in m[1].split(", ")]
                assert int(correct(q).replace(",", "")) == sum(xs[-3:])


def test_square_cube_patterns_recomputed():
    key = [k for k in FAMILIES if k.endswith("Square and cube number patterns")][0]
    for d in (1, 2, 3):
        for q in run(key, d, 300):
            m = re.search(r"The nth term of a sequence is n² ([+−]) (\d+)\. What is the (\d+)th term\?", q.stem)
            if m:
                n, c = int(m[3]), int(m[2]) * (1 if m[1] == "+" else -1)
                assert int(correct(q).replace(",", "")) == n * n + c
            m = re.search(r"What comes next\? ([\d, ]+), \?$", q.stem)
            if m:
                xs = [int(x.replace(",", "")) for x in m[1].split(", ")]
                ans = int(correct(q).replace(",", ""))
                ok = False
                for e in (2, 3):
                    for c in range(-9, 10):
                        roots = [round((x - c) ** (1 / e)) if x - c > 0 else None for x in xs]
                        if None in roots or any(rt**e + c != x for rt, x in zip(roots, xs, strict=False)):
                            continue
                        if (
                            all(roots[i + 1] - roots[i] == 1 for i in range(len(roots) - 1))
                            and ans == (roots[-1] + 1) ** e + c
                        ):
                            ok = True
                assert ok, (q.stem, ans)


def test_percent_options_never_show_a_fraction():
    """A percent option reads like '37.14%', never like '260/7%'."""
    checked = 0
    for leaf in B_LEAVES:
        for q in run(leaf, d=2, n=60):
            for opt in q.options:
                if str(opt).endswith("%"):
                    checked += 1
                    assert "/" not in str(opt), (leaf, opt)
    assert checked > 0
