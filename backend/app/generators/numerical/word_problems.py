"""B3: age, motion, work, financial, quantity and basic algebra problems."""

from fractions import Fraction

from .helpers import fam, fmt, mk, peso
from .helpers import pct as show_pct

A = "B3/Age problems"


@fam(
    A,
    "Present ages",
    "Age relationships",
    "Past ages",
    "Future ages",
    concept="Age problems",
    tip="Let one variable be an age; the difference between ages never changes.",
)
def ages(r, d, k):
    child = r.randint(5, 10 * d + 5)
    mult = r.randint(2, 4)
    parent = child * mult
    yrs = r.randint(2, 9)
    leaf = k.split("/")[-1]
    if leaf == "Future ages":
        return mk(
            k,
            d,
            f"A parent is {mult} times as old as a child, who is {child}. How old will the parent be in {yrs} years?",
            parent + yrs,
            [
                (parent, "The years were not added."),
                (child + yrs, "This is the child's future age."),
                (parent * 2, "Doubled."),
            ],
            "Add the same years to the present age.",
        )
    if leaf == "Past ages":
        yrs = min(yrs, child - 1)
        return mk(
            k,
            d,
            f"A parent is {mult} times as old as a child, who is {child}. How old was the parent {yrs} years ago?",
            parent - yrs,
            [
                (parent, "The years were not subtracted."),
                (child - yrs, "This is the child's past age."),
                (parent + yrs, "Added instead of subtracting."),
            ],
            "Subtract the same years from the present age.",
        )
    diff = parent - child
    if leaf == "Age relationships":
        return mk(
            k,
            d,
            f"A parent is {diff} years older than a child. How much older will the parent be in {yrs} years?",
            diff,
            [
                (diff + yrs, "The difference does not change."),
                (diff - yrs, "The difference does not change."),
                (yrs, "This is the elapsed time."),
            ],
            "The gap between two ages stays constant.",
        )
    total = parent + child
    return mk(
        k,
        d,
        f"The sum of a parent's and child's ages is {total}. The parent is {mult} times as old as the child. How old is the child?",
        child,
        [
            (parent, "This is the parent's age."),
            (total // mult, "Divided the sum by the multiplier only."),
            (child + 1, "Off by one."),
        ],
        f"c + {mult}c = {total}, so c = {total} ÷ {mult + 1}.",
    )


M = "B3/Distance, rate, and time"


@fam(M, "Distance calculations", "Speed calculations", "Travel time", concept="d = r × t", tip="Keep units consistent.")
def motion(r, d, k):
    v, t = r.randint(4, 9 * d + 4) * 10, r.randint(2, 6)
    dist = v * t
    leaf = k.split("/")[-1]
    if leaf == "Speed calculations":
        return mk(
            k,
            d,
            f"A bus covers {dist} km in {t} hours at a steady speed. What is its speed in km/h?",
            v,
            [(dist * t, "Multiplied instead of dividing."), (dist + t, "Added."), (v + 10, "Arithmetic slip.")],
            "Speed = distance ÷ time.",
        )
    if leaf == "Travel time":
        return mk(
            k,
            d,
            f"How many hours does it take to travel {dist} km at {v} km/h?",
            t,
            [(dist * v, "Multiplied."), (t + 1, "Off by one."), (v // t if v % t == 0 else t * 2, "Wrong operation.")],
            "Time = distance ÷ speed.",
        )
    return mk(
        k,
        d,
        f"A car travels at {v} km/h for {t} hours. How far does it go?",
        dist,
        [(v + t, "Added."), (v // t if v % t == 0 else dist - v, "Divided."), (dist + v, "One hour too many.")],
        "Distance = speed × time.",
        show=lambda x: f"{fmt(x)} km",
    )


@fam(
    M,
    "Meeting problems",
    "Catching-up problems",
    concept="Relative speed",
    tip="Toward each other: add speeds. Same direction: subtract speeds.",
)
def relative(r, d, k):
    a, b = r.randint(4, 9) * 5, r.randint(2, 6) * 5
    t = r.randint(2, 5)
    if k.endswith("Meeting problems"):
        gap = (a + b) * t
        return mk(
            k,
            d,
            f"Two cyclists start {gap} km apart and ride toward each other at {a} km/h and {b} km/h. After how many hours do they meet?",
            t,
            [
                (Fraction(gap, abs(a - b) or 1), "Speeds were subtracted."),
                (Fraction(gap, a), "Only one speed was used."),
                (t + 1, "Off by one."),
            ],
            "Closing speed = sum of the speeds.",
            show=lambda x: fmt(x),
        )
    gap = (a - b) * t if a > b else (b - a) * t
    fast, slow = max(a, b), min(a, b)
    if fast == slow:
        fast += 5
        gap = (fast - slow) * t
    return mk(
        k,
        d,
        f"A car at {fast} km/h chases a truck at {slow} km/h that is {gap} km ahead. After how many hours does the car catch the truck?",
        t,
        [
            (Fraction(gap, fast + slow), "Speeds were added."),
            (Fraction(gap, fast), "Only the car's speed was used."),
            (t + 1, "Off by one."),
        ],
        "Closing speed = difference of speeds.",
        show=lambda x: fmt(x),
    )


W = "B3/Work problems"


def _pair(r, d):
    while True:
        a, b = r.randint(2, 12 + 6 * d), r.randint(2, 12 + 6 * d)
        both = Fraction(a * b, a + b)
        if a != b and both.denominator <= 6:
            return a, b, both


@fam(W, "Individual work rates", concept="Work rates", tip="A job done in n hours has rate 1/n per hour.")
def work_individual(r, d, k):
    a = r.randint(4, 12 + 6 * d)
    h = r.randint(2, a - 1)
    return mk(
        k,
        d,
        f"A worker finishes a job in {a} hours. What fraction of the job is done in {h if h < a else 1} hour{'s' if h < a and h > 1 else ''}?",
        Fraction(h if h < a else 1, a),
        [
            (Fraction(a, h if h < a else 1), "Inverted."),
            (Fraction(1, a * (h if h < a else 1)), "Wrong rate."),
            (Fraction(1, a) + 1, "Added the whole job."),
        ],
        "Fraction = time worked ÷ time for the whole job.",
    )


@fam(W, "Combined work rates", concept="Work rates", tip="Add rates, never times.")
def work_combined(r, d, k):
    a, b, both = _pair(r, d)
    return mk(
        k,
        d,
        f"One worker can finish a job in {a} hours and another in {b} hours. Working together, how many hours do they need?",
        both,
        [
            (Fraction(a + b, 2), "Averaged the times."),
            (a + b, "Added the times."),
            (abs(a - b) or 1, "Subtracted the times."),
        ],
        f"1/{a} + 1/{b} = 1/t.",
    )


@fam(
    W,
    "Time required to complete a task",
    concept="Time to complete a task",
    tip="Convert the information to rates: 1/time, then solve for the missing time.",
)
def work_time_required(r, d, k):
    if r.random() < 0.5:
        a, b, both = _pair(r, d)
        return mk(
            k,
            d,
            f"Working alone, Ana can finish a task in {a} hours. Working together, Ana and Ben finish it in {fmt(both)} hours. How long would Ben need alone?",
            b,
            [
                (Fraction(a * both, a + both), "The times were added instead of the rates."),
                (a - both if a > both else a + both, "The times were subtracted."),
                (a, "This is Ana's time."),
            ],
            "Ben's rate = 1/together − 1/Ana's time.",
            show=lambda v: f"{fmt(v)} hours",
        )
    m = r.randint(2, 6)
    t = r.randint(2, 6 + 2 * d)
    a = m * t
    return mk(
        k,
        d,
        f"One worker alone needs {a} hours to finish a task. How many hours do {m} workers of the same speed need?",
        t,
        [
            (a * m, "Multiplied; more workers take less time."),
            (a - m, "Subtracted the number of workers."),
            (a + m, "Added the number of workers."),
        ],
        f"{a} hours ÷ {m} workers = {t} hours.",
        show=lambda v: f"{fmt(v)} hours",
    )


F = "B3/Financial problems"


@fam(
    F,
    "Buying and selling",
    "Profit and loss",
    "Discounts",
    "Simple interest",
    "Budget allocation",
    concept="Business arithmetic",
    tip="Profit = selling price − cost; percent profit is measured on cost.",
)
def finance(r, d, k):
    cost = r.randint(5, 50 * d) * 20
    pct = r.choice([10, 20, 25, 30, 40, 50])
    profit = cost * pct // 100
    leaf = k.split("/")[-1]
    if leaf == "Profit and loss":
        return mk(
            k,
            d,
            f"An item costing {peso(cost)} is sold for {peso(cost + profit)}. What is the percent profit?",
            pct,
            [
                (Fraction(profit * 100, cost + profit), "The selling price was used as the base."),
                (profit, "This is the peso profit."),
                (pct * 2, "Doubled."),
            ],
            "Percent profit = profit ÷ cost × 100.",
            show=show_pct,
        )
    if leaf == "Simple interest":
        yrs = r.randint(1, 4)
        return mk(
            k,
            d,
            f"{peso(cost * 10)} is invested at {pct // 5}% simple interest per year for {yrs} years. How much interest is earned?",
            cost * 10 * (pct // 5) * yrs // 100,
            [
                (cost * 10 * (pct // 5) // 100, "Only one year of interest."),
                (cost * 10 + cost * 10 * (pct // 5) * yrs // 100, "This includes the principal."),
                (cost * 10 * yrs // 100, "The rate was left out."),
            ],
            "I = P × r × t.",
            show=peso,
        )
    if leaf == "Budget allocation":
        bud = cost * 10
        share = pct
        return mk(
            k,
            d,
            f"A budget of {peso(bud)} sets aside {share}% for supplies. How much is left for other uses?",
            bud - bud * share // 100,
            [
                (bud * share // 100, "This is the supplies allocation."),
                (bud + bud * share // 100, "Added."),
                (bud - share, "The percent was subtracted as pesos."),
            ],
            "Remaining = budget × (1 − share).",
            show=peso,
        )
    if leaf == "Discounts":
        return mk(
            k,
            d,
            f"A {peso(cost * 2)} item is discounted {pct}%. What is the selling price?",
            cost * 2 - cost * 2 * pct // 100,
            [
                (cost * 2 * pct // 100, "This is the discount."),
                (cost * 2 + cost * 2 * pct // 100, "Added the discount."),
                (cost * 2 - pct, "The percent was subtracted as pesos."),
            ],
            "Price × (1 − discount).",
            show=peso,
        )
    return mk(
        k,
        d,
        f"A vendor buys goods for {peso(cost)} and sells them at a {pct}% profit. What is the selling price?",
        cost + profit,
        [
            (profit, "This is the profit only."),
            (cost - profit, "Treated as a loss."),
            (cost + pct, "The percent was added as pesos."),
        ],
        "Selling price = cost × (1 + profit rate).",
        show=peso,
    )


Q = "B3/Quantity problems"


@fam(
    Q,
    "Ratio distribution",
    "Mixtures",
    "Average quantities",
    "Unit conversion",
    concept="Quantity problems",
    tip="Translate the situation into totals, parts and units.",
)
def quantity(r, d, k):
    leaf = k.split("/")[-1]
    if leaf == "Average quantities":
        n = r.randint(4, 6)
        vals = [r.randint(60, 98) for _ in range(n)]
        return mk(
            k,
            d,
            f"What is the average of {', '.join(map(str, vals))}?",
            Fraction(sum(vals), n),
            [
                (sum(vals), "This is the total."),
                (Fraction(sum(vals), n + 1), "Wrong divisor."),
                (Fraction(max(vals) + min(vals), 2), "This is the midrange."),
            ],
            "Average = sum ÷ count.",
        )
    if leaf == "Unit conversion":
        big_, small, factor, label = r.choice(
            [
                ("km", "m", 1000, "meters"),
                ("m", "cm", 100, "centimeters"),
                ("kg", "g", 1000, "grams"),
                ("hours", "minutes", 60, "minutes"),
                ("L", "mL", 1000, "milliliters"),
                ("days", "hours", 24, "hours"),
            ]
        )
        n = r.randint(2, 9 * d + 3)
        return mk(
            k,
            d,
            f"How many {label} are in {n} {big_}?",
            n * factor,
            [
                (n * factor // 10, f"Used {factor // 10} per {big_[:-1] if big_.endswith('s') else big_}."),
                (n * factor * 10, f"Used {factor * 10} per unit."),
                (n + factor, "Added instead of multiplying."),
            ],
            f"1 {big_[:-1] if big_.endswith('s') else big_} = {factor:,} {small}.",
            show=lambda x: f"{fmt(x)} {small}",
        )
    if leaf == "Mixtures":
        a, b = r.randint(2, 6) * 5, r.randint(2, 6) * 5
        pa, pb = r.choice([20, 40, 60]), r.choice([10, 30, 50])
        tot = a + b
        ans = Fraction(a * pa + b * pb, tot)
        return mk(
            k,
            d,
            f"{a} L of a {pa}% solution is mixed with {b} L of a {pb}% solution. What is the concentration of the mixture?",
            ans,
            [
                (Fraction(pa + pb, 2), "Simple average of the percents, ignoring volumes."),
                (pa + pb, "Added the percents."),
                (Fraction(a * pa + b * pb, 100), "This is the amount of solute, not the percent."),
            ],
            "Total solute ÷ total volume.",
            show=show_pct,
        )
    a, b = r.randint(1, 4), r.randint(2, 6)
    unit = r.randint(3, 15)
    return mk(
        k,
        d,
        f"Two numbers are in the ratio {a}:{b}, and their sum is {(a + b) * unit}. What is the larger number?",
        max(a, b) * unit,
        [
            (min(a, b) * unit, "This is the smaller number."),
            ((a + b) * unit // 2, "Split equally."),
            (max(a, b) * unit + unit, "One part too many."),
        ],
        f"One part = {(a + b) * unit} ÷ {a + b}.",
    )


X = "B3/Basic algebra applications"


@fam(
    X,
    "Translating words into equations",
    "One-variable equations",
    "Number relationships",
    concept="Equations",
    tip="Define the unknown, write the equation, then solve.",
)
def equations(r, d, k):
    x = r.randint(2, 12 * d)
    a = r.randint(2, 6)
    b = r.randint(1, 20)
    c = a * x + b
    leaf = k.split("/")[-1]
    if leaf == "Translating words into equations":
        return (
            mk(
                k,
                d,
                f"Which equation fits: 'Six more than {a} times a number is {c}'?",
                f"{a}n + {b} = {c}",
                [
                    (f"{a + b}n = {c}", "Terms were combined incorrectly."),
                    (f"{a}(n + {b}) = {c}", "The addition belongs outside the multiplication."),
                    (f"{a}n − {b} = {c}", "The wrong operation was used."),
                ],
                "Times first, then add.",
                show=str,
            )
            if False
            else mk(
                k,
                d,
                f"Which equation fits: '{b} more than {a} times a number is {c}'?",
                f"{a}n + {b} = {c}",
                [
                    (f"{a + b}n = {c}", "Terms were combined incorrectly."),
                    (f"{a}(n + {b}) = {c}", "The addition belongs outside the multiplication."),
                    (f"{a}n − {b} = {c}", "The wrong operation was used."),
                ],
                "Multiply the number by the factor, then add.",
                show=str,
            )
        )
    if leaf == "Number relationships":
        return mk(
            k,
            d,
            f"Twice a number decreased by {b} equals {2 * x - b}. What is the number?",
            x,
            [
                (2 * x - b, "This is the result."),
                (x + b, "Added instead of undoing the subtraction."),
                (x * 2, "Doubled again."),
            ],
            "Add the subtracted amount back, then halve.",
        )
    return mk(
        k,
        d,
        f"Solve for x: {a}x + {b} = {c}",
        x,
        [
            ((c + b) // a if (c + b) % a == 0 else x + 1, "The constant was added."),
            (c - b, "Did not divide by the coefficient."),
            (x + 1, "Off by one."),
        ],
        "Subtract the constant, then divide.",
    )


@fam(
    X,
    "Consecutive integers",
    "Basic inequalities",
    concept="Integers and inequalities",
    tip="Represent consecutive integers as n, n + 1, n + 2.",
)
def consec(r, d, k):
    n = r.randint(3, 20 * d)
    if k.endswith("Basic inequalities"):
        a, b = r.randint(2, 5), r.randint(1, 9)
        lim = a * n + b
        return mk(
            k,
            d,
            f"What is the greatest integer x such that {a}x + {b} ≤ {lim + 1}?",
            n,
            [
                (n + 1, "The inequality is not satisfied by this value."),
                (n - 1, "A larger integer also works."),
                (lim, "The coefficient was ignored."),
            ],
            f"x ≤ {(lim + 1 - b) / a:.2f}, so the greatest integer is {n}.",
        )
    return mk(
        k,
        d,
        f"Three consecutive integers have a sum of {3 * n + 3}. What is the smallest?",
        n,
        [
            (n + 1, "This is the middle integer."),
            (n + 2, "This is the largest."),
            ((3 * n + 3) // 3 - 2, "Off by one."),
        ],
        "The sum of three consecutive integers is 3 × the middle one.",
    )
