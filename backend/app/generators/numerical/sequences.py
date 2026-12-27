"""B2: number sequences and patterns."""

from .helpers import fam, fmt, mk

B2 = "B2"


def _show(seq):
    return ", ".join(fmt(x) for x in seq)


def _arith(r, d, k):
    a, step = r.randint(2, 30 * d), r.randint(2, 4 + 3 * d) * (-1 if k.endswith("Decreasing patterns") else 1)
    if step < 0:
        a += abs(step) * 12
    return a, step, [a + step * i for i in range(9)]


@fam(B2, "Arithmetic sequences", concept="Arithmetic sequences", tip="Find the common difference, then apply it.")
def arithmetic_seq(r, d, k):
    a, step, seq = _arith(r, d, k)
    if r.random() < 0.6:
        ans = seq[5]
        return mk(
            k,
            d,
            f"What comes next? {_show(seq[:5])}, ?",
            ans,
            [
                (ans + abs(step), "Difference applied twice."),
                (seq[4] + 1, "Off by one."),
                (seq[4] - step, "The pattern went the wrong way."),
            ],
            f"The common difference is {step}, so the next term is {seq[4]} + {step}.",
        )
    n = r.randint(8, 12 + 4 * d)
    ans = a + step * (n - 1)
    return mk(
        k,
        d,
        f"An arithmetic sequence has first term {a} and common difference {step}. What is term number {n}?",
        ans,
        [
            (a + step * n, "One difference too many (the n-th term uses n − 1 differences)."),
            (a + step * (n - 2), "One difference too few."),
            (a * n + step, "Wrong formula."),
        ],
        "Term n = first term + (n − 1) × difference.",
    )


@fam(
    B2,
    "Increasing patterns",
    concept="Increasing patterns",
    tip="Find the amount added each time, then keep adding it.",
)
def increasing(r, d, k):
    a, step, seq = _arith(r, d, k)
    ans = f"{seq[5]}, {seq[6]}"
    return mk(
        k,
        d,
        f"Complete the increasing pattern with the next two numbers: {_show(seq[:5])}, ?, ?",
        ans,
        [
            (f"{seq[5]}, {seq[6] + step}", "The second number skips a term."),
            (f"{seq[5] + step}, {seq[6] + step}", "Both numbers skip a term."),
            (f"{seq[4] + 1}, {seq[5] + 1}", "Added 1 instead of the common difference."),
        ],
        f"Each number is {step} more than the one before.",
        show=str,
    )


@fam(
    B2,
    "Decreasing patterns",
    concept="Decreasing patterns",
    tip="Find the amount taken away each time, then keep subtracting it.",
)
def decreasing(r, d, k):
    a, step, seq = _arith(r, d, k)
    ans = seq[5]
    return mk(
        k,
        d,
        f"What comes next? {_show(seq[:5])}, ?",
        ans,
        [
            (ans + abs(step), "Difference applied twice."),
            (seq[4] + 1, "Off by one."),
            (seq[4] - step, "The pattern went the wrong way."),
        ],
        f"The common difference is {step}, so the next term is {seq[4]} − {abs(step)}.",
    )


@fam(
    B2,
    "Missing-number problems",
    concept="Missing numbers",
    tip="Use the common difference to find the term in the gap.",
)
def missing(r, d, k):
    a, step, seq = _arith(r, d, k)
    i = r.randint(2, 4)
    ans = seq[i]
    shown = seq[:i] + ["?"] + seq[i + 1 : 6]
    return mk(
        k,
        d,
        f"Find the missing number: {_show(shown)}",
        ans,
        [(ans + step, "One term too far."), (ans - step, "One term too early."), (ans + 1, "Off by one.")],
        f"The common difference is {step}.",
    )


@fam(
    B2,
    "Difference patterns",
    concept="Difference patterns",
    tip="Subtract each term from the next one to see the pattern.",
)
def difference_q(r, d, k):
    a, step, seq = _arith(r, d, k)
    if r.random() < 0.5:
        return mk(
            k,
            d,
            f"What is the common difference of {_show(seq[:5])}?",
            step,
            [
                (-step, "The sign is reversed."),
                (seq[1] + seq[0], "The first two terms were added."),
                (step + 1, "Off by one."),
            ],
            "Subtract any term from the one after it.",
        )
    return mk(
        k,
        d,
        f"The numbers in a pattern differ by {step} each time. The third number is {seq[2]}. What is the first number?",
        a,
        [
            (seq[2] + 2 * step, "The difference was added instead of subtracted."),
            (seq[2] - step, "Only one step back."),
            (seq[2] - 3 * step, "Three steps back."),
        ],
        "Go back two differences from the third number.",
    )


