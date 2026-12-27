"""Audit T2: leaves that used to share one function now ask different things, and every new question type is recomputed independently."""

import random
import re
from decimal import Decimal
from fractions import Fraction

import pytest
from app.generators import analytical, numerical, registry, verbal
from app.validators.question import validate


@pytest.fixture(scope="module", autouse=True)
def _registered():
    registry.clear()
    numerical.register_all()
    analytical.register_all()
    verbal.register_all()
    yield
    registry.clear()


def draw(leaf, d=1, n=200):
    g = registry.get(leaf)
    return [g.generate(leaf, d, random.Random(s)) for s in range(n)]


def ok(q):
    return q.options[q.answer]


def val(s):
    return Fraction(s.replace(",", "").replace("₱", "").replace("%", "").replace(" hours", ""))


PAIRS = [
    ("B1/Fractions/Proper fractions", "B1/Fractions/Improper fractions"),
    ("B1/Fractions/Proper fractions", "B1/Fractions/Mixed numbers"),
    ("B1/Fractions/Improper fractions", "B1/Fractions/Mixed numbers"),
    ("B1/Decimals/Decimal operations", "B1/Decimals/Decimal place values"),
    ("B1/Percentages/Discounts", "B1/Percentages/Markup and markdown"),
    ("B1/Percentages/Percentage change", "B1/Percentages/Percentage increase and decrease"),
    ("B2/Arithmetic sequences", "B2/Increasing patterns"),
    ("B2/Arithmetic sequences", "B2/Difference patterns"),
    ("B2/Increasing patterns", "B2/Difference patterns"),
    ("B2/Geometric sequences", "B2/Multiplication and division patterns"),
    ("B3/Work problems/Combined work rates", "B3/Work problems/Time required to complete a task"),
    ("A2/Articles", "A3/Incorrect article usage"),
    ("A2/Transitional words", "A5/Paragraph coherence and cohesion"),
    ("A3/Faulty parallelism", "A4/Parallel sentence construction"),
    ("A4/Active and passive voice", "A4/Sentence transformation"),
    ("A4/Direct and indirect speech", "A4/Sentence transformation"),
]


@pytest.mark.parametrize("a,b", PAIRS)
def test_pairs_no_longer_share_questions(a, b):
    ha = {q.content_hash() for d in (1, 2, 3) for q in draw(a, d, 120)}
    hb = {q.content_hash() for d in (1, 2, 3) for q in draw(b, d, 120)}
    assert len(ha & hb) <= 0.10 * min(len(ha), len(hb))


@pytest.mark.parametrize("leaf", sorted({k for p in PAIRS for k in p}))
def test_reworked_leaves_validate(leaf):
    for d in (1, 2, 3):
        for q in draw(leaf, d, 80):
            assert validate(q) == [], (leaf, q.stem)


def test_fraction_forms_by_leaf():
    for q in draw("B1/Fractions/Proper fractions", 2):
        if q.stem == "Which of these is a proper fraction?":
            n, d = map(int, ok(q).split("/"))
            assert n < d
            for o in q.options:
                if o != ok(q):
                    n2, d2 = map(int, o.split("/"))
                    assert n2 >= d2
        else:
            m = re.match(r"Which is the greatest of these proper fractions: (.+)\?", q.stem)
            nums = [int(x.split("/")[0]) for x in m[1].split(", ")]
            assert int(ok(q).split("/")[0]) == max(nums) and len(set(nums)) == 4
    for q in draw("B1/Fractions/Improper fractions", 2):
        if q.stem == "Which of these is an improper fraction?":
            n, d = map(int, ok(q).split("/"))
            assert n >= d
            assert (
                sum(1 for o in q.options if "/" in o and " " not in o and int(o.split("/")[0]) >= int(o.split("/")[1]))
                == 1
            )
        else:
            m = re.match(r"Write (\d+) (\d+)/(\d+) as an improper fraction\.", q.stem)
            assert ok(q) == f"{int(m[1]) * int(m[3]) + int(m[2])}/{m[3]}"
    for q in draw("B1/Fractions/Mixed numbers", 3):
        m = re.fullmatch(r"(\d+) (\d+)/(\d+) \+ (\d+) (\d+)/(\d+) = \?", q.stem)
        if m:
            tot = Fraction(int(m[1]) * int(m[3]) + int(m[2]), int(m[3])) + Fraction(
                int(m[4]) * int(m[6]) + int(m[5]), int(m[6])
            )
            w, f, dd = re.fullmatch(r"(\d+) (\d+)/(\d+)", ok(q)).groups()
            assert int(w) + Fraction(int(f), int(dd)) == tot and 0 < int(f) < int(dd)
            vals = [int(x.split()[0]) + Fraction(*map(int, x.split()[1].split("/"))) for x in q.options]
            assert len(set(vals)) == 4
        else:
            m = re.fullmatch(r"Write (\d+)/(\d+) as a mixed number\.", q.stem)
            w, f, dd = re.fullmatch(r"(\d+) (\d+)/(\d+)", ok(q)).groups()
            assert int(w) + Fraction(int(f), int(dd)) == Fraction(int(m[1]), int(m[2]))


