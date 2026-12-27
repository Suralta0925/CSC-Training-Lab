"""B1 number systems. The printed numbers are parsed again here, with code that does not use the generator's classes."""

import math
import random
import re
from fractions import Fraction

import pytest
from app.generators import numerical, registry
from app.validators.question import validate

LEAVES = ["Natural numbers", "Whole numbers", "Integers", "Rational numbers", "Irrational numbers", "Real numbers"]
KEYS = [f"B1/Number systems/{n}" for n in LEAVES]
SETS = ["natural numbers", "whole numbers", "integers", "rational numbers", "real numbers"]


@pytest.fixture(scope="module", autouse=True)
def _register():
    registry.clear()
    numerical.register_all()
    yield
    registry.clear()


def drawn(key, d, n=100):
    out = []
    for s in range(n):
        r = random.Random(s * 13 + d)
        out.append(registry.get(key).generate(key, d, r).shuffled(r))
    return out


def classify(text):
    """Returns ('q', Fraction) for a rational number, 'irrational' or 'nonreal'."""
    t = text.replace("−", "-").strip()
    if t.startswith("√-"):
        return "nonreal", None
    if "π" in t:
        return "irrational", None
    if "√" in t:
        m = re.search(r"√(\d+)", t)
        n = int(m[1])
        if t == f"√{n}":
            s = math.isqrt(n)
            return ("q", Fraction(s)) if s * s == n else ("irrational", None)
        assert math.isqrt(n) ** 2 != n  # the printed sums and multiples use non-squares only
        return "irrational", None
    if t.endswith("…"):
        digits = t[2:-1]
        for p in (1, 2):
            block = digits[:p]
            if block * (len(digits) // p) == digits[: len(digits) // p * p] and len(digits) % p == 0:
                return "q", Fraction(int(block), 10**p - 1)
        raise AssertionError(text)
    return "q", Fraction(t)


def is_integer(c):
    return c[0] == "q" and c[1].denominator == 1


def is_whole(c):
    return is_integer(c) and c[1] >= 0


def is_natural(c):
    return is_integer(c) and c[1] >= 1


def is_rational(c):
    return c[0] == "q"


def is_irrational(c):
    return c[0] == "irrational"


def is_real(c):
    return c[0] != "nonreal"


def only_right(q, pred):
    right = [o for o in q.options if pred(classify(o))]
    assert right == [q.options[q.answer]], (q.stem, q.options)


def only_wrong(q, pred):
    odd = [o for o in q.options if not pred(classify(o))]
    assert odd == [q.options[q.answer]], (q.stem, q.options)


@pytest.mark.parametrize("key", KEYS)
def test_questions_are_valid_and_varied(key):
    hashes = set()
    for d in (1, 2, 3):
        for q in drawn(key, d):
            assert validate(q) == [], q.stem
            assert len(set(q.options)) == 4
            hashes.add(q.content_hash())
    assert len(hashes) >= 100


def test_membership_questions_have_exactly_one_right_option():
    rules = {
        "Which of these is a natural number?": (only_right, is_natural),
        "Which of these is NOT a natural number?": (only_wrong, is_natural),
        "Which of these is a whole number?": (only_right, is_whole),
        "Which of these is an integer?": (only_right, is_integer),
        "Which of these is NOT an integer?": (only_wrong, is_integer),
        "Which of these can be written as a fraction of two integers?": (only_right, is_rational),
        "Which of these is NOT a rational number?": (only_wrong, is_rational),
        "Which of these is an irrational number?": (only_right, is_irrational),
        "Which of these is NOT an irrational number?": (only_wrong, is_irrational),
        "Which of these is NOT a real number?": (only_wrong, is_real),
    }
    seen = set()
    for key in KEYS:
        for d in (1, 2, 3):
            for q in drawn(key, d, 150):
                if q.stem in rules:
                    check, pred = rules[q.stem]
                    check(q, pred)
                    seen.add(q.stem)
    assert seen == set(rules), set(rules) - seen


def test_counting_and_ordering_answers():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("B1/Number systems/Natural numbers", d, 200):
            a = q.options[q.answer].replace(",", "")
            m = re.match(r"What is the natural number that comes right after ([\d,]+)\?", q.stem)
            if m:
                assert int(a) == int(m[1].replace(",", "")) + 1
                n += 1
            m = re.match(r"How many natural numbers are there between (\d+) and (\d+)", q.stem)
            if m:
                lo, hi = int(m[1]), int(m[2])
                assert int(a) == len([x for x in range(1, hi + 1) if lo < x < hi])
                n += 1
            m = re.match(r"What is the sum of the first (\d+) natural numbers", q.stem)
            if m:
                assert int(a) == sum(range(1, int(m[1]) + 1))
                n += 1
        for q in drawn("B1/Number systems/Whole numbers", d, 200):
            a = q.options[q.answer]
            m = re.match(r"How many whole numbers are less than (\d+)\?", q.stem)
            if m:
                assert int(a) == len([x for x in range(0, int(m[1]))])
                n += 1
            m = re.match(r"How many whole numbers are there from (\d+) to (\d+),", q.stem)
            if m:
                assert int(a) == len(range(int(m[1]), int(m[2]) + 1))
                n += 1
            if q.stem.startswith("Which of these whole numbers is NOT a natural number"):
                assert a == "0" and all(int(o) >= 1 for o in q.options if o != "0")
                n += 1
        for q in drawn("B1/Number systems/Integers", d, 200):
            a = q.options[q.answer]
            m = re.match(r"Which integer lies between (\S+) and (\S+)\?", q.stem)
            if m:
                lo, hi = int(m[1].replace("−", "-")), int(m[2].replace("−", "-"))
                assert [int(o.replace("−", "-")) for o in q.options if lo < int(o.replace("−", "-")) < hi] == [
                    int(a.replace("−", "-"))
                ]
                n += 1
            m = re.match(r"How many integers are there from (\S+) to (\S+), including", q.stem)
            if m:
                assert int(a) == len(range(int(m[1].replace("−", "-")), int(m[2]) + 1))
                n += 1
            m = re.match(r"Which of these integers is the smallest\? (.+)", q.stem)
            if m:
                vals = [int(x.replace("−", "-")) for x in m[1].split(", ")]
                assert int(a.replace("−", "-")) == min(vals) and sorted(
                    int(o.replace("−", "-")) for o in q.options
                ) == sorted(vals)
                n += 1
    assert n > 150


def test_rational_and_irrational_answers():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("B1/Number systems/Rational numbers", d, 250):
            a = q.options[q.answer]
            m = re.match(r"Write the repeating decimal (\S+) as a fraction in lowest terms\.", q.stem)
            if m:
                assert classify(a.replace("/", "/")) and Fraction(a.replace("−", "-")) == classify(m[1])[1]
                assert Fraction(a).numerator == int(a.split("/")[0])  # printed in lowest terms
                for o in q.options:
                    if o != a:
                        assert Fraction(o) != classify(m[1])[1]
                n += 1
            m = re.match(r"Which rational number lies between (\S+) and (\S+)\?", q.stem)
            if m:
                lo, hi = Fraction(m[1]), Fraction(m[2])
                assert [o for o in q.options if lo < Fraction(o) < hi] == [a]
                n += 1
        for q in drawn("B1/Number systems/Irrational numbers", d, 250):
            a = q.options[q.answer]
            m = re.match(r"Between which two consecutive integers does √(\d+) lie\?", q.stem)
            if m:
                s = math.isqrt(int(m[1]))
                assert a == f"{s} and {s + 1}" and math.isqrt(int(m[1])) ** 2 != int(m[1])
                n += 1
            if q.stem.startswith("Which of these products is a rational number?"):

                def rational_product(o):
                    x, y = (int(v) for v in re.findall(r"√(\d+)", o))
                    return math.isqrt(x * y) ** 2 == x * y

                assert [o for o in q.options if rational_product(o)] == [a]
                n += 1
            if q.stem.startswith("The sum of the rational number"):
                assert a == "irrational"
                n += 1
    assert n > 120


def test_smallest_set_questions():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("B1/Number systems/Real numbers", d, 200):
            m = re.match(r"Which of these sets is the smallest one that contains (?:all of )?(.+)\?", q.stem)
            if not m:
                continue
            cls = [classify(x) for x in m[1].split(", ")]
            need = max(
                (0 if is_natural(c) else 1 if is_whole(c) else 2 if is_integer(c) else 3 if is_rational(c) else 4)
                for c in cls
            )
            contains = [SETS.index(o) >= need for o in q.options]
            smallest = min(SETS.index(o) for o, ok in zip(q.options, contains, strict=False) if ok)
            assert SETS.index(q.options[q.answer]) == smallest == need
            n += 1
    assert n > 40
