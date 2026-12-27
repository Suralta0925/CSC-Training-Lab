"""B1: fundamental operations, fractions, decimals, percentages, ratios and number theory."""

import math
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from typing import Any

from app.generators.base import GenerationError

from .helpers import big, fam, fmt, mk, num, peso

F = "B1/Fundamental operations"


@fam(F, "Addition", concept="Place-value addition", tip="Align place values and carry.")
def addition(r, d, k):
    if r.random() < 0.5:
        a, b, c = big(r, d), big(r, d), big(r, d)
        t = a + b + c
        return mk(
            k,
            d,
            f"{num(a)} + {num(b)} + {num(c)} = ?",
            t,
            [
                (t - 10, "A carry in the tens place was missed."),
                (t + 100, "An extra carry was added."),
                (a + b, "The third addend was left out."),
            ],
            "Add the three numbers column by column.",
        )
    a = big(r, d)
    s = a + big(r, d)
    return mk(
        k,
        d,
        f"What number added to {num(a)} gives {num(s)}?",
        s - a,
        [
            (s + a, "This adds instead of finding the missing addend."),
            (s - a + 10, "Borrowing error."),
            (a, "This repeats the known addend."),
        ],
        "Missing addend = sum − known addend.",
    )


@fam(
    F,
    "Subtraction",
    concept="Subtraction and regrouping",
    tip="Check by adding the difference to the number subtracted.",
)
def subtraction(r, d, k):
    if r.random() < 0.5:
        b = big(r, d)
        a = b + big(r, d)
        return mk(
            k,
            d,
            f"{num(a)} − {num(b)} = ?",
            a - b,
            [
                (a + b, "Added instead of subtracting."),
                (a - b + 10, "Forgot to reduce after borrowing."),
                (a - b - 10, "Borrowed twice."),
            ],
            "The difference plus the subtrahend equals the minuend.",
        )
    s = big(r, d) * 3
    x = r.randint(5, s // 3)
    y = r.randint(5, s // 3)
    return mk(
        k,
        d,
        f"A fund of {peso(s)} pays out {peso(x)} and then {peso(y)}. How much remains?",
        s - x - y,
        [
            (s - x, "The second payment was not deducted."),
            (s - x + y, "The second payment was added."),
            (s + x + y, "Both payments were added."),
        ],
        "Subtract both payments from the fund.",
    )


@fam(
    F,
    "Multiplication",
    concept="Multiplication and the distributive property",
    tip="Break a factor into tens and ones.",
)
def multiplication(r, d, k):
    if r.random() < 0.5:
        a, b = r.randint(12, d * 40), r.randint(6, d * 18)
        return mk(
            k,
            d,
            f"{a} × {b} = ?",
            a * b,
            [
                (a * b - a, "One group is missing."),
                (a * b + 10, "Carrying error."),
                (a + b, "Added instead of multiplying."),
            ],
            "Product of the two factors.",
        )
    n, p = r.randint(12, 20 + d * 10), r.randint(15, 30 * d + 20)
    return mk(
        k,
        d,
        f"An office buys {n} reams at {peso(p)} each. What is the total cost?",
        n * p,
        [
            (n + p, "Quantity and price were added."),
            (n * p - p, "One ream too few was counted."),
            (n * p + n, "Extra units were added."),
        ],
        "Total = quantity × unit price.",
    )


@fam(F, "Division", concept="Division and remainders", tip="Dividend = divisor × quotient + remainder.")
def division(r, d, k):
    if r.random() < 0.5:
        b, q = r.randint(4, 8 + d * 8), r.randint(12, 40 * d)
        return mk(
            k,
            d,
            f"{num(b * q)} ÷ {b} = ?",
            q,
            [(q + 1, "One group too many."), (q - 1, "One group too few."), (b, "This is the divisor.")],
            f"Because {b} × {q} = {num(b * q)}.",
        )
    b, q = r.randint(6, 12), r.randint(10, 20 * d)
    m = r.randint(1, b - 1)
    return mk(
        k,
        d,
        f"{b * q + m} folders are packed {b} to a box. How many folders are left over?",
        m,
        [
            (q, "This is the number of full boxes."),
            (b - m, "This is how many more are needed to fill a box."),
            (m + 1, "Off by one."),
        ],
        "The remainder is what is left after the full boxes.",
    )


@fam(
    F,
    "Order of operations (PEMDAS)",
    concept="Order of operations",
    tip="Parentheses, exponents, then × ÷ left to right, then + − left to right.",
)
def pemdas(r, d, k):
    a, b, c, e = r.randint(3, 9 * d), r.randint(2, 6), r.randint(2, 7), r.randint(1, 9)
    if r.random() < 0.5:
        v = a + b * c - e
        return mk(
            k,
            d,
            f"{a} + {b} × {c} − {e} = ?",
            v,
            [
                ((a + b) * c - e, "Added before multiplying."),
                (a + b * (c - e), "Subtracted before multiplying."),
                (a + b * c + e, "The final sign was ignored."),
            ],
            "Multiply first, then add and subtract from left to right.",
        )
    c2, q, b2, m = r.randint(2, 5), r.randint(2, 6 * d), r.randint(1, 8), r.randint(2, 5)
    n = c2 * q + b2
    return mk(
        k,
        d,
        f"({n} − {b2}) ÷ {c2} × {m} = ?",
        q * m,
        [
            (Fraction(n - b2, c2 * m), "Multiplied before dividing; × and ÷ go left to right."),
            (n - Fraction(b2, c2) * m, "The parentheses were ignored."),
            (q + m, "Added instead of multiplying."),
        ],
        "Do the parentheses, then divide and multiply from left to right.",
    )


R = "B1/Fractions"


def _frac(r, d):
    q = r.randint(3, 6 + d * 3)
    return Fraction(r.randint(1, q - 1), q)


@fam(
    R,
    "Proper fractions",
    "Improper fractions",
    "Mixed numbers",
    concept="Fraction forms",
    tip="Mixed to improper: whole × denominator + numerator.",
)
def forms(r, d, k):
    """One function, three different objectives: each leaf has its own question types (audit F1/F2)."""
    leaf = k.split("/")[-1]
    if leaf == "Proper fractions":
        return _proper(r, d, k)
    if leaf == "Improper fractions":
        return _improper(r, d, k)
    return _mixed(r, d, k)


def _proper(r, d, k):
    if r.random() < 0.5:
        q = r.randint(3, 9 + 3 * d)
        p = r.randint(1, q - 1)
        wrongs = [
            (f"{q + 1}/{q}", "The numerator is larger than the denominator, so this is improper."),
            (f"{q}/{q}", "The numerator equals the denominator, so this is not a proper fraction."),
            (f"{q + 2}/{q}", "The numerator is larger than the denominator, so this is improper."),
        ]
        return mk(
            k,
            d,
            "Which of these is a proper fraction?",
            f"{p}/{q}",
            wrongs,
            "A proper fraction has a numerator smaller than its denominator.",
            show=str,
        )
    q = r.randint(5, 10 + 4 * d)
    nums = r.sample(range(1, q), 4)
    big_ = max(nums)
    wrongs = [
        (f"{n}/{q}", "With the same denominator, the larger numerator is the greater fraction.")
        for n in nums
        if n != big_
    ]
    listed = ", ".join(f"{n}/{q}" for n in nums)
    return mk(
        k,
        d,
        f"Which is the greatest of these proper fractions: {listed}?",
        f"{big_}/{q}",
        wrongs,
        "Same denominator: compare the numerators.",
        show=str,
    )


def _improper(r, d, k):
    q = r.randint(3, 9)
    w = r.randint(2, 4 * d)
    p = r.randint(1, q - 1)
    if r.random() < 0.6:
        return mk(
            k,
            d,
            f"Write {w} {p}/{q} as an improper fraction.",
            f"{w * q + p}/{q}",
            [
                (f"{w + p}/{q}", "The whole number was added instead of multiplied."),
                (f"{w * p + q}/{q}", "Numerator and denominator were mixed up."),
                (f"{w * q - p}/{q}", "The fraction part was subtracted."),
            ],
            f"{w} × {q} + {p} = {w * q + p}.",
            show=str,
        )
    top = q + r.randint(0, 4 + 2 * d)
    wrongs = [
        (f"{p}/{q}", "The numerator is smaller than the denominator, so this is proper."),
        (f"{p}/{q + 1}", "The numerator is smaller than the denominator, so this is proper."),
        (f"{w} {p}/{q}", "This is a mixed number, not an improper fraction."),
    ]  # p < q, so all three differ and nothing is auto-padded
    return mk(
        k,
        d,
        "Which of these is an improper fraction?",
        f"{top}/{q}",
        wrongs,
        "An improper fraction has a numerator greater than or equal to its denominator.",
        show=str,
    )


def _mixed(r, d, k):
    q = r.randint(3, 9)
    w = r.randint(2, 4 * d)
    p = r.randint(1, q - 1)
    if r.random() < 0.5:
        n = w * q + p
        return mk(
            k,
            d,
            f"Write {n}/{q} as a mixed number.",
            f"{w} {p}/{q}",
            [
                (f"{p} {w}/{q}", "Quotient and remainder were swapped."),
                (f"{w + 1} {p}/{q}", "The whole part is one too large."),
                (f"{w} {q}/{p}", "Numerator and denominator of the fraction part were swapped."),
            ],
            f"{n} ÷ {q} = {w} remainder {p}.",
            show=str,
        )
    while True:
        w1, w2 = r.randint(1, 3 + d), r.randint(1, 3 + d)
        p1, p2 = r.randint(1, q - 1), r.randint(1, q - 1)
        if (p1 + p2) % q:
            break
    whole, rem = w1 + w2 + (p1 + p2) // q, (p1 + p2) % q
    wrongs = [
        (f"{whole + 1} {rem}/{q}", "The whole part is one too large."),
        (f"{whole - 1} {rem}/{q}", "The whole part is one too small."),
        (f"{whole} {rem}/{2 * q}", "The denominators were added."),
    ]
    return mk(
        k,
        d,
        f"{w1} {p1}/{q} + {w2} {p2}/{q} = ?",
        f"{whole} {rem}/{q}",
        wrongs,
        "Add the wholes, add the fractions, then carry if the fraction part reaches 1.",
        show=str,
    )


@fam(
    R,
    "Simplifying fractions",
    "Equivalent fractions",
    concept="Greatest common divisor",
    tip="Divide or multiply both parts by the same number.",
)
def simplify(r, d, k):
    base = _frac(r, d)
    m = r.randint(2, 4 + d * 2)
    n, dd = base.numerator * m, base.denominator * m
    if k.endswith("Equivalent fractions"):
        m2 = r.randint(2, 9)
        return mk(
            k,
            d,
            f"{base} = ?/{base.denominator * m2}",
            base.numerator * m2,
            [
                (base.numerator + m2, "The numerator was added to instead of multiplied."),
                (base.numerator * m2 + 1, "Off by one."),
                (base.numerator, "The numerator must scale with the denominator."),
            ],
            f"Multiply both parts by {m2}.",
        )
    return mk(
        k,
        d,
        f"Simplify {n}/{dd} to lowest terms.",
        f"{base.numerator}/{base.denominator}",
        [
            (f"{n // m * 1}/{dd}", "Only the numerator was reduced."),
            (f"{n}/{dd // m}", "Only the denominator was reduced."),
            (f"{base.denominator}/{base.numerator}", "The fraction was inverted."),
        ],
        f"Divide both by their GCD, {math.gcd(n, dd)}.",
        show=str,
    )


@fam(R, "Comparing fractions", concept="Cross multiplication", tip="Compare a/b and c/d by comparing a×d with c×b.")
def compare(r, d, k):
    while True:
        a, b = _frac(r, d), _frac(r, d)
        if a != b:
            break
    big_, small = (a, b) if a > b else (b, a)
    return mk(
        k,
        d,
        f"Which fraction is greater: {a} or {b}?",
        big_,
        [
            (small, "This is the smaller fraction."),
            (
                Fraction(a.numerator + b.numerator, a.denominator + b.denominator),
                "Numerators and denominators were added.",
            ),
            (Fraction(a.denominator, a.numerator), "A fraction was inverted."),
        ],
        "Cross-multiply to compare.",
    )


@fam(
    R,
    "Addition and subtraction of fractions",
    concept="Least common denominator",
    tip="Convert to a common denominator before adding or subtracting.",
)
def fadd(r, d, k):
    a, b = _frac(r, d), _frac(r, d)
    if r.random() < 0.5:
        return mk(
            k,
            d,
            f"{a} + {b} = ?",
            a + b,
            [
                (
                    Fraction(a.numerator + b.numerator, a.denominator + b.denominator),
                    "Numerators and denominators were added separately.",
                ),
                (a * b, "The fractions were multiplied."),
                (a + b + Fraction(1, a.denominator * b.denominator), "Arithmetic slip."),
            ],
            "Use the least common denominator, then add the numerators.",
        )
    hi, lo = (a, b) if a >= b else (b, a)
    if hi == lo:
        hi = hi + Fraction(1, 7)
    return mk(
        k,
        d,
        f"{hi} − {lo} = ?",
        hi - lo,
        [
            (
                Fraction(hi.numerator - lo.numerator, hi.denominator - lo.denominator)
                if hi.denominator != lo.denominator
                else hi + lo,
                "Numerators and denominators were subtracted separately.",
            ),
            (hi + lo, "The fractions were added."),
            (hi - lo + Fraction(1, hi.denominator * lo.denominator), "Arithmetic slip."),
        ],
        "Use the least common denominator, then subtract the numerators.",
    )


@fam(
    R,
    "Multiplication and division of fractions",
    concept="Multiplying and dividing fractions",
    tip="To divide, multiply by the reciprocal.",
)
def fmul(r, d, k):
    a, b = _frac(r, d), _frac(r, d)
    if r.random() < 0.5:
        return mk(
            k,
            d,
            f"{a} × {b} = ?",
            a * b,
            [
                (a + b, "The fractions were added."),
                (a / b, "The second fraction was inverted."),
                (Fraction(a.numerator * b.denominator, a.denominator * b.numerator + 1), "Arithmetic slip."),
            ],
            "Multiply numerators and denominators, then simplify.",
        )
    return mk(
        k,
        d,
        f"{a} ÷ {b} = ?",
        a / b,
        [
            (a * b, "Multiplied without inverting the divisor."),
            (b / a, "The fractions were taken in the wrong order."),
            (a - b, "Subtracted instead of dividing."),
        ],
        "Multiply by the reciprocal of the divisor.",
    )


@fam(R, "Converting fractions to decimals", concept="Fraction as division", tip="a/b means a ÷ b.")
def f2d(r, d, k):
    q = r.choice({1: [2, 4, 5, 10], 2: [8, 20, 25, 40, 50], 3: [16, 32, 80, 125, 200]}[d])
    fr = Fraction(r.randint(1, q - 1), q)
    p, q = fr.numerator, fr.denominator  # in lowest terms, so the question reads naturally
    whole = r.randint(1, 9) if d == 3 and r.random() < 0.5 else 0
    v = Decimal(p) / Decimal(q) + whole
    text = f"{whole} {p}/{q}" if whole else f"{p}/{q}"
    stem = r.choice(
        [f"Express {text} as a decimal.", f"What is {text} in decimal form?", f"Which decimal is equal to {text}?"]
    )
    wrongs = [
        (v * 10, "The decimal point is one place too far to the right."),
        (v / 10, "The decimal point is one place too far to the left."),
        (Decimal(f"0.{p}"), "The numerator was used as the decimal digits instead of dividing by the denominator."),
    ]
    if whole:
        wrongs.append((v - whole, "The whole-number part was dropped."))
    else:
        wrongs.append(
            (
                (Decimal(q) / Decimal(p)).quantize(Decimal("0.01")),
                "The division was inverted (denominator ÷ numerator).",
            )
        )
    wrongs.append((v.quantize(Decimal("0.1")), "The answer was rounded to one decimal place."))
    return mk(
        k,
        d,
        stem,
        v,
        wrongs,
        f"{p} ÷ {q} = {fmt(v - whole)}" + (f", and the whole part {whole} is added: {fmt(v)}." if whole else "."),
    )


D = "B1/Decimals"


@fam(
    D, "Decimal operations", concept="Decimal arithmetic", tip="Align points to add; count decimal places to multiply."
)
def decops(r, d, k):
    a = Decimal(r.randint(10, 99 * d)) / 10 ** r.randint(1, 2)
    b = Decimal(r.randint(10, 99 * d)) / 10 ** r.randint(1, 2)
    if r.random() < 0.5:
        return mk(
            k,
            d,
            f"{fmt(a)} + {fmt(b)} = ?",
            a + b,
            [
                ((a + b) * 10, "Decimal point misaligned."),
                ((a + b) / 10, "Decimal point misaligned."),
                (a + b + Decimal("0.1"), "Carrying error."),
            ],
            "Line up the decimal points.",
        )
    return mk(
        k,
        d,
        f"{fmt(a)} × {fmt(b)} = ?",
        a * b,
        [
            (a * b * 10, "Too few decimal places."),
            (a * b / 10, "Too many decimal places."),
            (a + b, "Added instead of multiplying."),
        ],
        "Multiply as whole numbers, then place the point.",
    )


PLACE_NAMES = {2: "hundreds", 1: "tens", 0: "ones", -1: "tenths", -2: "hundredths", -3: "thousandths"}


@fam(
    D,
    "Decimal place values",
    concept="Place value",
    tip="Tenths, hundredths and thousandths are the first three places after the decimal point.",
)
def place_value(r, d, k):
    n_int, n_dec = (2, 2) if d == 1 else (2, 3) if d == 2 else (3, 3)
    while True:
        digits = r.sample(range(10), n_int + n_dec)  # all different, so the digit names exactly one place
        if digits[0] != 0 and digits[-1] != 0:  # a trailing zero would vanish from the printed number
            break
    exps = list(range(n_int - 1, -n_dec - 1, -1))  # exponent of each digit: n_int-1 ... 0, then -1 ... -n_dec
    number = Decimal("".join(map(str, digits[:n_int])) + "." + "".join(map(str, digits[n_int:])))
    i = r.randrange(1, n_int + n_dec)
    dig, exp = digits[i], exps[i]
    if r.random() < 0.5 or dig == 0:  # the value of a zero digit is not an interesting question
        names = [PLACE_NAMES[e] for e in exps]
        wrongs = [(n, "This is a different place.") for n in r.sample([x for x in names if x != PLACE_NAMES[exp]], 3)]
        return mk(
            k,
            d,
            f"In {fmt(number)}, what is the place value of the digit {dig}?",
            PLACE_NAMES[exp],
            wrongs,
            f"The digit {dig} is in the {PLACE_NAMES[exp]} place.",
            show=str,
        )
    value = Decimal(dig).scaleb(exp)
    cands = [Decimal(dig).scaleb(e) for e in exps if Decimal(dig).scaleb(e) != value]
    wrongs = [(v, "The digit was read in a different place.") for v in r.sample(cands, 3)]
    return mk(
        k,
        d,
        f"In {fmt(number)}, what is the value of the digit {dig}?",
        value,
        wrongs,
        f"The digit {dig} is in the {PLACE_NAMES[exp]} place, so its value is {fmt(value)}.",
    )


@fam(D, "Rounding", concept="Rounding rules", tip="Look at the next digit: 5 or more rounds up.")
def rounding(r, d, k):
    x = Decimal(r.randint(10000, 99999)) / 1000
    places = r.choice([0, 1, 2])
    q = Decimal(1).scaleb(-places)
    ans = x.quantize(q, rounding=ROUND_HALF_UP)
    wrong_floor = (x // q) * q
    return mk(
        k,
        d,
        f"Round {fmt(x)} to {'the nearest whole number' if places == 0 else f'{places} decimal place' + ('s' if places > 1 else '')}.",
        ans,
        [
            (wrong_floor, "The number was truncated, not rounded."),
            (ans + q, "Rounded up when it should not have been."),
            (ans - q, "Rounded down when it should not have been."),
        ],
        "Look at the digit after the place you keep.",
    )


@fam(
    D,
    "Decimal-to-fraction conversion",
    "Comparing decimal values",
    concept="Decimals and fractions",
    tip="Write over a power of ten, then reduce.",
)
def d2f(r, d, k):
    if k.endswith("Comparing decimal values"):
        if d == 3:  # close values with different lengths
            lead = Decimal(r.randint(1, 8)) / 10
            vals: Any = set()
            while len(vals) < 4:
                vals.add(lead + Decimal(r.randint(1, 99)) / 1000 * r.choice([1, Decimal("0.1")]))
        else:
            places = (1, 2) if d == 1 else (2, 3)
            vals = set()
            while len(vals) < 4:
                pl = r.choice(places)
                vals.add(Decimal(r.randint(1, 10**pl - 1)) / 10**pl)
        vals = sorted(vals)
        want = r.choice(["greatest", "least"])
        ans = vals[-1] if want == "greatest" else vals[0]
        shown = list(vals)
        r.shuffle(shown)
        others = [
            (
                v,
                f"{fmt(v)} is {'less' if want == 'greatest' else 'greater'} than {fmt(ans)}; compare place by place, not by length.",
            )
            for v in vals
            if v != ans
        ]
        return mk(
            k,
            d,
            f"Which of these decimals is the {want}? {', '.join(fmt(v) for v in shown)}",
            ans,
            others,
            f"Comparing digit by digit from the left, {fmt(ans)} is the {want}.",
        )
    places = d
    whole = r.randint(1, 5) if d == 3 and r.random() < 0.6 else 0
    n = r.randint(1, 10**places - 1)
    while n % 10 == 0:
        n = r.randint(1, 10**places - 1)
    total = whole * 10**places + n
    v = Fraction(total, 10**places)
    dec = Decimal(total) / Decimal(10**places)
    wrongs = [
        (f"{total}/{10**places}", "The fraction was not reduced to lowest terms."),
        (f"{v.denominator}/{v.numerator}", "The fraction was inverted."),
        (f"{v.numerator}/{v.denominator * 10}", "The power of ten is one too big."),
        (f"{v.numerator + 1}/{v.denominator}", "Off by one in the numerator."),
    ]
    ans = f"{v.numerator}/{v.denominator}" if v.denominator > 1 else str(v.numerator)
    form = "an improper fraction" if whole else "a fraction"
    return mk(
        k,
        d,
        f"Write {fmt(dec)} as {form} in lowest terms.",
        ans,
        wrongs,
        f"{fmt(dec)} = {total}/{10**places}, and dividing both parts by their greatest common divisor gives {ans}.",
        show=str,
    )


P = "B1/Percentages"


@fam(P, "Percentage, base, and rate", concept="P = R × B", tip="Identify which of part, rate and base is unknown.")
def pct_of(r, d, k):
    rate = r.choice([5, 10, 12, 15, 20, 25, 30, 40, 45, 60, 75])
    base = r.randint(4, 40 * d) * 100  # a multiple of 100 keeps rate × base ÷ 100 exact
    kind = r.randint(0, 2)
    if kind == 0:
        part = base * rate // 100
        return mk(
            k,
            d,
            f"What is {rate}% of {num(base)}?",
            part,
            [
                (base * rate, "The percent was not divided by 100."),
                (base // rate, "Divided instead of multiplying by the rate."),
                (base - part, "This is the remainder, not the percentage."),
            ],
            "Part = rate × base.",
        )
    if kind == 1:
        part = base * rate // 100
        return mk(
            k,
            d,
            f"{num(part)} is {rate}% of what number?",
            base,
            [
                (part * rate // 100, "Multiplied the part by the rate."),
                (part + rate, "Added instead of dividing."),
                (part * 100, "The rate was left out."),
            ],
            "Base = part ÷ rate.",
        )
    part = base * rate // 100
    return mk(
        k,
        d,
        f"{num(part)} is what percent of {num(base)}?",
        rate,
        [
            (100 - rate, "This is the complement."),
            (rate * 10, "Decimal slip."),
            (part * 100 // (base + 100) + 1, "Used the wrong base."),
        ],
        "Rate = part ÷ base × 100.",
        show=lambda v: f"{fmt(v)}%",
    )


@fam(
    P,
    "Percentage increase and decrease",
    concept="Percent multipliers",
    tip="Increase: × (1 + r). Decrease: × (1 − r).",
)
def pct_change(r, d, k):
    old = r.randint(5, 40 * d) * 20
    rate = r.choice([5, 10, 15, 20, 25, 30, 40, 50])  # old is a multiple of 20, rate of 5: every result is exact
    up = r.random() < 0.5
    v = old * (100 + rate) // 100 if up else old * (100 - rate) // 100
    if r.random() < 0.65:
        return mk(
            k,
            d,
            f"A quantity of {num(old)} is {'increased' if up else 'decreased'} by {rate}%. What is the new quantity?",
            v,
            [
                (old * (100 - rate) // 100 if up else old * (100 + rate) // 100, "The wrong direction was used."),
                (old + rate if up else old - rate, "The percent was treated as an amount."),
                (old * rate // 100, "This is only the change."),
            ],
            "Multiply by 1 ± rate.",
        )
    return mk(
        k,
        d,
        f"After a {rate}% {'increase' if up else 'decrease'}, a price is {peso(v)}. What was the original price?",
        old,
        [
            (v - rate if up else v + rate, "The percent was treated as an amount."),
            (
                v * (100 - rate) // 100 if up else v * (100 + rate) // 100,
                "The percent was applied to the new price instead of dividing by the multiplier.",
            ),
            (v, "This is the new price."),
        ],
        "Original = new ÷ (1 ± rate).",
        show=peso,
    )


@fam(P, "Percentage change", concept="Percentage change", tip="Percentage change = change ÷ original × 100.")
def pct_change_from_to(r, d, k):
    old = r.randint(5, 40 * d) * 20
    rate = r.choice([5, 10, 15, 20, 25, 30, 40, 50])
    up = r.random() < 0.5
    new = old * (100 + rate) // 100 if up else old * (100 - rate) // 100
    ch = Fraction(new - old, old) * 100
    if r.random() < 0.5:
        return mk(
            k,
            d,
            f"A value changes from {num(old)} to {num(new)}. What is the percentage change?",
            ch,
            [
                (-ch, "The sign is reversed."),
                (Fraction(new - old, new) * 100, "The new value was used as the base."),
                (new - old, "Raw change, not a percentage."),
            ],
            "Change ÷ original × 100.",
            show=lambda v: f"{fmt(v)}%",
        )
    return mk(
        k,
        d,
        f"The number of enrollees {'rose' if up else 'fell'} from {num(old)} to {num(new)}. By what percent did it {'rise' if up else 'fall'}?",
        abs(ch),
        [
            (100 - abs(ch), "This is the complement."),
            (Fraction(abs(new - old), new) * 100 if new else 0, "The new value was used as the base."),
            (abs(new - old), "Raw change, not a percentage."),
        ],
        "Change ÷ original × 100.",
        show=lambda v: f"{fmt(v)}%",
    )


def _amt(r, d):
    return r.randint(5, 40 * d) * 100  # a multiple of 100 keeps every percent of it a whole number of pesos


@fam(P, "Discounts", concept="Discounts", tip="Sale price = price × (1 − discount rate).")
def discounts(r, d, k):
    amt = _amt(r, d)
    kind = r.random()
    if kind < 0.4:
        rate = r.choice([5, 10, 12, 15, 20, 25, 30])
        dis = amt * rate // 100
        return mk(
            k,
            d,
            f"A bag priced at {peso(amt)} is sold at a {rate}% discount. What is the sale price?",
            amt - dis,
            [
                (amt + dis, "The discount was added."),
                (dis, "This is the discount, not the price."),
                (amt - rate, "The percent was subtracted as a peso amount."),
            ],
            "Sale price = price × (1 − rate).",
            show=peso,
        )
    if kind < 0.7 or d == 1:
        rate = r.choice([5, 10, 12, 15, 20, 25, 30])
        dis = amt * rate // 100
        return mk(
            k,
            d,
            f"A pair of shoes costs {peso(amt)}. How much money is saved with a {rate}% discount?",
            dis,
            [
                (amt - dis, "This is the sale price, not the savings."),
                (amt + dis, "The discount was added."),
                (dis * 10, "Decimal slip."),
            ],
            "Savings = rate × price.",
            show=peso,
        )
    r1, r2 = r.sample([10, 20, 25, 50], 2)
    amt = r.randint(2, 20 * d) * 400
    first = amt * (100 - r1) // 100
    final = first * (100 - r2) // 100
    return mk(
        k,
        d,
        f"A jacket priced at {peso(amt)} is discounted {r1}%, then {r2}% off the reduced price. What is the final price?",
        final,
        [
            (amt * (100 - r1 - r2) // 100, "The two rates were added instead of applied in turn."),
            (first, "Only the first discount was applied."),
            (amt - amt * r1 // 100 - amt * r2 // 100 + 1, "The second rate was applied to the original price."),
        ],
        "Apply the first discount, then take the second off the new price.",
        show=peso,
    )


@fam(
    P,
    "Markup and markdown",
    concept="Markup and markdown",
    tip="Markup is a percent of the cost; markdown is a percent of the marked price.",
)
def markup_markdown(r, d, k):
    cost = _amt(r, d)
    if r.random() < 0.5:
        rate = r.choice([10, 15, 20, 25, 30, 40, 50])
        mu = cost * rate // 100
        return mk(
            k,
            d,
            f"A store buys a lamp for {peso(cost)} and marks it up by {rate}%. What is the selling price?",
            cost + mu,
            [
                (mu, "This is the markup only."),
                (cost - mu, "The markup was subtracted."),
                (cost + rate, "The percent was added as a peso amount."),
            ],
            "Selling price = cost × (1 + markup rate).",
            show=peso,
        )
    rate = r.choice([5, 10, 15, 20, 25, 30, 40])
    sale = cost * (100 - rate) // 100
    return mk(
        k,
        d,
        f"An item marked at {peso(cost)} is marked down to {peso(sale)}. What is the percent markdown?",
        rate,
        [
            (100 - rate, "This is the percent of the marked price that remains."),
            (rate + 10, "Off by ten."),
            (cost - sale, "Raw peso difference, not a percent."),
        ],
        "Markdown % = (marked price − new price) ÷ marked price × 100.",
        show=lambda v: f"{fmt(v)}%",
    )


@fam(
    P,
    "Commission",
    "Tax calculations",
    "Simple interest",
    concept="Percent applications",
    tip="Apply the rate to the right base: price, cost, sales or principal.",
)
def pct_apply(r, d, k):
    rate = r.choice([5, 10, 12, 15, 20, 25, 30])
    amt = _amt(r, d)
    leaf = k.split("/")[-1]
    if leaf == "Commission":
        c = amt * rate // 100
        return mk(
            k,
            d,
            f"An agent earns a {rate}% commission on sales of {peso(amt)}. How much is the commission?",
            c,
            [
                (amt - c, "This is the remainder after commission."),
                (amt + c, "The commission was added to the sales."),
                (c * 10, "Decimal slip."),
            ],
            "Commission = rate × sales.",
            show=peso,
        )
    if leaf == "Tax calculations":
        t = amt * rate // 100
        return mk(
            k,
            d,
            f"A purchase of {peso(amt)} carries a {rate}% tax. What is the total payable?",
            amt + t,
            [
                (t, "This is only the tax."),
                (amt - t, "The tax was subtracted."),
                (amt + rate, "The percent was treated as an amount."),
            ],
            "Total = amount × (1 + tax rate).",
            show=peso,
        )
    yrs = r.randint(1, 4)
    i = amt * rate * yrs // 100
    return mk(
        k,
        d,
        f"What is the simple interest on {peso(amt)} at {rate}% per year for {yrs} year{'s' if yrs > 1 else ''}?",
        i,
        [
            (amt + i, "This is the amount, not the interest."),
            (amt * rate // 100, "The number of years was ignored."),
            (i + amt * rate // 100, "One year too many."),
        ],
        "I = P × r × t.",
        show=peso,
    )


Q = "B1/Ratio and proportion"


@fam(
    Q,
    "Simplifying ratios",
    "Equivalent ratios",
    concept="Ratios in lowest terms",
    tip="Divide all terms by their GCD, using the same units.",
)
def ratio(r, d, k):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if math.gcd(a, b) != 1 or a == b:
        a, b = 3, 5
    m = r.randint(2, 4 + d * 3)
    if k.endswith("Equivalent ratios"):
        m2 = r.randint(2, 9)
        return mk(
            k,
            d,
            f"{a}:{b} = ?:{b * m2}",
            a * m2,
            [
                (a + m2, "Added instead of multiplied."),
                (a * m2 + 1, "Off by one."),
                (a, "The first term must scale too."),
            ],
            f"Multiply both terms by {m2}.",
        )
    return mk(
        k,
        d,
        f"Simplify the ratio {a * m}:{b * m}.",
        f"{a}:{b}",
        [
            (f"{b}:{a}", "The ratio was reversed."),
            (f"{a * m}:{b}", "Only one term was reduced."),
            (f"{a}:{b * m}", "Only one term was reduced."),
        ],
        f"Divide both terms by {m}.",
        show=str,
    )


ITEMS = ["rice", "sugar", "flour", "cooking oil", "dried fish", "coffee"]


def _divisors(n, lo=2, hi=40):
    return [x for x in range(lo, min(n, hi) + 1) if n % x == 0]


def _inverse_pair(r, a_lo, a_hi, b_lo, b_hi):
    """(a1, b1, a2, b2) with a1 × b1 = a2 × b2, all whole numbers, a1 ≠ a2."""
    for _ in range(100):
        a2, b2 = r.randint(a_lo, a_hi), r.randint(b_lo, b_hi)
        ds = [x for x in _divisors(a2 * b2, a_lo, a_hi * 3) if x != a2]
        if ds:
            a1 = r.choice(ds)
            return a1, (a2 * b2) // a1, a2, b2
    raise GenerationError("no pair")


@fam(
    Q,
    "Direct proportion",
    "Inverse proportion",
    "Unit rates",
    concept="Proportion",
    tip="Direct: quotient constant. Inverse: product constant.",
)
def proportion(r, d, k):
    if k.endswith("Inverse proportion"):
        return _inverse(r, d, k)
    if k.endswith("Unit rates"):
        return _unit_rate(r, d, k)
    return _direct(r, d, k)


def _direct(r, d, k):
    kind = r.choice(
        {
            1: ["cost", "distance", "output"],
            2: ["cost", "distance", "output", "reverse"],
            3: ["reverse", "joint", "cost", "output"],
        }[d]
    )
    hi = {1: 6, 2: 10, 3: 16}[d]
    a = r.randint(2, hi)
    c = a + r.randint(1, hi)
    if kind == "cost":
        u, item = r.randint(8, 30 * d + 20), r.choice(ITEMS)
        return mk(
            k,
            d,
            f"If {a} kg of {item} costs {peso(a * u)}, how much do {c} kg cost?",
            c * u,
            [
                (a * u + (c - a), "The extra kilograms were added to the price instead of priced."),
                (a * u * c, "The price was multiplied by the weight."),
                ((c - a) * u, "Only the extra kilograms were priced."),
            ],
            f"One kilogram costs {peso(u)}, so {c} kg cost {c} × {u}.",
            show=peso,
        )
    if kind == "distance":
        u = r.randint(6, 12 + 4 * d)
        return mk(
            k,
            d,
            f"A jeepney travels {a * u} km on {a} liters of diesel. How far can it go on {c} liters at the same rate?",
            c * u,
            [
                (a * u + (c - a), "The extra liters were added to the distance."),
                (a * u * c, "The distance was multiplied by the liters."),
                ((c - a) * u, "Only the extra liters were counted."),
            ],
            f"It travels {u} km per liter, so {c} × {u} km.",
        )
    if kind == "output":
        u = r.randint(12, 30 + 15 * d)
        return mk(
            k,
            d,
            f"A machine makes {a * u} bottles in {a} minutes. How many bottles can it make in {c} minutes at the same rate?",
            c * u,
            [
                (a * u + (c - a), "The extra minutes were added to the bottles."),
                (a * u * c, "The total was multiplied by the minutes."),
                ((c - a) * u, "Only the extra minutes were counted."),
            ],
            f"It makes {u} bottles per minute, so {c} × {u} bottles.",
        )
    if kind == "reverse":
        u = r.randint(8, 25 * d + 20)
        return mk(
            k,
            d,
            f"{a} notebooks cost {peso(a * u)}. How many notebooks can be bought for {peso(c * u)} at the same price?",
            c,
            [
                (c - a, "The two quantities were subtracted."),
                (a * c, "The numbers were multiplied."),
                (c * u, "That is the amount of money, not the number of notebooks."),
            ],
            f"One notebook costs {peso(u)}, so {peso(c * u)} buys {c}.",
        )
    per, w1, h1 = r.randint(2, 9), r.randint(2, 8), r.randint(2, 8)
    w2, h2 = r.choice([x for x in range(2, 12) if x != w1]), r.choice([x for x in range(2, 12) if x != h1])
    return mk(
        k,
        d,
        f"{w1} workers pack {per * w1 * h1} boxes in {h1} hours. At the same rate per worker, how many boxes can {w2} workers pack in {h2} hours?",
        per * w2 * h2,
        [
            (per * w1 * h1 * w2 // w1, "The change in hours was ignored."),
            (per * w1 * h1 * h2 // h1, "The change in workers was ignored."),
            (
                per * w1 * h1 + per * (w2 * h2 - w1 * h1),
                "Only one worker-hour rate was used; scale both workers and hours.",
            ),
        ],
        f"Each worker packs {per} boxes per hour, so {w2} × {h2} × {per} boxes.",
    )


def _inverse(r, d, k):
    kind = r.choice(
        {1: ["workers", "pumps"], 2: ["workers", "pumps", "supply", "speed"], 3: ["supply", "speed", "leave"]}[d]
    )
    if kind == "leave":
        for _ in range(200):
            w, y = r.randint(6, 20), r.randint(1, 5)
            total, x = r.randint(8, 24), r.randint(2, 6)
            rest = w * (total - x)
            if y < w and x < total and rest % (w - y) == 0:
                t = rest // (w - y)
                return mk(
                    k,
                    d,
                    f"{w} workers can finish a job in {total} days. After {x} days, {y} of them leave. In how many more days do the remaining workers finish the job?",
                    t,
                    [
                        (total - x, "The workers who left were ignored."),
                        (t + y, "The workers who left were added to the days."),
                        (t - 1, "One day too few."),
                    ],
                    f"The whole job is {w} × {total} worker-days. After {x} days {w * (total - x)} worker-days remain, shared by {w - y} workers: {t} days.",
                )
        raise GenerationError("no values")
    if kind == "speed":
        v1, t1, v2, t2 = _inverse_pair(r, 20, 90, 2, 8)
        return mk(
            k,
            d,
            f"A trip takes {t1} hours at {v1} km/h. How many hours would it take at {v2} km/h?",
            t2,
            [
                (Fraction(v2 * t1, v1), "Direct proportion was used."),
                (t1 + (v2 - v1), "The speeds were subtracted and added to the time."),
                (t1 * 2, "The time was simply doubled."),
            ],
            f"Speed × time = distance stays constant: {v1} × {t1} = {v2} × {t2}.",
        )
    lo, hi = (3, 9) if d == 1 else (4, 14) if d == 2 else (6, 24)
    a1, b1, a2, b2 = _inverse_pair(r, lo, hi, lo, hi + 6)
    if kind == "workers":
        stem = (
            f"{a1} workers finish a job in {b1} days. How many days would {a2} workers need, working at the same pace?"
        )
    elif kind == "pumps":
        stem = f"A tank is filled in {b1} hours by {a1} identical pumps. How many hours would {a2} of these pumps need?"
    else:
        stem = f"A food supply lasts {a1} people {b1} days. How many days would it last {a2} people eating at the same rate?"
    wrongs = [
        (Fraction(a2 * b1, a1), "Direct proportion was used."),
        (b1 + (a2 - a1), "The change in the first quantity was added to the second."),
        (b1 * 2, "The time was doubled without checking the change."),
    ]
    wrongs = [w for w in wrongs if w[0] > 0]
    return mk(k, d, stem, b2, wrongs, f"The product stays constant: {a1} × {b1} = {a2} × {b2}.")


def _unit_rate(r, d, k):
    kind = r.choice(
        {1: ["price", "speed", "pay"], 2: ["price", "speed", "pay", "better"], 3: ["better", "grams", "speed"]}[d]
    )
    n = r.randint(3, 8 + 4 * d)
    u = r.randint(5, 20 * d + 10)
    if kind == "price":
        item = r.choice(["notebooks", "pencils", "eggs", "pieces of candy", "ballpens"])
        return mk(
            k,
            d,
            f"{n} {item} cost {peso(n * u)}. How much does one cost?",
            u,
            [
                (n * u * n, "The total was multiplied by the quantity."),
                (n * u + n, "The quantity was added to the total."),
                (Fraction(u, 2), "Only half of the unit price."),
            ],
            "Unit rate = total ÷ quantity.",
            show=peso,
        )
    if kind == "pay":
        return mk(
            k,
            d,
            f"A worker earns {peso(n * u)} for {n} hours of work. How much is the pay for one hour?",
            u,
            [
                (n * u * n, "The total was multiplied by the hours."),
                (n * u - n, "The hours were subtracted from the total."),
                (u * 2, "Double the hourly pay."),
            ],
            "Pay per hour = total ÷ hours.",
            show=peso,
        )
    if kind == "speed":
        v = r.randint(30, 60 + 20 * d)
        return mk(
            k,
            d,
            f"A bus travels {n * v} km in {n} hours at a steady speed. What is its speed in km per hour?",
            v,
            [
                (n * v * n, "The distance was multiplied by the time."),
                (Fraction(n, v * n), "The division was inverted (time ÷ distance)."),
                (v + n, "The time was added to the speed."),
            ],
            "Speed = distance ÷ time.",
        )
    if kind == "grams":
        price = 4 * r.randint(6, 20 + 5 * d)
        g = r.choice([250, 500, 750, 1500, 2500])
        ans = Fraction(price * g, 1000)
        return mk(
            k,
            d,
            f"Sugar costs {peso(price)} per kilogram. How much do {g} grams cost?",
            ans,
            [
                (price * g, "The grams were not converted to kilograms."),
                (Fraction(price, g), "The price was divided by the grams."),
                (Fraction(price * g, 100), "Divided by 100 instead of 1,000 grams per kilogram."),
            ],
            f"{g} g = {g}/1000 kg, so the cost is {price} × {g}/1000.",
            show=peso,
        )
    q1, q2 = r.randint(2, 6), r.randint(7, 14)
    for _ in range(100):
        p1, p2 = r.randint(20, 120), r.randint(40, 240)
        if Fraction(p1, q1) != Fraction(p2, q2):
            break
    ua, ub = Fraction(p1, q1), Fraction(p2, q2)
    a_wins = ua < ub
    pick = "Pack A" if a_wins else "Pack B"
    cheap = float(min(ua, ub))
    dear = float(max(ua, ub))
    return mk(
        k,
        d,
        f"Pack A has {q1} pieces for {peso(p1)}. Pack B has {q2} pieces for {peso(p2)}. Which pack costs less per piece?",
        pick,
        [
            ("Pack B" if a_wins else "Pack A", f"This pack costs about ₱{dear:.2f} per piece, which is more."),
            ("Both cost the same per piece", "The unit prices are different."),
            ("It cannot be decided without more information", "Dividing each price by its quantity decides it."),
        ],
        f"Pack A is about ₱{float(ua):.2f} per piece and Pack B about ₱{float(ub):.2f}, so {pick} is cheaper (₱{cheap:.2f} per piece).",
        show=str,
    )


@fam(
    Q,
    "Sharing quantities proportionally",
    concept="Sharing in a ratio",
    tip="Total ÷ sum of parts = value of one part.",
)
def share(r, d, k):
    a, b = r.randint(1, 5), r.randint(2, 7)
    unit = r.randint(5, 30 * d)
    total = (a + b) * unit * 10
    return mk(
        k,
        d,
        f"{peso(total)} is shared in the ratio {a}:{b}. How much is the larger share?",
        max(a, b) * unit * 10,
        [
            (min(a, b) * unit * 10, "This is the smaller share."),
            (total // 2, "Shared equally."),
            (max(a, b) * unit, "Decimal slip."),
        ],
        f"One part = {num(total)} ÷ {a + b}.",
        show=peso,
    )


OTHER = "B1/Other arithmetic concepts"


@fam(
    OTHER,
    "Greatest common divisor (GCD)",
    "Least common multiple (LCM)",
    "Factors and multiples",
    concept="GCD and LCM",
    tip="GCD from shared prime factors; LCM from all prime factors at their highest power.",
)
def gcdlcm(r, d, k):
    g = r.choice([2, 3, 4, 5, 6, 7, 8, 9, 12])
    a, b = g * r.randint(2, 4 + d * 2), g * r.randint(2, 4 + d * 2)
    if a == b:
        b += g
    gg, ll = math.gcd(a, b), a * b // math.gcd(a, b)
    if k.endswith("(LCM)"):
        return mk(
            k,
            d,
            f"What is the least common multiple of {a} and {b}?",
            ll,
            [
                (a * b, "This is a common multiple, not the least."),
                (gg, "This is the GCD."),
                (max(a, b), "This is not a multiple of the other number."),
            ],
            "LCM = a × b ÷ GCD.",
        )
    if k.endswith("multiples"):
        n = r.randint(12, 60 * d)
        f = [x for x in range(1, n + 1) if n % x == 0]
        return mk(
            k,
            d,
            f"How many positive factors does {n} have?",
            len(f),
            [(len(f) + 1, "Off by one."), (len(f) - 1, "A factor was missed."), (n // 2, "Not the factor count.")],
            "List the divisors in pairs.",
        )
    return mk(
        k,
        d,
        f"What is the greatest common divisor of {a} and {b}?",
        gg,
        [
            (ll, "This is the LCM."),
            (gg * 2 if a % (gg * 2) == 0 and b % (gg * 2) == 0 else gg + 1, "Not a divisor of both."),
            (1, "The numbers share a larger common factor."),
        ],
        "Use shared prime factors.",
    )


@fam(
    OTHER,
    "Prime and composite numbers",
    "Divisibility rules",
    concept="Primes and divisibility",
    tip="A prime has exactly two factors; test divisibility by digit rules.",
)
def primes(r, d, k):
    if k.endswith("Divisibility rules"):
        div = r.choice([3, 4, 6, 9])
        yes = div * r.randint(10, 99 * d + 20)
        no: list[int] = []
        while len(no) < 3:
            n = yes + r.choice([-2, -1, 1, 2, div + 1, div - 1, 2 * div + 1]) * r.randint(1, 3)
            if n > 10 and n % div and n not in no:
                no.append(n)
        rule = {
            3: "the digit sum is a multiple of 3",
            4: "the last two digits form a multiple of 4",
            6: "it is even and its digit sum is a multiple of 3",
            9: "the digit sum is a multiple of 9",
        }[div]
        return mk(
            k,
            d,
            f"Which of these numbers is divisible by {div}?",
            yes,
            [(n, f"{num(n)} ÷ {div} leaves a remainder of {n % div}.") for n in no],
            f"{num(yes)} is divisible by {div} because {rule}.",
        )
    lo = 10 + 20 * (d - 1)
    ps = [n for n in range(lo, lo + 60) if all(n % i for i in range(2, int(n**0.5) + 1))]
    cs = [n for n in range(lo, lo + 60) if n not in ps]
    p = r.choice(ps)
    w = r.sample(cs, 3)
    return mk(
        k,
        d,
        "Which of these numbers is prime?",
        p,
        [
            (
                x,
                f"{x} = {[i for i in range(2, x) if x % i == 0][0]} × {x // [i for i in range(2, x) if x % i == 0][0]}.",
            )
            for x in w
        ],
        f"{p} has no divisors other than 1 and itself.",
    )


@fam(
    OTHER,
    "Exponents",
    "Square roots",
    concept="Exponents and roots",
    tip="Same base: add exponents when multiplying. √n² = n.",
)
def powers(r, d, k):
    if k.endswith("Square roots"):
        return _sqrt(r, d, k)
    return _exponent(r, d, k)


def _sqrt(r, d, k):
    kind = r.choice(
        {1: ["plain", "plain", "word"], 2: ["plain", "word", "sum"], 3: ["sum", "product", "difference", "word"]}[d]
    )
    hi = {1: 12, 2: 30, 3: 25}[d]
    n = r.randint(3 if d == 1 else 11, hi)
    if kind == "plain":
        return mk(
            k,
            d,
            r.choice([f"√{n * n} = ?", f"What is the square root of {n * n}?"]),
            n,
            [
                (n * 2, "Doubled instead of rooting."),
                (n * n // 2, "Halved instead of rooting."),
                (n + 1, "Off by one."),
            ],
            f"{n} × {n} = {n * n}.",
        )
    if kind == "word":
        return mk(
            k,
            d,
            f"A square lot has an area of {n * n} square meters. How long is one side?",
            n,
            [
                (n * 4, "That is the perimeter."),
                (n * n // 2, "The area was halved."),
                (n * n, "That is the area, not the side."),
            ],
            f"Side = √{n * n} = {n}.",
        )
    m = r.randint(2, 15)
    if m == n:
        m += 1
    if kind == "sum":
        return mk(
            k,
            d,
            f"√{n * n} + √{m * m} = ?",
            n + m,
            [
                (math.isqrt((n + m) ** 2 + 1) if False else n * n + m * m, "The squares were added without rooting."),
                (n * m, "The roots were multiplied."),
                (
                    math.isqrt(n * n + m * m) if math.isqrt(n * n + m * m) ** 2 == n * n + m * m else n + m + 1,
                    "The numbers were added under one root.",
                ),
            ],
            f"{n} + {m} = {n + m}.",
        )
    if kind == "difference":
        a, b = max(n, m), min(n, m)
        return mk(
            k,
            d,
            f"√{a * a} − √{b * b} = ?",
            a - b,
            [
                (
                    math.isqrt(a * a - b * b) if math.isqrt(a * a - b * b) ** 2 == a * a - b * b else a + b,
                    "The numbers were subtracted under one root.",
                ),
                (a * a - b * b, "The squares were subtracted without rooting."),
                (a + b, "The roots were added."),
            ],
            f"{a} − {b} = {a - b}.",
        )
    return mk(
        k,
        d,
        f"√({n * n} × {m * m}) = ?",
        n * m,
        [
            (n + m, "The roots were added."),
            (n * n * m * m, "The product was not rooted."),
            (n * m * 2, "The root was doubled."),
        ],
        f"√({n * n} × {m * m}) = √{n * n} × √{m * m} = {n} × {m}.",
    )


def _exponent(r, d, k):
    kind = r.choice(
        {
            1: ["value", "product"],
            2: ["product", "quotient", "power", "zero", "value"],
            3: ["negative", "combined", "quotient", "power", "value"],
        }[d]
    )
    b = r.randint(2, 5 if d < 3 else 9)
    if kind == "value":
        m = r.randint(2, 4 if b > 3 else 5)
        return mk(
            k,
            d,
            f"{b}^{m} = ?",
            b**m,
            [
                (b * m, "The base was multiplied by the exponent."),
                (b ** (m - 1), "One factor of the base is missing."),
                (b ** (m + 1), "One extra factor of the base."),
            ],
            f"Multiply {b} by itself {m} times.",
        )
    m, n = r.randint(2, 7 + 3 * d), r.randint(2, 6)
    if kind == "product":
        return mk(
            k,
            d,
            f"{b}^{m} × {b}^{n} = {b}^?",
            m + n,
            [
                (m * n, "The exponents were multiplied."),
                (abs(m - n), "The exponents were subtracted."),
                (m + n + 1, "Off by one."),
            ],
            "Same base: add the exponents.",
        )
    if kind == "quotient":
        m, n = max(m, n) + 1, min(m, n)
        return mk(
            k,
            d,
            f"{b}^{m} ÷ {b}^{n} = {b}^?",
            m - n,
            [
                (m + n, "The exponents were added."),
                (m * n, "The exponents were multiplied."),
                (m - n + 1, "Off by one."),
            ],
            "Same base: subtract the exponents.",
        )
    if kind == "power":
        n = r.randint(2, 4)
        return mk(
            k,
            d,
            f"({b}^{m})^{n} = {b}^?",
            m * n,
            [
                (m + n, "The exponents were added."),
                (m**n, "The first exponent was raised to the second."),
                (m * n + 1, "Off by one."),
            ],
            "A power of a power: multiply the exponents.",
        )
    if kind == "zero":
        return mk(
            k,
            d,
            f"{b}^0 = ?",
            1,
            [
                (0, "Any number to the power 0 is 1, not 0."),
                (b, "The exponent 0 does not leave the base unchanged."),
                (b * b, "The exponent was treated as 2."),
            ],
            "Any non-zero number to the power 0 equals 1.",
        )
    if kind == "negative":
        e = r.randint(1, 3)
        b = r.randint(2, 6)
        return mk(
            k,
            d,
            f"{b}^−{e} = ?",
            Fraction(1, b**e),
            [
                (-(b**e), "A negative exponent does not make the answer negative."),
                (Fraction(1, b * e), "The base was multiplied by the exponent."),
                (b**e, "The negative exponent was ignored; it means the reciprocal."),
            ],
            f"{b}^−{e} = 1 ÷ {b}^{e} = 1/{b**e}.",
        )
    b = r.choice([2, 3])
    m, n = r.randint(2, 4), r.randint(2, 3)
    p = r.randint(1, m * n - 1)
    return mk(
        k,
        d,
        f"Evaluate ({b}^{m})^{n} ÷ {b}^{p}.",
        b ** (m * n - p),
        [
            (
                b ** (m + n - p) if m + n > p else b ** (m * n + p),
                "The first exponents were added instead of multiplied.",
            ),
            (b ** (m * n + p), "The exponents were added instead of subtracted."),
            (b ** (m * n) // p, "The power was divided by the exponent."),
        ],
        f"({b}^{m})^{n} = {b}^{m * n}; dividing by {b}^{p} leaves {b}^{m * n - p} = {b ** (m * n - p)}.",
    )


@fam(
    OTHER,
    "Signed-number operations",
    concept="Signed numbers",
    tip="Like signs multiply to positive; unlike signs to negative.",
)
def signed(r, d, k):
    a, b = r.randint(2, 9 * d), r.randint(2, 9 * d)
    ops = [("+", -a, b, -a + b), ("−", -a, b, -a - b), ("×", -a, -b, a * b), ("×", -a, b, -a * b), ("−", a, -b, a + b)]
    op, x, y, v = r.choice(ops)
    sx, sy = f"({x})" if x < 0 else str(x), f"({y})" if y < 0 else str(y)
    return mk(
        k,
        d,
        f"{sx} {op} {sy} = ?",
        v,
        [
            (-v, "The sign is wrong."),
            (abs(x) + abs(y) if v != abs(x) + abs(y) else abs(x * y), "The signs were ignored."),
            (v + 2, "Arithmetic slip."),
        ],
        "Apply the sign rules.",
    )