@fam(
    B2,
    "Geometric sequences",
    concept="Geometric sequences",
    tip="Divide a term by the one before it to find the ratio.",
)
def geometric(r, d, k):
    ratio = r.choice([2, 3, 4, 5] if d > 1 else [2, 3])
    a = r.randint(1, 5)
    seq = [a * ratio**i for i in range(8)]
    kind = r.random()
    if kind < 0.4:
        ans = seq[4]
        return mk(
            k,
            d,
            f"What comes next? {_show(seq[:4])}, ?",
            ans,
            [
                (seq[3] + ratio, "The ratio was added."),
                (seq[3] * (ratio + 1), "Wrong ratio."),
                (seq[3] + (seq[3] - seq[2]), "The last difference was repeated."),
            ],
            f"Each term is multiplied by {ratio}.",
        )
    if kind < 0.7:
        return mk(
            k,
            d,
            f"What is the common ratio of {_show(seq[:4])}?",
            ratio,
            [
                (seq[1] - seq[0], "This is the difference, not the ratio."),
                (ratio + 1, "Off by one."),
                (seq[1] + seq[0], "The first two terms were added."),
            ],
            "Divide a term by the one before it.",
        )
    n = r.randint(5, 7)
    return mk(
        k,
        d,
        f"A geometric sequence starts at {a} with common ratio {ratio}. What is term number {n}?",
        a * ratio ** (n - 1),
        [
            (a * ratio**n, "One ratio too many."),
            (a * ratio * (n - 1), "Multiplied by n − 1 instead of using powers."),
            (a + ratio * (n - 1), "Treated as an arithmetic sequence."),
        ],
        "Term n = first term × ratio^(n − 1).",
    )


