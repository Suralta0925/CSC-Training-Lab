"""Numerical generators: validity, variety, determinism, and independent recomputation of answers."""
import json
import math
import random
import re
from fractions import Fraction
from pathlib import Path

import pytest

from app.generators.numerical import FAMILIES as _ALL, register_all

FAMILIES = {k: v for k, v in _ALL.items() if k.startswith("B")}   # the table is shared with other subjects
from app.generators.numerical.helpers import FamilyGenerator
from app.validators.question import validate

SEED = Path(__file__).resolve().parents[1] / "app" / "resources" / "seed" / "syllabus.json"
B_LEAVES = [leaf["key"] for s in json.loads(SEED.read_text()) if s["code"] == "B" for leaf in s["leaves"]]
GEN = FamilyGenerator()


def correct(q):
    return q.options[q.answer]


def run(leaf, d=1, n=200):
    return [GEN.generate(leaf, d, random.Random(s)) for s in range(n)]


def test_every_non_conceptual_numerical_leaf_has_a_generator():
    missing = [k for k in B_LEAVES if k not in FAMILIES]
    assert all(k.startswith("B1/Number systems/") for k in missing), missing   # conceptual items stay curated
    assert len(missing) == 6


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
        val = Fraction(eval(re.sub(r"(\d+)", r"Fraction(\1)", expr)))   # exact left-to-right precedence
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
            assert int(correct(q).replace(",", "")) == seq[-1] * (seq[1] // seq[0]); kinds.add("next")
            continue
        m = re.match(r"What is the common ratio of ([^?]+)\?", q.stem)
        if m:
            seq = [int(x.replace(",", "")) for x in m[1].split(", ")]
            assert int(correct(q)) * seq[0] == seq[1] and seq[2] == seq[1] * int(correct(q)); kinds.add("ratio")
            continue
        m = re.match(r"A geometric sequence starts at (\d+) with common ratio (\d+)\. What is term number (\d+)\?", q.stem)
        assert m, q.stem
        assert int(correct(q).replace(",", "")) == int(m[1]) * int(m[2]) ** (int(m[3]) - 1); kinds.add("nth")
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
    r = client.post("/api/sessions", json={"mode": "topic", "leaf_keys": ["B1/Fractions/Addition and subtraction of fractions"], "count": 30, "seed": 1}).json()
    assert r["total"] == 30
    stems = {q["stem"] for q in r["questions"]}
    assert len(stems) >= 20          # generated, so far more variety than the handful of curated items


def test_numerical_registration_idempotent():
    register_all(); register_all()