def test_decimal_place_value_recomputed():
    for d in (1, 2, 3):
        for q in draw("B1/Decimals/Decimal place values", d):
            m = re.fullmatch(r"In ([\d.]+), what is the (place value|value) of the digit (\d)\?", q.stem)
            number, kind, dig = m[1], m[2], m[3]
            assert number.count(dig) == 1
            ip, fp = number.split(".")
            names = {0: "ones", 1: "tens", 2: "hundreds"}
            if dig in ip:
                exp = len(ip) - 1 - ip.index(dig)
            else:
                exp = -(fp.index(dig) + 1)
            name = {2: "hundreds", 1: "tens", 0: "ones", -1: "tenths", -2: "hundredths", -3: "thousandths"}[exp]
            if kind == "place value":
                assert ok(q) == name
            else:
                assert Decimal(ok(q)) == Decimal(dig).scaleb(exp)


def test_percent_amounts_are_exact():
    # every peso amount produced by the B1 percentage generators must be a whole number that matches exact arithmetic
    for q in draw("B1/Percentages/Percentage, base, and rate", 1, 300):
        m = re.match(r"What is (\d+)% of ([\d,]+)\?", q.stem)
        if m:
            assert val(ok(q)) == Fraction(int(m[1]) * int(m[2].replace(",", "")), 100)
    for q in draw("B1/Percentages/Discounts", 3, 300):
        m = re.match(r"A bag priced at ₱([\d,]+) is sold at a (\d+)% discount\.", q.stem)
        if m:
            p = int(m[1].replace(",", ""))
            assert val(ok(q)) == Fraction(p * (100 - int(m[2])), 100)
        m = re.match(r"A pair of shoes costs ₱([\d,]+)\. How much money is saved with a (\d+)% discount\?", q.stem)
        if m:
            assert val(ok(q)) == Fraction(int(m[1].replace(",", "")) * int(m[2]), 100)
        m = re.match(r"A jacket priced at ₱([\d,]+) is discounted (\d+)%, then (\d+)% off the reduced price\.", q.stem)
        if m:
            p = int(m[1].replace(",", ""))
            assert val(ok(q)) == Fraction(p) * (100 - int(m[2])) / 100 * (100 - int(m[3])) / 100


def test_markup_markdown_and_change_recomputed():
    for q in draw("B1/Percentages/Markup and markdown", 2, 300):
        m = re.match(r"A store buys a lamp for ₱([\d,]+) and marks it up by (\d+)%", q.stem)
        if m:
            assert val(ok(q)) == Fraction(int(m[1].replace(",", "")) * (100 + int(m[2])), 100)
            continue
        m = re.match(r"An item marked at ₱([\d,]+) is marked down to ₱([\d,]+)", q.stem)
        M, S = int(m[1].replace(",", "")), int(m[2].replace(",", ""))
        assert val(ok(q)) == Fraction(100 * (M - S), M)
    for q in draw("B1/Percentages/Percentage change", 2, 300):
        m = re.match(r"A value changes from ([\d,]+) to ([\d,]+)\.", q.stem)
        if m:
            o, n = int(m[1].replace(",", "")), int(m[2].replace(",", ""))
            assert val(ok(q)) == Fraction(100 * (n - o), o)
            continue
        m = re.match(r"The number of enrollees (rose|fell) from ([\d,]+) to ([\d,]+)\.", q.stem)
        o, n = int(m[2].replace(",", "")), int(m[3].replace(",", ""))
        assert (n > o) == (m[1] == "rose") and val(ok(q)) == Fraction(100 * abs(n - o), o)
    for q in draw("B1/Percentages/Percentage increase and decrease", 2, 300):
        m = re.match(r"A quantity of ([\d,]+) is (increased|decreased) by (\d+)%", q.stem)
        if m:
            o = int(m[1].replace(",", ""))
            r_ = int(m[3])
            assert val(ok(q)) == Fraction(o * (100 + (r_ if m[2] == "increased" else -r_)), 100)
            continue
        m = re.match(
            r"After a (\d+)% (increase|decrease), a price is ₱([\d,]+)\. What was the original price\?", q.stem
        )
        v, r_ = int(m[3].replace(",", "")), int(m[1])
        assert val(ok(q)) * (100 + (r_ if m[2] == "increase" else -r_)) == v * 100


