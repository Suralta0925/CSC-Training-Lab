"""B1: fundamental operations, fractions, decimals, percentages, ratios and number theory."""
import math
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

from .helpers import big, fam, fmt, mk, num, peso

F = "B1/Fundamental operations"


@fam(F, "Addition", concept="Place-value addition", tip="Align place values and carry.")
def addition(r, d, k):
    if r.random() < 0.5:
        a, b, c = big(r, d), big(r, d), big(r, d); t = a + b + c
        return mk(k, d, f"{num(a)} + {num(b)} + {num(c)} = ?", t, [(t - 10, "A carry in the tens place was missed."), (t + 100, "An extra carry was added."), (a + b, "The third addend was left out.")], "Add the three numbers column by column.")
    a = big(r, d); s = a + big(r, d)
    return mk(k, d, f"What number added to {num(a)} gives {num(s)}?", s - a, [(s + a, "This adds instead of finding the missing addend."), (s - a + 10, "Borrowing error."), (a, "This repeats the known addend.")], "Missing addend = sum − known addend.")


@fam(F, "Subtraction", concept="Subtraction and regrouping", tip="Check by adding the difference to the number subtracted.")
def subtraction(r, d, k):
    if r.random() < 0.5:
        b = big(r, d); a = b + big(r, d)
        return mk(k, d, f"{num(a)} − {num(b)} = ?", a - b, [(a + b, "Added instead of subtracting."), (a - b + 10, "Forgot to reduce after borrowing."), (a - b - 10, "Borrowed twice.")], "The difference plus the subtrahend equals the minuend.")
    s = big(r, d) * 3; x = r.randint(5, s // 3); y = r.randint(5, s // 3)
    return mk(k, d, f"A fund of {peso(s)} pays out {peso(x)} and then {peso(y)}. How much remains?", s - x - y, [(s - x, "The second payment was not deducted."), (s - x + y, "The second payment was added."), (s + x + y, "Both payments were added.")], "Subtract both payments from the fund.")


@fam(F, "Multiplication", concept="Multiplication and the distributive property", tip="Break a factor into tens and ones.")
def multiplication(r, d, k):
    if r.random() < 0.5:
        a, b = r.randint(12, d * 40), r.randint(6, d * 18)
        return mk(k, d, f"{a} × {b} = ?", a * b, [(a * b - a, "One group is missing."), (a * b + 10, "Carrying error."), (a + b, "Added instead of multiplying.")], "Product of the two factors.")
    n, p = r.randint(12, 20 + d * 10), r.randint(15, 30 * d + 20)
    return mk(k, d, f"An office buys {n} reams at {peso(p)} each. What is the total cost?", n * p, [(n + p, "Quantity and price were added."), (n * p - p, "One ream too few was counted."), (n * p + n, "Extra units were added.")], "Total = quantity × unit price.")


@fam(F, "Division", concept="Division and remainders", tip="Dividend = divisor × quotient + remainder.")
def division(r, d, k):
    if r.random() < 0.5:
        b, q = r.randint(4, 8 + d * 8), r.randint(12, 40 * d)
        return mk(k, d, f"{num(b * q)} ÷ {b} = ?", q, [(q + 1, "One group too many."), (q - 1, "One group too few."), (b, "This is the divisor.")], f"Because {b} × {q} = {num(b * q)}.")
    b, q = r.randint(6, 12), r.randint(10, 20 * d); m = r.randint(1, b - 1)
    return mk(k, d, f"{b * q + m} folders are packed {b} to a box. How many folders are left over?", m, [(q, "This is the number of full boxes."), (b - m, "This is how many more are needed to fill a box."), (m + 1, "Off by one.")], "The remainder is what is left after the full boxes.")


@fam(F, "Order of operations (PEMDAS)", concept="Order of operations", tip="Parentheses, exponents, then × ÷ left to right, then + − left to right.")
def pemdas(r, d, k):
    a, b, c, e = r.randint(3, 9 * d), r.randint(2, 6), r.randint(2, 7), r.randint(1, 9)
    if r.random() < 0.5:
        v = a + b * c - e
        return mk(k, d, f"{a} + {b} × {c} − {e} = ?", v, [((a + b) * c - e, "Added before multiplying."), (a + b * (c - e), "Subtracted before multiplying."), (a + b * c + e, "The final sign was ignored.")], "Multiply first, then add and subtract from left to right.")
    c2, q, b2, m = r.randint(2, 5), r.randint(2, 6 * d), r.randint(1, 8), r.randint(2, 5)
    n = c2 * q + b2
    return mk(k, d, f"({n} − {b2}) ÷ {c2} × {m} = ?", q * m, [(Fraction(n - b2, c2 * m), "Multiplied before dividing; × and ÷ go left to right."), (n - Fraction(b2, c2) * m, "The parentheses were ignored."), (q + m, "Added instead of multiplying.")], "Do the parentheses, then divide and multiply from left to right.")


R = "B1/Fractions"


def _frac(r, d):
    q = r.randint(3, 6 + d * 3)
    return Fraction(r.randint(1, q - 1), q)


@fam(R, "Proper fractions", "Improper fractions", "Mixed numbers", concept="Fraction forms", tip="Mixed to improper: whole × denominator + numerator.")
def forms(r, d, k):
    q = r.randint(3, 9); w = r.randint(2, 4 * d); p = r.randint(1, q - 1)
    if k.endswith("Mixed numbers") and r.random() < 0.5:
        n = w * q + p
        return mk(k, d, f"Write {n}/{q} as a mixed number.", f"{w} {p}/{q}", [(f"{p} {w}/{q}", "Quotient and remainder were swapped."), (f"{w + 1} {p}/{q}", "The whole part is one too large."), (f"{w} {q}/{p}", "Numerator and denominator of the fraction part were swapped.")], f"{n} ÷ {q} = {w} remainder {p}.", show=str)
    return mk(k, d, f"Write {w} {p}/{q} as an improper fraction.", f"{w * q + p}/{q}", [(f"{w + p}/{q}", "The whole number was added instead of multiplied."), (f"{w * p + q}/{q}", "Numerator and denominator were mixed up."), (f"{w * q - p}/{q}", "The fraction part was subtracted.")], f"{w} × {q} + {p} = {w * q + p}.", show=str)


@fam(R, "Simplifying fractions", "Equivalent fractions", concept="Greatest common divisor", tip="Divide or multiply both parts by the same number.")
def simplify(r, d, k):
    base = _frac(r, d); m = r.randint(2, 4 + d * 2)
    n, dd = base.numerator * m, base.denominator * m
    if k.endswith("Equivalent fractions"):
        m2 = r.randint(2, 9)
        return mk(k, d, f"{base} = ?/{base.denominator * m2}", base.numerator * m2, [(base.numerator + m2, "The numerator was added to instead of multiplied."), (base.numerator * m2 + 1, "Off by one."), (base.numerator, "The numerator must scale with the denominator.")], f"Multiply both parts by {m2}.")
    return mk(k, d, f"Simplify {n}/{dd} to lowest terms.", f"{base.numerator}/{base.denominator}", [(f"{n // m * 1}/{dd}", "Only the numerator was reduced."), (f"{n}/{dd // m}", "Only the denominator was reduced."), (f"{base.denominator}/{base.numerator}", "The fraction was inverted.")], f"Divide both by their GCD, {math.gcd(n, dd)}.", show=str)


@fam(R, "Comparing fractions", concept="Cross multiplication", tip="Compare a/b and c/d by comparing a×d with c×b.")
def compare(r, d, k):
    while True:
        a, b = _frac(r, d), _frac(r, d)
        if a != b:
            break
    big_, small = (a, b) if a > b else (b, a)
    return mk(k, d, f"Which fraction is greater: {a} or {b}?", big_, [(small, "This is the smaller fraction."), (Fraction(a.numerator + b.numerator, a.denominator + b.denominator), "Numerators and denominators were added."), (Fraction(a.denominator, a.numerator), "A fraction was inverted.")], "Cross-multiply to compare.")


@fam(R, "Addition and subtraction of fractions", concept="Least common denominator", tip="Convert to a common denominator before adding or subtracting.")
def fadd(r, d, k):
    a, b = _frac(r, d), _frac(r, d)
    if r.random() < 0.5:
        return mk(k, d, f"{a} + {b} = ?", a + b, [(Fraction(a.numerator + b.numerator, a.denominator + b.denominator), "Numerators and denominators were added separately."), (a * b, "The fractions were multiplied."), (a + b + Fraction(1, a.denominator * b.denominator), "Arithmetic slip.")], "Use the least common denominator, then add the numerators.")
    hi, lo = (a, b) if a >= b else (b, a)
    if hi == lo:
        hi = hi + Fraction(1, 7)
    return mk(k, d, f"{hi} − {lo} = ?", hi - lo, [(Fraction(hi.numerator - lo.numerator, hi.denominator - lo.denominator) if hi.denominator != lo.denominator else hi + lo, "Numerators and denominators were subtracted separately."), (hi + lo, "The fractions were added."), (hi - lo + Fraction(1, hi.denominator * lo.denominator), "Arithmetic slip.")], "Use the least common denominator, then subtract the numerators.")


@fam(R, "Multiplication and division of fractions", concept="Multiplying and dividing fractions", tip="To divide, multiply by the reciprocal.")
def fmul(r, d, k):
    a, b = _frac(r, d), _frac(r, d)
    if r.random() < 0.5:
        return mk(k, d, f"{a} × {b} = ?", a * b, [(a + b, "The fractions were added."), (a / b, "The second fraction was inverted."), (Fraction(a.numerator * b.denominator, a.denominator * b.numerator + 1), "Arithmetic slip.")], "Multiply numerators and denominators, then simplify.")
    return mk(k, d, f"{a} ÷ {b} = ?", a / b, [(a * b, "Multiplied without inverting the divisor."), (b / a, "The fractions were taken in the wrong order."), (a - b, "Subtracted instead of dividing.")], "Multiply by the reciprocal of the divisor.")


@fam(R, "Converting fractions to decimals", concept="Fraction as division", tip="a/b means a ÷ b.")
def f2d(r, d, k):
    q = r.choice([2, 4, 5, 8, 10, 20, 25]); p = r.randint(1, q - 1)
    v = Decimal(p) / Decimal(q)
    return mk(k, d, f"Express {p}/{q} as a decimal.", v, [(Decimal(q) / Decimal(p), "The division was inverted."), (v * 10, "Decimal point misplaced."), (v / 10, "Decimal point misplaced.")], f"{p} ÷ {q} = {fmt(v)}.")


D = "B1/Decimals"


@fam(D, "Decimal place values", "Decimal operations", concept="Decimal arithmetic", tip="Align points to add; count decimal places to multiply.")
def decops(r, d, k):
    a = Decimal(r.randint(10, 99 * d)) / 10 ** r.randint(1, 2); b = Decimal(r.randint(10, 99 * d)) / 10 ** r.randint(1, 2)
    if r.random() < 0.5:
        return mk(k, d, f"{fmt(a)} + {fmt(b)} = ?", a + b, [((a + b) * 10, "Decimal point misaligned."), ((a + b) / 10, "Decimal point misaligned."), (a + b + Decimal("0.1"), "Carrying error.")], "Line up the decimal points.")
    return mk(k, d, f"{fmt(a)} × {fmt(b)} = ?", a * b, [(a * b * 10, "Too few decimal places."), (a * b / 10, "Too many decimal places."), (a + b, "Added instead of multiplying.")], "Multiply as whole numbers, then place the point.")


@fam(D, "Rounding", concept="Rounding rules", tip="Look at the next digit: 5 or more rounds up.")
def rounding(r, d, k):
    x = Decimal(r.randint(10000, 99999)) / 1000; places = r.choice([0, 1, 2])
    q = Decimal(1).scaleb(-places)
    ans = x.quantize(q, rounding=ROUND_HALF_UP)
    wrong_floor = (x // q) * q
    return mk(k, d, f"Round {fmt(x)} to {'the nearest whole number' if places == 0 else f'{places} decimal place' + ('s' if places > 1 else '')}.", ans, [(wrong_floor, "The number was truncated, not rounded."), (ans + q, "Rounded up when it should not have been."), (ans - q, "Rounded down when it should not have been.")], "Look at the digit after the place you keep.")


@fam(D, "Decimal-to-fraction conversion", "Comparing decimal values", concept="Decimals and fractions", tip="Write over a power of ten, then reduce.")
def d2f(r, d, k):
    if k.endswith("Comparing decimal values"):
        a, b = Decimal(r.randint(100, 999)) / 1000, Decimal(r.randint(10, 99)) / 100
        if a == b:
            b += Decimal("0.01")
        big_, small = (a, b) if a > b else (b, a)
        return mk(k, d, f"Which is greater: {fmt(a)} or {fmt(b)}?", big_, [(small, "More digits does not mean a larger number.")], "Pad with zeros so both have the same number of places.")
    p = r.choice([2, 4, 5, 8, 10, 20, 25]); n = r.randint(1, p - 1)
    v = Fraction(n, p)
    return mk(k, d, f"Write {fmt(Decimal(n) / Decimal(p))} as a fraction in lowest terms.", v, [(Fraction(v.numerator, 10 * v.denominator), "Wrong power of ten."), (Fraction(v.denominator, v.numerator), "The fraction was inverted."), (Fraction(v.numerator + 1, v.denominator), "Off by one in the numerator.")], "Write the decimal over a power of ten and reduce.")


P = "B1/Percentages"


@fam(P, "Percentage, base, and rate", concept="P = R × B", tip="Identify which of part, rate and base is unknown.")
def pct_of(r, d, k):
    rate = r.choice([5, 10, 12, 15, 20, 25, 30, 40, 45, 60, 75]); base = r.randint(4, 40 * d) * 20
    kind = r.randint(0, 2)
    if kind == 0:
        part = base * rate // 100
        return mk(k, d, f"What is {rate}% of {num(base)}?", part, [(base * rate, "The percent was not divided by 100."), (base // rate, "Divided instead of multiplying by the rate."), (base - part, "This is the remainder, not the percentage.")], "Part = rate × base.")
    if kind == 1:
        part = base * rate // 100
        return mk(k, d, f"{num(part)} is {rate}% of what number?", base, [(part * rate // 100, "Multiplied the part by the rate."), (part + rate, "Added instead of dividing."), (part * 100, "The rate was left out.")], "Base = part ÷ rate.")
    part = base * rate // 100
    return mk(k, d, f"{num(part)} is what percent of {num(base)}?", rate, [(100 - rate, "This is the complement."), (rate * 10, "Decimal slip."), (part * 100 // (base + 100) + 1, "Used the wrong base.")], "Rate = part ÷ base × 100.", show=lambda v: f"{fmt(v)}%")


@fam(P, "Percentage increase and decrease", "Percentage change", concept="Percent multipliers", tip="Increase: × (1 + r). Decrease: × (1 − r).")
def pct_change(r, d, k):
    old = r.randint(5, 40 * d) * 20; rate = r.choice([5, 10, 15, 20, 25, 30, 40, 50])
    if k.endswith("Percentage change") and r.random() < 0.6:
        new = old * (100 + rate) // 100 if r.random() < 0.5 else old * (100 - rate) // 100
        ch = Fraction(new - old, old) * 100
        return mk(k, d, f"A value changes from {num(old)} to {num(new)}. What is the percentage change?", ch, [(-ch, "The sign is reversed."), (Fraction(new - old, new) * 100, "The new value was used as the base."), (new - old, "Raw change, not a percentage.")], "Change ÷ original × 100.", show=lambda v: f"{fmt(v)}%")
    up = r.random() < 0.5; v = old * (100 + rate) // 100 if up else old * (100 - rate) // 100
    return mk(k, d, f"A quantity of {num(old)} is {'increased' if up else 'decreased'} by {rate}%. What is the new quantity?", v, [(old * (100 - rate) // 100 if up else old * (100 + rate) // 100, "The wrong direction was used."), (old + rate if up else old - rate, "The percent was treated as an amount."), (old * rate // 100, "This is only the change.")], "Multiply by 1 ± rate.")


@fam(P, "Discounts", "Markup and markdown", "Commission", "Tax calculations", "Simple interest",
     concept="Percent applications", tip="Apply the rate to the right base: price, cost, sales or principal.")
def pct_apply(r, d, k):
    rate = r.choice([5, 10, 12, 15, 20, 25, 30]); amt = r.randint(10, 80 * d) * 50
    leaf = k.split("/")[-1]
    if leaf in ("Discounts", "Markup and markdown") and r.random() < 0.7:
        dis = amt * rate // 100
        return mk(k, d, f"A bag priced at {peso(amt)} is sold at a {rate}% discount. What is the sale price?", amt - dis, [(amt + dis, "The discount was added."), (dis, "This is the discount, not the price."), (amt - rate, "The percent was subtracted as a peso amount.")], "Sale price = price × (1 − rate).")
    if leaf == "Commission":
        c = amt * rate // 100
        return mk(k, d, f"An agent earns a {rate}% commission on sales of {peso(amt)}. How much is the commission?", c, [(amt - c, "This is the remainder after commission."), (amt + c, "The commission was added to the sales."), (c * 10, "Decimal slip.")], "Commission = rate × sales.", show=peso)
    if leaf == "Tax calculations":
        t = amt * rate // 100
        return mk(k, d, f"A purchase of {peso(amt)} carries a {rate}% tax. What is the total payable?", amt + t, [(t, "This is only the tax."), (amt - t, "The tax was subtracted."), (amt + rate, "The percent was treated as an amount.")], "Total = amount × (1 + tax rate).", show=peso)
    yrs = r.randint(1, 4)
    i = amt * rate * yrs // 100
    return mk(k, d, f"What is the simple interest on {peso(amt)} at {rate}% per year for {yrs} year{'s' if yrs > 1 else ''}?", i, [(amt + i, "This is the amount, not the interest."), (amt * rate // 100, "The number of years was ignored."), (i + amt * rate // 100, "One year too many.")], "I = P × r × t.", show=peso)


Q = "B1/Ratio and proportion"


@fam(Q, "Simplifying ratios", "Equivalent ratios", concept="Ratios in lowest terms", tip="Divide all terms by their GCD, using the same units.")
def ratio(r, d, k):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if math.gcd(a, b) != 1 or a == b:
        a, b = 3, 5
    m = r.randint(2, 4 + d * 3)
    if k.endswith("Equivalent ratios"):
        m2 = r.randint(2, 9)
        return mk(k, d, f"{a}:{b} = ?:{b * m2}", a * m2, [(a + m2, "Added instead of multiplied."), (a * m2 + 1, "Off by one."), (a, "The first term must scale too.")], f"Multiply both terms by {m2}.")
    return mk(k, d, f"Simplify the ratio {a * m}:{b * m}.", f"{a}:{b}", [(f"{b}:{a}", "The ratio was reversed."), (f"{a * m}:{b}", "Only one term was reduced."), (f"{a}:{b * m}", "Only one term was reduced.")], f"Divide both terms by {m}.", show=str)


@fam(Q, "Direct proportion", "Inverse proportion", "Unit rates", concept="Proportion", tip="Direct: quotient constant. Inverse: product constant.")
def proportion(r, d, k):
    a, b, c = r.randint(2, 9), r.randint(2, 9) * 2, r.randint(2, 9)
    if k.endswith("Inverse proportion"):
        w, days = r.choice([4, 6, 8, 12]), r.choice([6, 9, 12, 18]); w2 = w * r.choice([2, 3])
        ans = Fraction(w * days, w2)
        return mk(k, d, f"{w} workers finish a job in {days} days. How many days would {w2} workers need at the same pace?", ans, [(Fraction(w2 * days, w), "Direct proportion was used."), (days + (w2 - w), "Added instead of using a constant product."), (days * 2, "Guessed doubling.")], "Workers × days stays constant.")
    price = a * b; qty = c
    if k.endswith("Unit rates"):
        return mk(k, d, f"{b} notebooks cost {peso(a * b * 2)}. How much does one notebook cost?", a * 2, [(b * a * 2, "Multiplied instead of dividing."), (a, "Half the unit price."), (a * 2 + b, "Added the quantity.")], "Unit rate = total ÷ quantity.", show=peso)
    return mk(k, d, f"If {a} kg of rice costs {peso(price)}, how much do {a + qty} kg cost?", (a + qty) * b, [(price + qty, "Added instead of scaling."), (price * (a + qty), "Multiplied by the weight twice."), (qty * b, "Only the extra weight was priced.")], "Price per kg is constant.", show=peso)


@fam(Q, "Sharing quantities proportionally", concept="Sharing in a ratio", tip="Total ÷ sum of parts = value of one part.")
def share(r, d, k):
    a, b = r.randint(1, 5), r.randint(2, 7)
    unit = r.randint(5, 30 * d); total = (a + b) * unit * 10
    return mk(k, d, f"{peso(total)} is shared in the ratio {a}:{b}. How much is the larger share?", max(a, b) * unit * 10, [(min(a, b) * unit * 10, "This is the smaller share."), (total // 2, "Shared equally."), (max(a, b) * unit, "Decimal slip.")], f"One part = {num(total)} ÷ {a + b}.", show=peso)


O = "B1/Other arithmetic concepts"


@fam(O, "Greatest common divisor (GCD)", "Least common multiple (LCM)", "Factors and multiples", concept="GCD and LCM", tip="GCD from shared prime factors; LCM from all prime factors at their highest power.")
def gcdlcm(r, d, k):
    g = r.choice([2, 3, 4, 5, 6, 7, 8, 9, 12]); a, b = g * r.randint(2, 4 + d * 2), g * r.randint(2, 4 + d * 2)
    if a == b:
        b += g
    gg, ll = math.gcd(a, b), a * b // math.gcd(a, b)
    if k.endswith("(LCM)"):
        return mk(k, d, f"What is the least common multiple of {a} and {b}?", ll, [(a * b, "This is a common multiple, not the least."), (gg, "This is the GCD."), (max(a, b), "This is not a multiple of the other number.")], "LCM = a × b ÷ GCD.")
    if k.endswith("multiples"):
        n = r.randint(12, 60 * d)
        f = [x for x in range(1, n + 1) if n % x == 0]
        return mk(k, d, f"How many positive factors does {n} have?", len(f), [(len(f) + 1, "Off by one."), (len(f) - 1, "A factor was missed."), (n // 2, "Not the factor count.")], "List the divisors in pairs.")
    return mk(k, d, f"What is the greatest common divisor of {a} and {b}?", gg, [(ll, "This is the LCM."), (gg * 2 if a % (gg * 2) == 0 and b % (gg * 2) == 0 else gg + 1, "Not a divisor of both."), (1, "The numbers share a larger common factor.")], "Use shared prime factors.")


@fam(O, "Prime and composite numbers", "Divisibility rules", concept="Primes and divisibility", tip="A prime has exactly two factors; test divisibility by digit rules.")
def primes(r, d, k):
    if k.endswith("Divisibility rules"):
        div = r.choice([3, 4, 6, 9])
        yes = div * r.randint(10, 99 * d + 20)
        no = []
        while len(no) < 3:
            n = yes + r.choice([-2, -1, 1, 2, div + 1, div - 1, 2 * div + 1]) * r.randint(1, 3)
            if n > 10 and n % div and n not in no:
                no.append(n)
        rule = {3: "the digit sum is a multiple of 3", 4: "the last two digits form a multiple of 4", 6: "it is even and its digit sum is a multiple of 3", 9: "the digit sum is a multiple of 9"}[div]
        return mk(k, d, f"Which of these numbers is divisible by {div}?", yes, [(n, f"{num(n)} ÷ {div} leaves a remainder of {n % div}.") for n in no], f"{num(yes)} is divisible by {div} because {rule}.")
    lo = 10 + 20 * (d - 1)
    ps = [n for n in range(lo, lo + 60) if all(n % i for i in range(2, int(n ** 0.5) + 1))]
    cs = [n for n in range(lo, lo + 60) if n not in ps]
    p = r.choice(ps); w = r.sample(cs, 3)
    return mk(k, d, "Which of these numbers is prime?", p, [(x, f"{x} = {[i for i in range(2, x) if x % i == 0][0]} × {x // [i for i in range(2, x) if x % i == 0][0]}.") for x in w], f"{p} has no divisors other than 1 and itself.")


@fam(O, "Exponents", "Square roots", concept="Exponents and roots", tip="Same base: add exponents when multiplying. √n² = n.")
def powers(r, d, k):
    if k.endswith("Square roots"):
        n = r.randint(3, 10 + 12 * d)
        return mk(k, d, f"√{n * n} = ?", n, [(n * 2, "Doubled instead of rooting."), (n * n // 2, "Halved instead of rooting."), (n + 1, "Off by one.")], f"{n} × {n} = {n * n}.")
    b, m, n = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
    if r.random() < 0.5:
        return mk(k, d, f"{b}^{m} × {b}^{n} = {b}^?", m + n, [(m * n, "Exponents were multiplied."), (m - n if m > n else m + n + 1, "Exponents were subtracted."), (m + n + 1, "Off by one.")], "Same base: add the exponents.")
    return mk(k, d, f"{b}^{m} = ?", b ** m, [(b * m, "Multiplied the base by the exponent."), (b ** (m - 1), "One factor of the base is missing."), (b ** (m + 1), "One extra factor of the base.")], f"Multiply {b} by itself {m} times.")


@fam(O, "Signed-number operations", concept="Signed numbers", tip="Like signs multiply to positive; unlike signs to negative.")
def signed(r, d, k):
    a, b = r.randint(2, 9 * d), r.randint(2, 9 * d)
    ops = [("+", -a, b, -a + b), ("−", -a, b, -a - b), ("×", -a, -b, a * b), ("×", -a, b, -a * b), ("−", a, -b, a + b)]
    op, x, y, v = r.choice(ops)
    sx, sy = f"({x})" if x < 0 else str(x), f"({y})" if y < 0 else str(y)
    return mk(k, d, f"{sx} {op} {sy} = ?", v, [(-v, "The sign is wrong."), (abs(x) + abs(y) if v != abs(x) + abs(y) else abs(x * y), "The signs were ignored."), (v + 2, "Arithmetic slip.")], "Apply the sign rules.")
