"""C6 Data analysis and interpretation: tables, charts and statistics. Every answer is computed from the generated data."""

import random
from math import gcd
from typing import Any

from app.generators.numerical.helpers import fam, mk

OFFICES = [
    "Records",
    "Treasury",
    "Licensing",
    "Health",
    "Planning",
    "Engineering",
    "Assessor",
    "Civil Registry",
    "Social Welfare",
    "Library",
]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
MEASURES = [
    ("requests", "requests received"),
    ("documents", "documents processed"),
    ("clients", "clients served"),
    ("permits", "permits issued"),
    ("applications", "applications filed"),
]
T, G, S, A = "C6/Tables", "C6/Graphs", "C6/Statistical interpretation", "C6/Applied interpretation"


def values(r: random.Random, n: int, lo: int, hi: int, step: int = 5, distinct: bool = True) -> list[int]:
    pool = list(range(lo, hi + 1, step))
    return r.sample(pool, n) if distinct else [r.choice(pool) for _ in range(n)]


def setup(r: random.Random, d: int, n: int | None = None, lo=20, hi=200, step=5):
    n = n or r.choice([4, 5, 6])
    names = r.sample(OFFICES, n)
    noun, phrase = r.choice(MEASURES)
    hi = [hi // 2, hi, hi * 3][d - 1] if hi > 60 else hi
    return names, values(r, n, lo, hi, step), noun, phrase


def table(names, vals, noun, head="Office"):
    return {"table": {"head": [head, noun.capitalize()], "rows": [[a, b] for a, b in zip(names, vals, strict=False)]}}


def chart(kind, names, vals):
    return {"chart": {"type": kind, "labels": names, "values": vals}}


def other_labels(names, correct, k=3):
    return [(x, "This office has a different value than the one asked about.") for x in names if x != correct][:k]


# ---------------------------------------------------------------- tables
@fam(
    T,
    "Reading tabular information",
    concept="Reading a table",
    tip="Find the row first, then the column, and read the single cell where they meet.",
)
def t_read(r, d, leaf):
    names, v, noun, phrase = setup(r, d)
    i = r.randrange(len(names))
    q = mk(
        leaf,
        d,
        f"According to the table, how many {phrase} did {names[i]} have?",
        v[i],
        [(v[j], f"{v[j]} belongs to {names[j]}, not {names[i]}.") for j in range(len(names)) if j != i],
        f"The {names[i]} row shows {v[i]}.",
    )
    q.extra = table(names, v, noun)
    return q


@fam(
    T,
    "Comparing values",
    concept="Comparing values in a table",
    tip="Read both values before deciding; do not rely on the order of the rows.",
)
def t_compare(r, d, leaf):
    names, v, noun, phrase = setup(r, d, 5)
    i, j = r.sample(range(len(names)), 2)
    big = names[i] if v[i] > v[j] else names[j]
    q = mk(
        leaf,
        d,
        f"Which office had more {phrase}, {names[i]} or {names[j]}?",
        big,
        [
            (names[i] if big == names[j] else names[j], "This one has the smaller value."),
            ("Both are equal", f"The values are {v[i]} and {v[j]}, which differ."),
            ("It cannot be determined from the table", "Both values are given in the table."),
        ],
        f"{names[i]} has {v[i]} and {names[j]} has {v[j]}, so {big} has more.",
        show=str,
    )
    q.extra = table(names, v, noun)
    return q


@fam(
    T,
    "Highest and lowest values",
    concept="Maximum and minimum",
    tip="Scan the whole column once for the largest and once for the smallest.",
)
def t_extreme(r, d, leaf):
    names, v, noun, phrase = setup(r, d, 5)
    hi = r.random() < 0.5
    t = max(v) if hi else min(v)
    ans = names[v.index(t)]
    q = mk(
        leaf,
        d,
        f"Which office had the {'highest' if hi else 'lowest'} number of {phrase}?",
        ans,
        other_labels(names, ans),
        f"{ans} has {t}, the {'largest' if hi else 'smallest'} value in the column.",
        show=str,
    )
    q.extra = table(names, v, noun)
    return q


@fam(
    T,
    "Calculating differences",
    concept="Difference between two values",
    tip="Subtract the smaller from the larger; check the order the question asks for.",
)
def t_diff(r, d, leaf):
    names, v, noun, phrase = setup(r, d, 5)
    i, j = r.sample(range(len(names)), 2)
    a, b = (i, j) if v[i] > v[j] else (j, i)
    q = mk(
        leaf,
        d,
        f"How many more {phrase} did {names[a]} have than {names[b]}?",
        v[a] - v[b],
        [
            (v[a] + v[b], "That adds the two values instead of subtracting."),
            (v[a], "That is only the larger value."),
            (v[b] - 5 if v[b] > 5 else v[b] + 10, None),
        ],
        f"{v[a]} − {v[b]} = {v[a] - v[b]}.",
    )
    q.extra = table(names, v, noun)
    return q


@fam(
    T,
    "Calculating percentages",
    concept="Percent of a total",
    tip="Percent = part ÷ total × 100. Add the whole column first to get the total.",
)
def t_pct(r, d, leaf):
    n = r.choice([4, 5])
    total = r.choice([200, 400, 500, 800, 1000, 600])
    while True:
        cuts = sorted(r.sample(range(1, 20), n - 1))
        shares = [b - a for a, b in zip([0] + cuts, cuts + [20], strict=False)]
        if all(s >= 1 for s in shares) and len(set(shares)) == n:
            break
    vals = [s * total // 20 for s in shares]
    names = r.sample(OFFICES, n)
    noun, phrase = r.choice(MEASURES)
    i = r.randrange(n)
    p = shares[i] * 5
    q = mk(
        leaf,
        d,
        f"What percent of all {phrase} went to {names[i]}?",
        p,
        [(p + 5, None), (max(5, p - 5), None), (vals[i], "That is the count, not the percent of the total.")],
        f"Total = {sum(vals)}. {vals[i]} ÷ {sum(vals)} × 100 = {p}%.",
        show=lambda x: f"{x}%",
    )
    q.extra = table(names, vals, noun)
    return q


# ---------------------------------------------------------------- graphs
@fam(
    G,
    "Bar graphs",
    concept="Reading a bar graph",
    tip="Read the height of each bar against the scale, not the bar's position.",
)
def g_bar(r, d, leaf):
    names, v, noun, phrase = setup(r, d, 5)
    k = r.choice(["read", "sum", "diff"])
    i, j = r.sample(range(5), 2)
    wr: list[tuple[Any, str | None]]
    if k == "read":
        stem, ans, wr, why = (
            f"What value does the bar for {names[i]} show?",
            v[i],
            [(v[j], None), (v[i] + 10, None), (v[i] - 10 if v[i] > 10 else v[i] + 20, None)],
            f"The bar for {names[i]} reaches {v[i]}.",
        )
    elif k == "sum":
        stem, ans, wr, why = (
            f"What is the combined value of the bars for {names[i]} and {names[j]}?",
            v[i] + v[j],
            [
                (abs(v[i] - v[j]), "That subtracts instead of adding."),
                (v[i] + v[j] + 10, None),
                (v[i] + v[j] - 10, None),
            ],
            f"{v[i]} + {v[j]} = {v[i] + v[j]}.",
        )
    else:
        a, b = (i, j) if v[i] > v[j] else (j, i)
        stem, ans, wr, why = (
            f"How much taller is the bar for {names[a]} than the bar for {names[b]}?",
            v[a] - v[b],
            [(v[a] + v[b], "That adds instead of subtracting."), (v[a], None), (v[a] - v[b] + 10, None)],
            f"{v[a]} − {v[b]} = {v[a] - v[b]}.",
        )
    q = mk(leaf, d, stem, ans, wr, why)
    q.extra = chart("bar", names, v)
    return q


@fam(
    G,
    "Line graphs",
    concept="Reading a line graph",
    tip="A line graph shows change over time; compare neighbouring points to see rises and falls.",
)
def g_line(r, d, leaf):
    m = r.choice([5, 6])
    start = r.randrange(0, len(MONTHS) - m + 1)
    months = MONTHS[start : start + m]
    v = values(r, m, 10, 100, 5)
    k = r.choice(["peak", "rise", "val"])
    if k == "peak":
        ans = months[v.index(max(v))]
        q = mk(
            leaf,
            d,
            "In which month was the value highest?",
            ans,
            [(x, "The line is lower at this point.") for x in months if x != ans][:3],
            f"The highest point is {max(v)} in {ans}.",
            show=str,
        )
    elif k == "rise":
        ch = [v[i + 1] - v[i] for i in range(m - 1)]
        if max(ch) <= 0:
            v = sorted(v)
            ch = [v[i + 1] - v[i] for i in range(m - 1)]
        i = ch.index(max(ch))
        ans = f"{months[i]} to {months[i + 1]}"
        wr = [
            (f"{months[j]} to {months[j + 1]}", "The rise between these months is smaller.")
            for j in range(m - 1)
            if j != i
        ][:3]
        q = mk(
            leaf,
            d,
            "Between which two consecutive months was the increase greatest?",
            ans,
            wr,
            f"The largest rise is {max(ch)}, from {months[i]} to {months[i + 1]}.",
            show=str,
        )
    else:
        i = r.randrange(m)
        q = mk(
            leaf,
            d,
            f"What value does the line show for {months[i]}?",
            v[i],
            [(v[j], None) for j in range(m) if j != i],
            f"The point for {months[i]} is at {v[i]}.",
        )
    q.extra = chart("line", months, v)
    return q


@fam(
    G,
    "Pie charts",
    concept="Reading a pie chart",
    tip="Each slice is a percent of the whole. Amount = percent × total.",
)
def g_pie(r, d, leaf):
    n = r.choice([4, 4, 5])
    cuts = sorted(r.sample(range(1, 20), n - 1))
    shares = [(b - a) * 5 for a, b in zip([0] + cuts, cuts + [20], strict=False)]
    names = r.sample(["Salaries", "Supplies", "Training", "Repairs", "Travel", "Utilities", "Equipment"], n)
    total = r.choice([200, 400, 500, 800, 1000, 2000])
    i = r.randrange(n)
    amt = total * shares[i] // 100
    q = mk(
        leaf,
        d,
        f"The budget is {total:,} thousand pesos. How many thousand pesos go to {names[i]}?",
        amt,
        [
            (total * (shares[i] + 5) // 100, None),
            (shares[i], "That is the percent, not the amount."),
            (total * max(5, shares[i] - 5) // 100, None),
        ],
        f"{shares[i]}% of {total:,} = {amt:,}.",
    )
    q.extra = chart("pie", names, shares)
    return q


@fam(G, "Histograms", concept="Reading a histogram", tip="Each bar is a class interval; its height is the frequency.")
def g_hist(r, d, leaf):
    k = r.choice([5, 5, 6])
    labels = [f"{a * 10}–{a * 10 + 9}" for a in range(k)]
    f = values(r, k, 5, 60, 5)
    kind = r.choice(["most", "total", "first2"])
    if kind == "most":
        ans = labels[f.index(max(f))]
        q = mk(
            leaf,
            d,
            "Which class has the greatest frequency?",
            ans,
            [(x, "A bar for this class is shorter.") for x in labels if x != ans][:3],
            f"The tallest bar is {max(f)}, for {ans}.",
            show=str,
        )
    elif kind == "total":
        q = mk(
            leaf,
            d,
            "How many observations are there in all?",
            sum(f),
            [(sum(f) - 5, None), (sum(f) + 5, None), (max(f), "That is only the tallest bar.")],
            f"Add all bars: {' + '.join(map(str, f))} = {sum(f)}.",
        )
    else:
        q = mk(
            leaf,
            d,
            f"How many fall in the classes {labels[0]} and {labels[1]} together?",
            f[0] + f[1],
            [(f[0], "That is only the first class."), (f[1] + f[2], None), (sum(f), "That is all classes.")],
            f"{f[0]} + {f[1]} = {f[0] + f[1]}.",
        )
    q.extra = chart("hist", labels, f)
    return q


@fam(
    G,
    "Pictographs",
    concept="Reading a pictograph",
    tip="Multiply the number of symbols by the value of one symbol (here, 10).",
)
def g_picto(r, d, leaf):
    names, _, _, _ = setup(r, d, 5)
    v = values(r, 5, 20, 120, 10)
    i, j = r.sample(range(5), 2)
    a, b = (i, j) if v[i] > v[j] else (j, i)
    if r.random() < 0.5:
        q = mk(
            leaf,
            d,
            f"Each symbol stands for 10. How many does {names[i]} represent?",
            v[i],
            [(v[i] // 10, "That counts symbols without multiplying by 10."), (v[i] + 10, None), (v[j], None)],
            f"{v[i] // 10} symbols × 10 = {v[i]}.",
        )
    else:
        q = mk(
            leaf,
            d,
            f"What is the difference between {names[a]} and {names[b]}?",
            v[a] - v[b],
            [
                (v[a] + v[b], "That adds instead of subtracting."),
                ((v[a] - v[b]) // 10, "That is the number of symbols, not the value."),
                (v[a] - v[b] + 10, None),
            ],
            f"{v[a]} − {v[b]} = {v[a] - v[b]}.",
        )
    q.extra = chart("picto", names, v)
    return q


# ---------------------------------------------------------------- statistics
def listing(vals):
    return ", ".join(map(str, vals))


@fam(S, "Mean", concept="Arithmetic mean", tip="Mean = sum ÷ count.")
def s_mean(r, d, leaf):
    n = r.choice([4, 5, 6])
    m = r.randint(10, 90)
    xs = [m + r.randint(-9, 9) for _ in range(n - 1)]
    xs.append(m * n - sum(xs))
    if min(xs) < 1:
        return s_mean(r, d, leaf)
    r.shuffle(xs)
    s = sum(xs)
    return mk(
        leaf,
        d,
        f"The scores are {listing(xs)}. What is the mean score?",
        m,
        [
            (sorted(xs)[n // 2], "That is a middle value, not the mean."),
            (s, "That is the sum; divide by the count."),
            (m + 1, None),
            (m - 1, None),
        ],
        f"Sum = {s}; {s} ÷ {n} = {m}.",
    )


@fam(S, "Median", concept="Median", tip="Sort first. With an odd count the median is the middle value.")
def s_median(r, d, leaf):
    n = r.choice([5, 7])
    xs = r.sample(range(5, 99), n)
    s = sorted(xs)
    med = s[n // 2]
    return mk(
        leaf,
        d,
        f"Find the median of {listing(xs)}.",
        med,
        [
            (xs[n // 2], "That is the middle of the unsorted list; sort first."),
            (
                round(sum(xs) / n) if round(sum(xs) / n) != med else med + 1,
                "That is close to the mean, not the median.",
            ),
            (s[n // 2 + 1], None),
        ],
        f"Sorted: {listing(s)}. The middle value is {med}.",
    )


@fam(S, "Median", concept="Median of an even count", tip="With an even count, average the two middle values.")
def s_median_even(r, d, leaf):
    n = r.choice([4, 6])
    while True:
        xs = r.sample(range(5, 99), n)
        s = sorted(xs)
        if (s[n // 2 - 1] + s[n // 2]) % 2 == 0:
            break
    med = (s[n // 2 - 1] + s[n // 2]) // 2
    return mk(
        leaf,
        d,
        f"Find the median of {listing(xs)}.",
        med,
        [
            (s[n // 2], "That is only the upper middle value; average the two."),
            (s[n // 2 - 1], "That is only the lower middle value; average the two."),
            (med + 1, None),
        ],
        f"Sorted: {listing(s)}. Average the two middle values: ({s[n // 2 - 1]} + {s[n // 2]}) ÷ 2 = {med}.",
    )


@fam(S, "Mode", concept="Mode", tip="The mode is the value that appears most often.")
def s_mode(r, d, leaf):
    base = r.sample(range(5, 60), 4)
    mode = base[0]
    xs = base + [mode] * 2 + [base[1]]
    r.shuffle(xs)
    return mk(
        leaf,
        d,
        f"What is the mode of {listing(xs)}?",
        mode,
        [
            (base[1], f"{base[1]} appears only twice; {mode} appears three times."),
            (max(xs), "That is the largest value, not the most frequent."),
            (min(xs), "That is the smallest value, not the most frequent."),
        ],
        f"{mode} appears 3 times, more than any other value.",
    )


@fam(S, "Range", concept="Range", tip="Range = largest value − smallest value.")
def s_range(r, d, leaf):
    xs = r.sample(range(3, 120), r.choice([5, 6]))
    rg = max(xs) - min(xs)
    return mk(
        leaf,
        d,
        f"What is the range of {listing(xs)}?",
        rg,
        [
            (max(xs), "That is the largest value, not the range."),
            (max(xs) + min(xs), "That adds instead of subtracting."),
            (rg + 5, None),
        ],
        f"{max(xs)} − {min(xs)} = {rg}.",
    )


@fam(
    S,
    "Percentage distribution",
    concept="Percentage distribution",
    tip="Convert each count to a percent of the total, then combine percents if asked.",
)
def s_pctdist(r, d, leaf):
    n = 4
    total = r.choice([200, 400, 500, 800])
    cuts = sorted(r.sample(range(1, 20), n - 1))
    shares = [(b - a) * 5 for a, b in zip([0] + cuts, cuts + [20], strict=False)]
    names = r.sample(OFFICES, n)
    vals = [s * total // 100 for s in shares]
    i, j = r.sample(range(n), 2)
    p = shares[i] + shares[j]
    q = mk(
        leaf,
        d,
        f"What percent of all clients were served by {names[i]} and {names[j]} together?",
        p,
        [(shares[i], "That is only the first office."), (p + 5, None), (max(5, p - 5), None)],
        f"Total = {total}. ({vals[i]} + {vals[j]}) ÷ {total} × 100 = {p}%.",
        show=lambda x: f"{x}%",
    )
    q.extra = table(names, vals, "clients")
    return q


@fam(
    S,
    "Trends and patterns",
    concept="Describing a trend",
    tip="Compare each value with the one before it, then describe the overall direction.",
)
def s_trend(r, d, leaf):
    months = MONTHS[:6]
    kind = r.choice(["up", "down", "peak", "flat"])
    step = [5, 10]
    if kind == "up":
        v = [20 + i * r.choice(step) + r.randint(0, 3) for i in range(6)]
        v = sorted(v)
    elif kind == "down":
        v = sorted([20 + i * r.choice(step) + r.randint(0, 3) for i in range(6)], reverse=True)
    elif kind == "peak":
        k = r.randint(2, 3)
        v = [20 + i * 10 for i in range(k)] + [20 + k * 10 - (i + 1) * 10 for i in range(6 - k)]
        v = [x + 20 for x in v]
    else:
        v = [50, 50, 50, 50, 50, 50]
    txt = {
        "up": "It rises every month.",
        "down": "It falls every month.",
        "peak": "It rises, reaches a peak, then falls.",
        "flat": "It stays the same every month.",
    }
    others = [t for k2, t in txt.items() if k2 != kind]
    q = mk(
        leaf,
        d,
        "Which statement best describes the trend shown?",
        txt[kind],
        [(t, "This does not match the direction of the points.") for t in others],
        f"Values: {listing(v)}. {txt[kind]}",
        show=str,
    )
    q.extra = chart("line", months, v)
    return q


@fam(
    S,
    "Comparing datasets",
    concept="Comparing two datasets",
    tip="Compute the same measure (mean or range) for both sets before comparing.",
)
def s_cmp(r, d, leaf):
    while True:
        a = [r.randint(40, 95) for _ in range(5)]
        b = [r.randint(40, 95) for _ in range(5)]
        ma, mb = sum(a) / 5, sum(b) / 5
        ra, rb = max(a) - min(a), max(b) - min(b)
        prop = r.choice(["mean", "range"])
        x, y = (ma, mb) if prop == "mean" else (ra, rb)
        if x != y:
            break
    ans = "Unit A" if x > y else "Unit B"
    word = "higher mean score" if prop == "mean" else "larger range (more spread)"
    detail = f"Means: A = {ma:g}, B = {mb:g}." if prop == "mean" else f"Ranges: A = {ra}, B = {rb}."
    return mk(
        leaf,
        d,
        f"Unit A scores: {listing(a)}. Unit B scores: {listing(b)}. Which unit has the {word}?",
        ans,
        [
            ("Unit B" if ans == "Unit A" else "Unit A", "The computed value is smaller for this unit."),
            ("Both are equal", "The two values differ."),
            ("It cannot be determined", "The data are given, so it can be computed."),
        ],
        detail,
        show=str,
    )


# ---------------------------------------------------------------- applied
@fam(
    A,
    "Growth and decline",
    concept="Percent change",
    tip="Percent change = (new − old) ÷ old × 100. Always divide by the OLD value.",
)
def a_growth(r, d, leaf):
    while True:
        old = r.choice([20, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 800])
        p0 = r.choice([10, 15, 20, 25, 30, 40, 50, 60, 75])
        up = r.random() < 0.5
        delta = old * p0 // 100
        new = old + delta if up else old - delta
        if old * p0 % 100 == 0 and new > 0 and new != old and delta * 100 % new == 0 and delta * 100 // new != p0:
            break
    base_err = delta * 100 // new
    w, o = ("increase", "decrease") if up else ("decrease", "increase")
    item = r.choice(["Applications", "Complaints", "Enrollees", "Permits issued", "Walk-in clients"])
    sign = "+" if up else "−"
    return mk(
        leaf,
        d,
        f"{item} changed from {old} last year to {new} this year. What is the percent change?",
        f"{p0}% {w}",
        [
            (f"{p0}% {o}", "The direction is wrong."),
            (f"{base_err}% {w}", "That divides by the new value instead of the old value."),
            (f"{p0 + 5 if p0 + 5 != base_err else p0 + 10}% {w}", None),
        ],
        f"({new} − {old}) ÷ {old} × 100 = {sign}{delta} ÷ {old} × 100 = {sign}{p0}%.",
        show=str,
    )


@fam(
    A,
    "Year-to-year comparisons",
    concept="Year-to-year change",
    tip="Compute the change for each consecutive pair, then compare the changes.",
)
def a_yoy(r, d, leaf):
    years = [2019 + i for i in range(5)]
    v = values(r, 5, 100, 500, 10)
    ch = [v[i + 1] - v[i] for i in range(4)]
    if max(ch) <= 0:
        v = sorted(v)
        ch = [v[i + 1] - v[i] for i in range(4)]
    if ch.count(max(ch)) > 1:
        return a_yoy(r, d, leaf)
    i = ch.index(max(ch))
    ans = f"{years[i]} to {years[i + 1]}"
    q = mk(
        leaf,
        d,
        "Between which two consecutive years was the increase greatest?",
        ans,
        [(f"{years[j]} to {years[j + 1]}", "The change between these years is smaller.") for j in range(4) if j != i],
        f"Changes: {', '.join(f'{c:+d}' for c in ch)}. The largest is {max(ch)}, {ans}.",
        show=str,
    )
    q.extra = chart("bar", [str(y) for y in years], v)
    return q


@fam(
    A,
    "Ratios from datasets",
    concept="Ratio from data",
    tip="Write the two values in the order asked, then divide both by their greatest common factor.",
)
def a_ratio(r, d, leaf):
    names, v, noun, phrase = setup(r, d, 4, 20, 120, 5)
    i, j = r.sample(range(4), 2)
    g = gcd(v[i], v[j])
    ans = f"{v[i] // g}:{v[j] // g}"
    rev = f"{v[j] // g}:{v[i] // g}"
    q = mk(
        leaf,
        d,
        f"What is the ratio of {phrase} for {names[i]} to {names[j]}, in simplest form?",
        ans,
        [
            (rev, "The ratio is reversed."),
            (f"{v[i]}:{v[j]}", "This is not simplified.") if g > 1 else (f"{v[i] // g + 1}:{v[j] // g}", None),
            (f"{v[i] // g}:{v[j] // g + 1}", None),
        ],
        f"{v[i]}:{v[j]} divided by {g} = {ans}.",
        show=str,
    )
    q.extra = table(names, v, noun)
    return q


@fam(
    A,
    "Misleading interpretations",
    concept="Misleading statistics",
    tip="Ask: what is the base? A big percent of a tiny number is still tiny.",
)
def a_mislead(r, d, leaf):
    if r.random() < 0.5:
        a = r.choice([2, 3, 4, 5, 6, 8])
        b = a * r.choice([2, 3])
        pc = (b - a) * 100 // a
        what = r.choice(["Complaints", "Accidents", "Thefts", "Dropouts", "Errors"])
        return mk(
            leaf,
            d,
            f'{what} rose from {a} to {b}. A headline says "{what} soar {pc}%!" Why may this mislead?',
            "The base is very small, so a few cases make a large percentage.",
            [
                (
                    f"{pc}% is arithmetically wrong.",
                    f"{a} to {b} is exactly a {pc}% increase, so the arithmetic is correct.",
                ),
                (f"Percentages cannot describe {what.lower()}.", "Percentages can describe any counts."),
                ("The number actually fell.", f"It rose from {a} to {b}."),
            ],
            f"The percent is correct, but it comes from only {b - a} extra case{'s' if b - a > 1 else ''}.",
            show=str,
        )
    pa, pb = r.choice([(50, 20), (40, 10), (60, 30), (80, 20), (50, 10)])
    ba, bb = r.choice([(20, 400), (10, 500), (30, 600), (40, 800), (20, 300), (50, 1000)])
    return mk(
        leaf,
        d,
        f"Office A's requests rose {pa}% and Office B's rose {pb}%. Office A had {ba} requests last year and Office B had {bb}. A report says \"Office A gained more requests.\" Is that supported?",
        "No. B's smaller percent applies to a much larger base, so B gained more requests.",
        [
            (
                "Yes. A has the larger percent increase, so it gained more.",
                "A larger percent of a small base can be fewer requests.",
            ),
            ("Yes. Percent increase always shows the larger gain.", "Percent increases depend on the base."),
            ("No. Percent increases cannot be compared.", "They can, but not as a measure of the number gained."),
        ],
        f"A gained {ba * pa // 100}; B gained {bb * pb // 100}.",
        show=str,
    )


@fam(
    A,
    "Drawing conclusions from multiple data sources",
    concept="Combining two data columns",
    tip="Compute a rate (such as requests per staff) before comparing offices of different size.",
)
def a_multi(r, d, leaf):
    while True:
        names = r.sample(OFFICES, 4)
        staff = [r.choice([2, 4, 5, 8, 10]) for _ in range(4)]
        req = [s * r.randint(8, 60) for s in staff]
        rate = [q / s for q, s in zip(req, staff, strict=False)]
        if len(set(rate)) == 4:
            break
    i = rate.index(max(rate))
    ans = names[i]
    q = mk(
        leaf,
        d,
        "Which office handles the most requests per staff member?",
        ans,
        other_labels(names, ans),
        "Requests ÷ staff: "
        + ", ".join(f"{n} {x:g}" for n, x in zip(names, rate, strict=False))
        + f". {ans} is highest.",
        show=str,
    )
    q.extra = {
        "table": {
            "head": ["Office", "Staff", "Requests"],
            "rows": [[n, s, x] for n, s, x in zip(names, staff, req, strict=False)],
        }
    }
    return q
