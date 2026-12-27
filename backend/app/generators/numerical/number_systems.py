"""B1 number systems: natural, whole, integers, rational, irrational and real numbers.

Every number is built from its structure (an exact fraction, or a marker for an irrational or non-real value), so its sets are
computed, never typed in. The tests re-read the printed text with a separate parser and check the answer again.
"""

import math
from fractions import Fraction

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk

S = "B1/Number systems"
MINUS = "−"
CHAIN = ["natural number", "whole number", "integer", "rational number", "irrational number"]
SET_NAMES = {
    "natural": "natural numbers",
    "whole": "whole numbers",
    "integer": "integers",
    "rational": "rational numbers",
    "irrational": "irrational numbers",
    "real": "real numbers",
}


class Num:
    """text is what the learner sees; value is an exact Fraction, or None for an irrational or non-real number."""

    def __init__(self, text, value=None, kind="rational"):
        self.text, self.value, self.kind = text, value, kind  # kind: rational | irrational | nonreal

    @property
    def real(self):
        return self.kind != "nonreal"

    @property
    def rational(self):
        return self.kind == "rational"

    @property
    def irrational(self):
        return self.kind == "irrational"

    @property
    def integer(self):
        return self.rational and self.value.denominator == 1

    @property
    def whole(self):
        return self.integer and self.value >= 0

    @property
    def natural(self):
        return self.integer and self.value >= 1

    def smallest(self) -> str:
        if self.natural:
            return "natural number"
        if self.whole:
            return "whole number"
        if self.integer:
            return "integer"
        if self.rational:
            return "rational number"
        if self.irrational:
            return "irrational number"
        return "number that is not real"

    def level(self) -> int:
        return {"natural number": 0, "whole number": 1, "integer": 2, "rational number": 3, "irrational number": 4}.get(
            self.smallest(), 5
        )


def sgn(n):
    return MINUS + str(abs(n)) if n < 0 else str(n)


def whole_(n):
    return Num(sgn(n), Fraction(n))


def frac_(p, q):
    v = Fraction(p, q)
    return Num(f"{sgn(v.numerator)}/{v.denominator}", v)


def dec_(x100, places):
    v = Fraction(x100, 10**places)
    s = f"{abs(x100) // 10**places}.{str(abs(x100) % 10**places).zfill(places)}"
    return Num((MINUS if x100 < 0 else "") + s, v)


def rec_(rep: int, width: int):
    v = Fraction(rep, 10**width - 1)
    digits = str(rep).zfill(width)
    return Num("0." + digits * 3 + "…", v)


def root_(n):
    s = math.isqrt(n)
    if s * s == n:
        return Num(f"√{n}", Fraction(s))
    return Num(f"√{n}", None, "irrational")


def nonreal_(n):
    return Num(f"√{MINUS}{n}", None, "nonreal")


def pi_(r):
    forms = ["π", "2π", "π + 1", "π − 3", "3π"]
    return Num(r.choice(forms), None, "irrational")


def irr_sum(r):
    a = r.choice([2, 3, 5, 6, 7, 10])
    return Num(r.choice([f"√{a} + 1", f"√{a} − 2", f"2√{a}", f"1 + √{a}"]), None, "irrational")


NONSQ = [n for n in range(2, 80) if math.isqrt(n) ** 2 != n]