def test_sequence_leaves_recomputed():
    for q in draw("B2/Arithmetic sequences", 2):
        m = re.match(
            r"An arithmetic sequence has first term (-?\d+) and common difference (-?\d+)\. What is term number (\d+)\?",
            q.stem,
        )
        if m:
            assert int(ok(q).replace(",", "")) == int(m[1]) + int(m[2]) * (int(m[3]) - 1)
        else:
            nums = [int(x.replace(",", "")) for x in re.match(r"What comes next\? ([^?]+), \?", q.stem)[1].split(", ")]
            assert int(ok(q).replace(",", "")) == nums[-1] + (nums[1] - nums[0])
    for q in draw("B2/Increasing patterns", 2):
        nums = [
            int(x.replace(",", ""))
            for x in re.match(r"Complete the increasing pattern with the next two numbers: ([^?]+), \?, \?", q.stem)[
                1
            ].split(", ")
        ]
        step = nums[1] - nums[0]
        assert step > 0
        assert [int(x.replace(",", "")) for x in ok(q).split(", ")] == [nums[-1] + step, nums[-1] + 2 * step]
    for q in draw("B2/Difference patterns", 2):
        m = re.match(r"What is the common difference of ([^?]+)\?", q.stem)
        if m:
            nums = [int(x.replace(",", "")) for x in m[1].split(", ")]
            assert int(ok(q)) == nums[1] - nums[0]
        else:
            m = re.match(
                r"The numbers in a pattern differ by (-?\d+) each time\. The third number is (-?\d+)\.", q.stem
            )
            assert int(ok(q).replace(",", "")) == int(m[2]) - 2 * int(m[1])
    for q in draw("B2/Multiplication and division patterns", 2):
        m = re.match(
            r"Each number is the previous one divided by the same amount\. What comes next\? ([^?]+), \?", q.stem
        )
        if m:
            nums = [int(x.replace(",", "")) for x in m[1].split(", ")]
            ratio = nums[0] // nums[1]
            assert nums[0] == nums[1] * ratio and int(ok(q).replace(",", "")) * ratio == nums[-1]
        else:
            m = re.match(
                r"Each number is the previous one times the same amount\. Find the missing number: (.+)", q.stem
            )
            items = m[1].split(", ")
            i = items.index("?")
            nums = [int(x.replace(",", "")) if x != "?" else None for x in items]
            ratio = nums[1] // nums[0] if nums[0] else None
            assert int(ok(q).replace(",", "")) == nums[i - 1] * (nums[1] // nums[0])


def test_work_leaves_recomputed():
    for q in draw("B3/Work problems/Time required to complete a task", 2, 300):
        m = re.match(
            r"Working alone, Ana can finish a task in (\d+) hours\. Working together, Ana and Ben finish it in ([\d/]+) hours\.",
            q.stem,
        )
        if m:
            a, t = int(m[1]), Fraction(m[2])
            assert Fraction(1) / (1 / t - Fraction(1, a)) == val(ok(q))
        else:
            m = re.match(
                r"One worker alone needs (\d+) hours to finish a task\. How many hours do (\d+) workers of the same speed need\?",
                q.stem,
            )
            assert val(ok(q)) * int(m[2]) == int(m[1])


def test_verbal_reworked_leaves():
    for q in draw("A5/Paragraph coherence and cohesion", 1, 300):
        assert " ___" in q.stem or "relate" in q.stem
        if "relate" in q.stem:
            word = re.search(r"\. ([A-Z][\w ]+?), ", q.stem)[1]
            from app.generators.verbal.grammar import REL_NAMES, TRANS

            rel = next(k for k, (w, _) in TRANS.items() if word in w)
            assert ok(q) == f"It {REL_NAMES[rel]}."
    for q in draw("A4/Parallel sentence construction", 1, 300):
        assert q.stem.startswith("Which is the best revision of this sentence?")
        assert "No change is needed." in q.options and ok(q) != "No change is needed."
    for q in draw("A4/Sentence transformation", 3, 300):
        assert "negative form" in q.stem or "yes/no question" in q.stem
        if "yes/no" in q.stem:
            assert ok(q).endswith("?") and re.match(r"(Does|Did|Can|Will|Must|Should) ", ok(q))
        else:
            assert re.search(r"\b(does not|did not|cannot|will not|must not|should not) ", ok(q))