@fam(
    B2,
    "Multiplication and division patterns",
    concept="Multiplication and division patterns",
    tip="Check whether each number is the last one times or divided by a fixed number.",
)
def mult_div(r, d, k):
    ratio = r.choice([2, 3, 4, 5] if d > 1 else [2, 3])
    a = r.randint(1, 5)
    seq = [a * ratio**i for i in range(7)]
    if r.random() < 0.5:
        down = seq[::-1][:5]
        return mk(
            k,
            d,
            f"Each number is the previous one divided by the same amount. What comes next? {_show(down)}, ?",
            seq[1],
            [
                (down[-1] - ratio, "Subtracted instead of dividing."),
                (down[-1] // ratio**2 if down[-1] % ratio**2 == 0 else down[-1] + 1, "Divided twice."),
                (seq[0] * ratio, "Went the wrong way."),
            ],
            f"Each number is divided by {ratio}.",
        )
    i = r.randint(2, 4)
    shown = seq[:i] + ["?"] + seq[i + 1 : 6]
    return mk(
        k,
        d,
        f"Each number is the previous one times the same amount. Find the missing number: {_show(shown)}",
        seq[i],
        [
            (seq[i - 1] + ratio, "The ratio was added."),
            (seq[i] * ratio, "One term too far."),
            (seq[i - 1] * (ratio + 1), "Wrong ratio."),
        ],
        f"Each number is multiplied by {ratio}.",
    )


@fam(
    B2,
    "Second-difference patterns",
    "Square and cube number patterns",
    concept="Second differences",
    tip="If the differences themselves change evenly, look at the second difference.",
)
def quadratic(r, d, k):
    if k.endswith("Square and cube number patterns"):
        return _powers_seq(r, d, k)
    a, step, inc = r.randint(1, 10), r.randint(1, 5), r.randint(1, 3)
    seq = [a]
    diffs = [step + inc * i for i in range(6)]
    for x in diffs:
        seq.append(seq[-1] + x)
    return mk(
        k,
        d,
        f"What comes next? {_show(seq[:5])}, ?",
        seq[5],
        [
            (seq[4] + diffs[3], "The last difference was repeated."),
            (seq[4] + diffs[4] + inc, "Increased twice."),
            (seq[4] + step, "The first difference was reused."),
        ],
        f"The differences are {_show(diffs[:4])}; each rises by {inc}.",
    )


@fam(
    B2,
    "Fibonacci-type sequences",
    "Combined operations",
    "Alternating sequences",
    concept="Recursive and alternating patterns",
    tip="Test whether each term depends on earlier terms or alternates rules.",
)
def recursive(r, d, k):
    if k.endswith("Alternating sequences"):
        a, b, sa, sb = r.randint(1, 9), r.randint(20, 40), r.randint(2, 5), r.randint(1, 4)
        seq = [a, b, a + sa, b - sb, a + 2 * sa, b - 2 * sb]
        ans = a + 3 * sa
        return mk(
            k,
            d,
            f"What comes next? {_show(seq)}, ?",
            ans,
            [
                (b - 3 * sb, "This belongs to the other interleaved pattern."),
                (seq[-1] + sa, "The wrong sequence was continued."),
                (ans + sa, "Skipped ahead."),
            ],
            "Two sequences are interleaved; continue the one that is next in turn.",
        )
    if k.endswith("Combined operations"):
        return _combined(r, d, k)
    return _fib(r, d, k)


def _powers_seq(r, d, k):
    kind = r.choice(
        {
            1: ["sq", "sq", "cube"],
            2: ["sq", "cube", "missing", "offset"],
            3: ["offset", "nth", "missing", "cube", "cube_off"],
        }[d]
    )
    s0 = r.randint(1, 3 + 4 * d)
    e = 3 if kind in ("cube", "cube_off") else 2
    word = "cubes" if e == 3 else "squares"
    if kind in ("sq", "cube"):
        seq = [(s0 + i) ** e for i in range(5)]
        ans = (s0 + 5) ** e
        return mk(
            k,
            d,
            f"What comes next? {_show(seq)}, ?",
            ans,
            [
                (ans - 1, "Off by one."),
                (seq[-1] + (seq[-1] - seq[-2]), "The last difference was repeated."),
                ((s0 + 6) ** e, "One term too far."),
            ],
            f"These are {word} of {s0}, {s0 + 1}, ... so the next is {s0 + 5}^{e} = {ans}.",
        )
    if kind == "missing":
        i = r.randint(1, 3)
        seq = [(s0 + j) ** 2 for j in range(5)]
        shown = seq[:i] + ["?"] + seq[i + 1 :]
        ans = seq[i]
        return mk(
            k,
            d,
            f"Find the missing number: {_show(shown)}",
            ans,
            [
                ((s0 + i + 1) ** 2, "One square too far."),
                ((s0 + i - 1) ** 2, "One square too early."),
                (ans + 1, "Off by one."),
            ],
            f"The numbers are squares of {s0}, {s0 + 1}, ...; the gap is {s0 + i}^2.",
        )
    c = r.randint(1, 9) * r.choice([1, -1])
    sign = "+" if c > 0 else "−"
    if kind == "offset":
        seq = [(s0 + i) ** 2 + c for i in range(5)]
        ans = (s0 + 5) ** 2 + c
        return mk(
            k,
            d,
            f"What comes next? {_show(seq)}, ?",
            ans,
            [
                ((s0 + 5) ** 2, f"The {abs(c)} was left out."),
                (seq[-1] + (seq[-1] - seq[-2]), "The last difference was repeated."),
                ((s0 + 5) ** 2 - c, "The sign of the adjustment was reversed."),
            ],
            f"Each term is a square {sign} {abs(c)}: {s0 + 5}^2 {sign} {abs(c)} = {ans}.",
        )
    if kind == "cube_off":
        seq = [(s0 + i) ** 3 + c for i in range(4)]
        ans = (s0 + 4) ** 3 + c
        return mk(
            k,
            d,
            f"What comes next? {_show(seq)}, ?",
            ans,
            [
                ((s0 + 4) ** 3, f"The {abs(c)} was left out."),
                ((s0 + 4) ** 3 - c, "The sign of the adjustment was reversed."),
                ((s0 + 5) ** 3 + c, "One term too far."),
            ],
            f"Each term is a cube {sign} {abs(c)}: {s0 + 4}^3 {sign} {abs(c)} = {ans}.",
        )
    n = r.randint(6, 12)
    return mk(
        k,
        d,
        f"The nth term of a sequence is n² {sign} {abs(c)}. What is the {n}th term?",
        n * n + c,
        [
            (n * n, f"The {abs(c)} was left out."),
            (n * 2 + c, "n² was read as 2n."),
            (n * n - c, "The sign of the adjustment was reversed."),
        ],
        f"{n}² {sign} {abs(c)} = {n * n + c}.",
    )


def _combined(r, d, k):
    kind = r.choice({1: ["nth", "nth", "next"], 2: ["nth", "next", "rule"], 3: ["rule", "back", "nth", "rule"]}[d])
    m, c = r.randint(2, 3 if d < 3 else 4), r.randint(1, 4 + 2 * d)
    op = r.choice(["+", "−"]) if d > 1 else "+"
    cc = c if op == "+" else -c
    lo = 1 if op == "+" else c // (m - 1) + 1  # keeps every term positive and increasing
    a = r.randint(lo, lo + 3 + d)
    seq = [a]
    for _ in range(8):
        seq.append(seq[-1] * m + cc)
    if kind == "next":
        return mk(
            k,
            d,
            f"Each term is found by the same two steps. What comes next? {_show(seq[:4])}, ?",
            seq[4],
            [
                (seq[3] * m, "Only the multiplication was applied."),
                (seq[3] + (seq[3] - seq[2]), "The last difference was repeated."),
                (seq[3] * m - cc, "The adjustment had the wrong sign."),
            ],
            f"Each term is the previous × {m} {op} {c}: {seq[3]} × {m} {op} {c} = {seq[4]}.",
        )
    if kind == "nth":
        n = r.randint(4, 4 + d)
        return mk(
            k,
            d,
            f"Each term is the previous term × {m} {op} {c}. What is term number {n} if the first is {a}?",
            seq[n - 1],
            [
                (seq[n - 2], f"That is term {n - 1}."),
                (seq[n], f"That is term {n + 1}."),
                (seq[n - 2] * m, "The addition was skipped in the last step."),
            ],
            "Apply the rule repeatedly: " + ", ".join(fmt(x) for x in seq[:n]) + ".",
        )
    if kind == "back":
        t = seq[3]
        return mk(
            k,
            d,
            f"Each term is the previous term × {m} {op} {c}. The 4th term is {t}. What is the 3rd term?",
            seq[2],
            [
                ((t - cc) * m, "The steps were undone in the wrong order."),
                (t * m + cc, "The rule was applied again instead of reversed."),
                (t // m - cc if t % m == 0 else t - cc, "The inverse of only one step was applied."),
            ],
            f"Undo the steps in reverse: ({t} {'−' if cc > 0 else '+'} {c}) ÷ {m} = {seq[2]}.",
        )
    wrong_m = m + 1
    ans = f"× {m} {op} {c}"
    return mk(
        k,
        d,
        f"Which rule produces each term from the one before it? {_show(seq[:4])}, ...",
        ans,
        [
            (f"× {wrong_m} {op} {c}", "The multiplier does not fit."),
            (f"× {m} {'−' if op == '+' else '+'} {c}", "The sign of the second step is reversed."),
            (f"+ {seq[1] - seq[0]}", "A constant difference does not fit; the gaps grow."),
        ],
        f"{seq[0]} × {m} {op} {c} = {seq[1]}, and {seq[1]} × {m} {op} {c} = {seq[2]}.",
        show=str,
    )


def _fib(r, d, k):
    kind = r.choice(
        {1: ["next", "next", "missing"], 2: ["next", "missing", "nth"], 3: ["tribo", "nth", "missing", "back"]}[d]
    )
    hi = 4 + 4 * d
    a, b = r.randint(1, hi), r.randint(1, hi)
    if kind == "tribo":
        c0 = r.randint(1, 5)
        seq = [a, b, c0]
        while len(seq) < 9:
            seq.append(seq[-1] + seq[-2] + seq[-3])
        return mk(
            k,
            d,
            f"Each term is the sum of the three terms before it. What comes next? {_show(seq[:6])}, ?",
            seq[6],
            [
                (seq[5] + seq[4], "Only two terms were added."),
                (seq[5] * 2, "The last term was doubled."),
                (seq[6] + 1, "Off by one."),
            ],
            f"{seq[3]} + {seq[4]} + {seq[5]} = {seq[6]}.",
        )
    seq = [a, b]
    while len(seq) < 10:
        seq.append(seq[-1] + seq[-2])
    if kind == "next":
        return mk(
            k,
            d,
            f"Each term is the sum of the two before it: {_show(seq[:6])}, ?",
            seq[6],
            [(seq[5] * 2, "Doubled the last term."), (seq[5] + seq[3], "Skipped a term."), (seq[5] + 1, "Off by one.")],
            f"{seq[4]} + {seq[5]} = {seq[6]}.",
        )
    if kind == "missing":
        i = r.randint(2, 4)
        shown = seq[:i] + ["?"] + seq[i + 1 : 7]
        return mk(
            k,
            d,
            f"Each term is the sum of the two before it. Find the missing number: {_show(shown)}",
            seq[i],
            [
                (seq[i] + 1, "Off by one."),
                (seq[i - 1] * 2, "The previous term was doubled."),
                (seq[i + 1] - seq[i - 2], "The wrong two terms were subtracted."),
            ],
            f"{seq[i - 2]} + {seq[i - 1]} = {seq[i]}.",
        )
    if kind == "nth":
        n = r.randint(7, 8)
        return mk(
            k,
            d,
            f"A sequence starts {a}, {b} and each later term is the sum of the two before it. What is term number {n}?",
            seq[n - 1],
            [
                (seq[n - 2], f"That is term {n - 1}."),
                (seq[n], f"That is term {n + 1}."),
                (seq[n - 1] + 1, "Off by one."),
            ],
            "Terms: " + _show(seq[:n]) + ".",
        )
    return mk(
        k,
        d,
        f"Each term is the sum of the two before it. The 5th and 6th terms are {seq[4]} and {seq[5]}. What is the 4th term?",
        seq[3],
        [
            (seq[4], "That is the 5th term, already given."),
            (seq[4] - 1, "Off by one."),
            (seq[3] + seq[2], "That gives the 5th term."),
        ],
        f"{seq[5]} − {seq[4]} = {seq[3]}.",
    )