def draw(r, kind, d=1) -> Num:
    hi = {1: 40, 2: 200, 3: 999}[d]
    if kind == "natural":
        return whole_(r.randint(1, hi))
    if kind == "zero":
        return whole_(0)
    if kind == "negint":
        return whole_(-r.randint(1, max(9, hi // 4)))
    if kind == "frac":
        q = r.randint(2, 12 if d < 3 else 20)
        p = r.randint(1, 3 * q)
        while Fraction(p, q).denominator == 1:
            p = r.randint(1, 3 * q)
        return frac_(r.choice([1, -1]) * p if d > 1 else p, q)
    if kind == "dec":
        places = 1 if d == 1 else r.choice([1, 2])
        x = r.randint(1, 9 * 10**places) if d == 1 else r.randint(11, 400)
        while x % 10 == 0:  # no trailing zero, and never a whole number
            x += 1
        return dec_(x * r.choice([1, -1]) if d > 1 else x, places)
    if kind == "rec":
        if r.random() < 0.5:
            return rec_(r.randint(1, 8), 1)
        rep = r.randint(1, 98)
        while rep % 11 == 0:
            rep = r.randint(1, 98)
        return rec_(rep, 2)
    if kind == "squareroot":
        return root_(r.randint(2, 6 + 3 * d) ** 2)
    if kind == "irrroot":
        return root_(r.choice(NONSQ))
    if kind == "pi":
        return pi_(r)
    if kind == "irrsum":
        return irr_sum(r)
    if kind == "irrational":
        return r.choice([lambda: root_(r.choice(NONSQ)), lambda: pi_(r), lambda: irr_sum(r)])()
    if kind == "nonreal":
        return nonreal_(r.choice([1, 4, 9, 16, 25, 2, 3, 5]))
    raise ValueError(kind)


RATIONAL_KINDS = ["natural", "zero", "negint", "frac", "dec", "rec", "squareroot"]


def with_property(r, d, pred, kinds, n):
    """n distinct numbers, all satisfying pred, drawn from the listed kinds."""
    out, seen = [], set()
    for _ in range(200):
        x = draw(r, r.choice(kinds), d)
        if pred(x) and x.text not in seen:
            seen.add(x.text)
            out.append(x)
            if len(out) == n:
                return out
    raise GenerationError("could not find enough numbers")


def describe(x: Num) -> str:
    base = f"{x.text} is " + ("an " if x.smallest()[0] in "aeiou" else "a ") + x.smallest()
    if x.text.startswith("√") and x.rational:
        base = (
            f"{x.text} = {x.value} and {x.value} is " + ("an " if x.smallest()[0] in "aeiou" else "a ") + x.smallest()
        )
    if x.text.startswith("0.") and x.text.endswith("…"):
        base += f" ({x.text} repeats, so it equals {x.value.numerator}/{x.value.denominator})"
    if x.kind == "nonreal":
        base = f"{x.text} is not a real number: no real number squared gives a negative number"
    return base + "."


def choose(r, d, stem, right, wrong_list, why_right, *, concept, tip, k):
    """right: one Num; wrong_list: three Nums (each wrong for the stem)."""
    wrongs = [(w.text, describe(w) + " " + why_right[1]) for w in wrong_list]
    return mk(k, d, stem, right.text, wrongs, describe(right) + " " + why_right[0], concept=concept, tip=tip, show=str)


# ------------------------------------------------------------------------ natural numbers
NAT_T = "Natural numbers are the counting numbers 1, 2, 3, …; zero, negatives, fractions and decimals are not natural."


@fam(S, "Natural numbers", concept="Natural numbers", tip=NAT_T)
def natural_members(r, d, k):
    non = ["zero", "negint", "frac", "dec"] if d < 3 else ["zero", "negint", "frac", "dec", "rec", "irrroot"]
    if r.random() < 0.5:
        ok = with_property(r, d, lambda x: x.natural, ["natural"] if d == 1 else ["natural", "squareroot"], 1)[0]
        bad = with_property(r, d, lambda x: not x.natural, non, 3)
        return choose(
            r,
            d,
            "Which of these is a natural number?",
            ok,
            bad,
            ("It is one of the counting numbers.", "It is not a counting number."),
            concept="Natural numbers",
            tip=NAT_T,
            k=k,
        )
    good = with_property(r, d, lambda x: x.natural, ["natural"] if d == 1 else ["natural", "squareroot"], 3)
    odd = with_property(r, d, lambda x: not x.natural, non, 1)[0]
    return mk(
        k,
        d,
        "Which of these is NOT a natural number?",
        odd.text,
        [(g.text, describe(g)) for g in good],
        describe(odd) + " Natural numbers start at 1.",
        concept="Natural numbers",
        tip=NAT_T,
        show=str,
    )


@fam(S, "Natural numbers", concept="Natural numbers", tip=NAT_T)
def natural_counting(r, d, k):
    kind = r.choice(["between", "sum", "smallest", "next"] if d > 1 else ["smallest", "next", "between"])
    if kind == "smallest":
        return mk(
            k,
            d,
            "What is the smallest natural number?",
            1,
            [
                (0, "Zero is a whole number, not a natural number."),
                (-1, "Negative numbers are not natural."),
                (2, "The counting numbers start at 1, not 2."),
            ],
            "The natural numbers are 1, 2, 3, …",
            concept="Natural numbers",
            tip=NAT_T,
        )
    if kind == "next":
        n = r.randint(9, {1: 99, 2: 999, 3: 99999}[d])
        return mk(
            k,
            d,
            f"What is the natural number that comes right after {n:,}?",
            n + 1,
            [(n - 1, "That is the natural number before it."), (n + 2, "That skips one."), (n * 2, "That doubles it.")],
            f"{n:,} + 1 = {n + 1:,}.",
            concept="Natural numbers",
            tip=NAT_T,
        )
    if kind == "between":
        a = r.randint(1, 30 * d)
        b = a + r.randint(3, 8 + 10 * d)
        return mk(
            k,
            d,
            f"How many natural numbers are there between {a} and {b} (not counting {a} and {b})?",
            b - a - 1,
            [
                (b - a, "That counts one of the ends."),
                (b - a + 1, "That counts both ends."),
                (b - a - 2, "One number too few."),
            ],
            f"The numbers are {a + 1} to {b - 1}, which is {b - a - 1} numbers.",
            concept="Natural numbers",
            tip=NAT_T,
        )
    n = r.randint(5, 10 + 10 * d)
    s = n * (n + 1) // 2
    return mk(
        k,
        d,
        f"What is the sum of the first {n} natural numbers, 1 + 2 + … + {n}?",
        s,
        [
            (n * n, "That is the sum of the first odd numbers."),
            (s - n, "One term too few."),
            (s + n, "One term too many."),
        ],
        f"n(n + 1) ÷ 2 = {n} × {n + 1} ÷ 2 = {s}.",
        concept="Natural numbers",
        tip=NAT_T,
    )


# ------------------------------------------------------------------------ whole numbers
WHOLE_T = "Whole numbers are 0, 1, 2, 3, …: the natural numbers together with zero."


@fam(S, "Whole numbers", concept="Whole numbers", tip=WHOLE_T)
def whole_members(r, d, k):
    non = ["negint", "frac", "dec"] if d < 3 else ["negint", "frac", "dec", "rec", "irrroot", "nonreal"]
    if r.random() < 0.5:
        pool = ["zero", "natural"] if d == 1 else ["zero", "natural", "squareroot"]
        ok = with_property(r, d, lambda x: x.whole, pool, 1)[0]
        bad = with_property(r, d, lambda x: not x.whole, non, 3)
        return choose(
            r,
            d,
            "Which of these is a whole number?",
            ok,
            bad,
            ("It is 0 or a counting number.", "It is not 0 or a counting number."),
            concept="Whole numbers",
            tip=WHOLE_T,
            k=k,
        )
    kind = r.choice(["zero", "between", "less", "closure"])
    if kind == "zero":
        return mk(
            k,
            d,
            "Which of these whole numbers is NOT a natural number?",
            "0",
            [(str(n), f"{n} is a counting number, so it is natural.") for n in r.sample(range(1, 50 * d), 3)],
            "Zero is a whole number but not a natural number.",
            concept="Whole numbers",
            tip=WHOLE_T,
            show=str,
        )
    if kind == "less":
        n = r.randint(4, 12 * d + 6)
        return mk(
            k,
            d,
            f"How many whole numbers are less than {n}?",
            n,
            [
                (n - 1, "Zero was left out."),
                (n + 1, "That includes the number itself and zero."),
                (n - 2, "Two numbers were left out."),
            ],
            f"The whole numbers below {n} are 0, 1, …, {n - 1}: that is {n} numbers.",
            concept="Whole numbers",
            tip=WHOLE_T,
        )
    if kind == "between":
        a = r.randint(0, 20 * d)
        b = a + r.randint(4, 10 + 10 * d)
        return mk(
            k,
            d,
            f"How many whole numbers are there from {a} to {b}, including both {a} and {b}?",
            b - a + 1,
            [
                (b - a, "The first number was not counted."),
                (b - a - 1, "Both ends were left out."),
                (b - a + 2, "One number too many."),
            ],
            f"{b} − {a} + 1 = {b - a + 1}.",
            concept="Whole numbers",
            tip=WHOLE_T,
        )
    return mk(
        k,
        d,
        "Which of these operations on two whole numbers can give an answer that is NOT a whole number?",
        "Subtraction",
        [
            ("Addition", "Adding two whole numbers always gives a whole number."),
            ("Multiplication", "Multiplying two whole numbers always gives a whole number."),
            ("Squaring a number", "The square of a whole number is a whole number."),
        ],
        "For example 3 − 5 = −2, which is not a whole number.",
        concept="Whole numbers",
        tip=WHOLE_T,
        show=str,
    )


# ------------------------------------------------------------------------ integers
INT_T = "Integers are the whole numbers and their negatives: …, −2, −1, 0, 1, 2, …"


@fam(S, "Integers", concept="Integers", tip=INT_T)
def integer_members(r, d, k):
    non = ["frac", "dec"] if d < 3 else ["frac", "dec", "rec", "irrroot"]
    pool = ["natural", "zero", "negint"] if d < 3 else ["natural", "zero", "negint", "squareroot"]
    if r.random() < 0.5:
        ok = (
            with_property(r, d, lambda x: x.integer and x.value < 0, ["negint"], 1)[0]
            if r.random() < 0.5
            else with_property(r, d, lambda x: x.integer, pool, 1)[0]
        )
        bad = with_property(r, d, lambda x: not x.integer, non, 3)
        return choose(
            r,
            d,
            "Which of these is an integer?",
            ok,
            bad,
            ("It has no fractional or decimal part.", "It is not a whole amount."),
            concept="Integers",
            tip=INT_T,
            k=k,
        )
    good = with_property(r, d, lambda x: x.integer, pool, 3)
    odd = with_property(r, d, lambda x: not x.integer, non, 1)[0]
    return mk(
        k,
        d,
        "Which of these is NOT an integer?",
        odd.text,
        [(g.text, describe(g)) for g in good],
        describe(odd) + " Integers have no fractional part.",
        concept="Integers",
        tip=INT_T,
        show=str,
    )


@fam(S, "Integers", concept="Integers", tip=INT_T)
def integer_order(r, d, k):
    kind = r.choice(["between", "count", "extreme", "smallest"])
    if kind == "between":
        lo = -r.randint(2, 9 * d)
        hi = lo + 2
        return mk(
            k,
            d,
            f"Which integer lies between {sgn(lo)} and {sgn(hi)}?",
            sgn(lo + 1),
            [
                (sgn(lo), "That is the lower end, not between."),
                (sgn(hi), "That is the upper end, not between."),
                (sgn(lo - 1), "That is below both."),
            ],
            f"{sgn(lo)} < {sgn(lo + 1)} < {sgn(hi)}.",
            concept="Integers",
            tip=INT_T,
            show=str,
        )
    if kind == "count":
        a, b = r.randint(2, 8 * d), r.randint(2, 8 * d)
        return mk(
            k,
            d,
            f"How many integers are there from {sgn(-a)} to {b}, including both ends?",
            a + b + 1,
            [
                (a + b, "Zero was not counted."),
                (a + b - 1, "Both ends were left out."),
                (abs(a - b) + 1, "The signs were ignored."),
            ],
            f"{a} negative integers, zero and {b} positive ones: {a} + 1 + {b} = {a + b + 1}.",
            concept="Integers",
            tip=INT_T,
        )
    if kind == "extreme":
        which = r.choice(["greatest negative", "smallest positive", "greatest negative"])
        ans, wrong = (sgn(-1), ["0", "1", sgn(-2)]) if which == "greatest negative" else ("1", ["0", sgn(-1), "2"])
        return mk(
            k,
            d,
            f"What is the {which} integer?",
            ans,
            [(w, "Not the nearest to zero on that side.") for w in wrong],
            f"The {which} integer is {ans}.",
            concept="Integers",
            tip=INT_T,
            show=str,
        )
    vals = r.sample(range(-9 * d, 9 * d + 1), 4)
    smallest = min(vals)
    return mk(
        k,
        d,
        f"Which of these integers is the smallest? {', '.join(sgn(v) for v in vals)}",
        sgn(smallest),
        [
            (
                sgn(v),
                "A negative number with a smaller size is larger, and any positive number is larger than a negative one."
                if v < 0
                else "Every negative integer is smaller than this positive one.",
            )
            for v in vals
            if v != smallest
        ],
        f"On the number line {sgn(smallest)} is farthest to the left.",
        concept="Integers",
        tip=INT_T,
        show=str,
    )


# ------------------------------------------------------------------------ rational numbers
RAT_T = "A rational number can be written as a fraction p/q of two integers with q ≠ 0. Terminating and repeating decimals are rational."


@fam(S, "Rational numbers", concept="Rational numbers", tip=RAT_T)
def rational_members(r, d, k):
    pool = ["frac", "dec", "negint", "natural"] if d == 1 else ["frac", "dec", "rec", "negint", "squareroot"]
    irr = ["irrroot", "pi"] if d == 1 else ["irrroot", "pi", "irrsum"]
    if r.random() < 0.6:
        ok = with_property(r, d, lambda x: x.rational and not x.integer, ["frac", "dec", "rec"], 1)[0]
        bad = with_property(r, d, lambda x: x.irrational, irr, 3)
        return choose(
            r,
            d,
            "Which of these can be written as a fraction of two integers?",
            ok,
            bad,
            ("It can be written as a fraction of two integers.", "It cannot be written as a fraction of two integers."),
            concept="Rational numbers",
            tip=RAT_T,
            k=k,
        )
    odd = with_property(r, d, lambda x: x.irrational, irr, 1)[0]
    good = with_property(r, d, lambda x: x.rational, pool, 3)
    return mk(
        k,
        d,
        "Which of these is NOT a rational number?",
        odd.text,
        [(g.text, describe(g)) for g in good],
        describe(odd) + " It cannot be written as p/q.",
        concept="Rational numbers",
        tip=RAT_T,
        show=str,
    )


def rat_str(v: Fraction) -> str:
    return f"{sgn(v.numerator)}/{v.denominator}"


@fam(S, "Rational numbers", concept="Rational numbers", tip=RAT_T)
def rational_between(r, d, k):
    if d >= 2 and r.random() < 0.5:
        width = r.choice([1, 2])
        rep = r.randint(1, 8) if width == 1 else r.choice([n for n in range(1, 98) if n % 11])
        x = rec_(rep, width)
        v = x.value
        ans = rat_str(v)
        den = 10**width
        wr = [
            (
                rat_str(Fraction(rep, den)),
                "That divides by a power of ten; a repeating decimal needs 9s in the denominator.",
            ),
            (
                rat_str(Fraction(rep, 10 ** (width + 1) - 1)),
                "That has too many 9s in the denominator: use one 9 for each repeating digit.",
            ),
            (rat_str(Fraction(rep + 1, den - 1)), "The numerator is the repeating block itself, with no change."),
        ]
        wr = [w for w in wr if w[0] != ans]
        return mk(
            k,
            d,
            f"Write the repeating decimal {x.text} as a fraction in lowest terms.",
            ans,
            wr,
            f"Let x = {x.text}; multiply by {10**width} and subtract: {10**width - 1}x = {rep}, so x = {rep}/{10**width - 1} = {ans}.",
            concept="Rational numbers",
            tip=RAT_T,
            show=str,
        )
    q1, q2 = r.choice([2, 3, 4, 5, 6, 8]), r.choice([2, 3, 4, 5, 6, 8])
    lo = Fraction(r.randint(1, q1 - 1 if q1 > 1 else 1), q1)
    hi = lo + Fraction(r.randint(1, 3), q2 * r.choice([1, 2]))
    mid = (lo + hi) / 2
    cands = [
        (mid, "It lies strictly between the two numbers."),
        (lo, "It is the smaller number itself."),
        (hi, "It is the larger number itself."),
        (hi + (hi - lo), "It is above both numbers."),
    ]
    if len({c[0] for c in cands}) < 4:
        raise GenerationError("collision")
    return mk(
        k,
        d,
        f"Which rational number lies between {rat_str(lo) if lo.denominator > 1 else lo.numerator} and {rat_str(hi) if hi.denominator > 1 else hi.numerator}?",
        rat_str(mid) if mid.denominator > 1 else str(mid.numerator),
        [(rat_str(c) if c.denominator > 1 else str(c.numerator), why) for c, why in cands[1:]],
        f"The average of the two numbers, {rat_str(mid) if mid.denominator > 1 else mid.numerator}, is between them.",
        concept="Rational numbers",
        tip=RAT_T,
        show=str,
    )


# ------------------------------------------------------------------------ irrational numbers
IRR_T = "An irrational number has a decimal that neither stops nor repeats: √ of a non-square, and π, are irrational."


@fam(S, "Irrational numbers", concept="Irrational numbers", tip=IRR_T)
def irrational_members(r, d, k):
    rat = ["frac", "dec", "squareroot", "rec"] if d > 1 else ["frac", "dec", "squareroot"]
    irr = ["irrroot", "pi"] if d == 1 else ["irrroot", "pi", "irrsum"]
    if r.random() < 0.6:
        ok = with_property(r, d, lambda x: x.irrational, irr, 1)[0]
        bad = with_property(r, d, lambda x: x.rational, rat, 3)
        return choose(
            r,
            d,
            "Which of these is an irrational number?",
            ok,
            bad,
            ("Its decimal neither stops nor repeats.", "Its decimal stops or repeats."),
            concept="Irrational numbers",
            tip=IRR_T,
            k=k,
        )
    odd = with_property(r, d, lambda x: x.rational, rat, 1)[0]
    good = with_property(r, d, lambda x: x.irrational, irr, 3)
    return mk(
        k,
        d,
        "Which of these is NOT an irrational number?",
        odd.text,
        [(g.text, describe(g)) for g in good],
        describe(odd) + " Its decimal stops or repeats.",
        concept="Irrational numbers",
        tip=IRR_T,
        show=str,
    )


@fam(S, "Irrational numbers", concept="Irrational numbers", tip=IRR_T)
def irrational_facts(r, d, k):
    kind = r.choice(["between", "product", "sum"] if d > 1 else ["between", "sum"])
    if kind == "between":
        n = r.choice([m for m in range(2, 99 if d > 1 else 50) if math.isqrt(m) ** 2 != m])
        s = math.isqrt(n)
        ans = f"{s} and {s + 1}"
        return mk(
            k,
            d,
            f"Between which two consecutive integers does √{n} lie?",
            ans,
            [
                (f"{s - 1} and {s}", f"{s}² = {s * s} is less than {n}, so √{n} is above {s}."),
                (f"{s + 1} and {s + 2}", f"{(s + 1) ** 2} is more than {n}, so √{n} is below {s + 1}."),
                (f"{s - 2} and {s - 1}", "That is far below."),
            ],
            f"{s}² = {s * s} < {n} < {(s + 1) ** 2} = {s + 1}².",
            concept="Irrational numbers",
            tip=IRR_T,
            show=str,
        )
    if kind == "sum":
        a = r.choice(NONSQ[:12])
        q = r.choice(["2", "3", "5", "1/2"])
        return mk(
            k,
            d,
            f"The sum of the rational number {q} and the irrational number √{a} is always:",
            "irrational",
            [
                ("rational", "A rational number plus an irrational number can never be rational."),
                ("an integer", "The sum has a never-ending, non-repeating decimal, so it is not an integer."),
                ("a whole number", "The sum is not even rational."),
            ],
            f"If {q} + √{a} were rational, then √{a} would be a rational difference, which it is not.",
            concept="Irrational numbers",
            tip=IRR_T,
            show=str,
        )
    m, t = r.choice([2, 3, 5, 6, 7, 10]), r.choice([2, 3, 4])
    a, b = (m, m * t * t) if r.random() < 0.5 else (m * t * t, m)  # a × b is a perfect square, neither is
    irr_pairs: list[tuple[int, int]] = []
    while len(irr_pairs) < 3:
        x, y = r.sample(range(2, 40), 2)
        if math.isqrt(x * y) ** 2 != x * y and (x, y) not in irr_pairs:
            irr_pairs.append((x, y))
    return mk(
        k,
        d,
        "Which of these products is a rational number?",
        f"√{a} × √{b}",
        [(f"√{x} × √{y}", f"√{x * y} is not a whole number, so this product is irrational.") for x, y in irr_pairs],
        f"√{a} × √{b} = √{a * b} = {math.isqrt(a * b)}.",
        concept="Irrational numbers",
        tip=IRR_T,
        show=str,
    )


# ------------------------------------------------------------------------ real numbers
REAL_T = "Real numbers are all the numbers on the number line: every rational and every irrational number. Square roots of negative numbers are not real."


@fam(S, "Real numbers", concept="Real numbers", tip=REAL_T)
def real_members(r, d, k):
    reals = (
        ["natural", "negint", "frac", "dec", "irrroot", "pi"]
        if d == 1
        else ["natural", "negint", "frac", "dec", "rec", "irrroot", "pi", "irrsum", "squareroot"]
    )
    odd = with_property(r, d, lambda x: not x.real, ["nonreal"], 1)[0]
    good = with_property(r, d, lambda x: x.real, reals, 3)
    return mk(
        k,
        d,
        "Which of these is NOT a real number?",
        odd.text,
        [(g.text, describe(g)) for g in good],
        describe(odd),
        concept="Real numbers",
        tip=REAL_T,
        show=str,
    )


@fam(S, "Real numbers", concept="Real numbers", tip=REAL_T)
def real_classify(r, d, k):
    kinds = (
        ["natural", "zero", "negint", "frac", "dec"]
        if d == 1
        else ["natural", "zero", "negint", "frac", "dec", "rec", "squareroot", "irrroot", "pi"]
    )
    n = 1 if d == 1 else r.choice([1, 2, 3])
    xs = []
    seen = set()
    for _ in range(100):
        x = draw(r, r.choice(kinds), d)
        if x.text not in seen:
            seen.add(x.text)
            xs.append(x)
        if len(xs) == n:
            break
    top = max(x.level() for x in xs)
    names = ["natural numbers", "whole numbers", "integers", "rational numbers", "real numbers"]
    ans = names[top]  # an irrational number (level 4) is only in the last of these five sets
    listed = ", ".join(x.text for x in xs)
    stem = f"Which of these sets is the smallest one that contains {listed if n == 1 else 'all of ' + listed}?"
    wr = [
        (
            nm,
            f"This set is too small: it does not hold {max(xs, key=lambda x: x.level()).text}."
            if names.index(nm) < names.index(ans)
            else "This set is larger than needed, so it is not the smallest.",
        )
        for nm in names
        if nm != ans
    ]
    # distractors: keep the three most tempting ones, but always include at least one that is too small when one exists
    smaller = [w for w in wr if names.index(w[0]) < names.index(ans)]
    larger = [w for w in wr if names.index(w[0]) > names.index(ans)]
    pick = (smaller[-2:] if len(smaller) >= 2 else smaller) + larger
    wr = (pick + [w for w in wr if w not in pick])[:3]
    return mk(
        k,
        d,
        stem,
        ans,
        wr,
        f"{max(xs, key=lambda x: x.level()).text} is {'an' if max(xs, key=lambda x: x.level()).smallest()[0] in 'aeiou' else 'a'} {max(xs, key=lambda x: x.level()).smallest()}, so {ans} is the smallest set that holds the whole list.",
        concept="Real numbers",
        tip=REAL_T,
        show=str,
    )
