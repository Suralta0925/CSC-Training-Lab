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
        return mk(k, d, f"What comes next? {_show(seq[:5])}, ?", ans, [(ans + abs(step), "Difference applied twice."), (seq[4] + 1, "Off by one."), (seq[4] - step, "The pattern went the wrong way.")], f"The common difference is {step}, so the next term is {seq[4]} + {step}.")
    n = r.randint(8, 12 + 4 * d)
    ans = a + step * (n - 1)
    return mk(k, d, f"An arithmetic sequence has first term {a} and common difference {step}. What is term number {n}?", ans, [(a + step * n, "One difference too many (the n-th term uses n − 1 differences)."), (a + step * (n - 2), "One difference too few."), (a * n + step, "Wrong formula.")], "Term n = first term + (n − 1) × difference.")


@fam(B2, "Increasing patterns", concept="Increasing patterns", tip="Find the amount added each time, then keep adding it.")
def increasing(r, d, k):
    a, step, seq = _arith(r, d, k)
    ans = f"{seq[5]}, {seq[6]}"
    return mk(k, d, f"Complete the increasing pattern with the next two numbers: {_show(seq[:5])}, ?, ?", ans, [(f"{seq[5]}, {seq[6] + step}", "The second number skips a term."), (f"{seq[5] + step}, {seq[6] + step}", "Both numbers skip a term."), (f"{seq[4] + 1}, {seq[5] + 1}", "Added 1 instead of the common difference.")], f"Each number is {step} more than the one before.", show=str)


@fam(B2, "Decreasing patterns", concept="Decreasing patterns", tip="Find the amount taken away each time, then keep subtracting it.")
def decreasing(r, d, k):
    a, step, seq = _arith(r, d, k)
    ans = seq[5]
    return mk(k, d, f"What comes next? {_show(seq[:5])}, ?", ans, [(ans + abs(step), "Difference applied twice."), (seq[4] + 1, "Off by one."), (seq[4] - step, "The pattern went the wrong way.")], f"The common difference is {step}, so the next term is {seq[4]} − {abs(step)}.")


@fam(B2, "Missing-number problems", concept="Missing numbers", tip="Use the common difference to find the term in the gap.")
def missing(r, d, k):
    a, step, seq = _arith(r, d, k)
    i = r.randint(2, 4); ans = seq[i]; shown = seq[:i] + ["?"] + seq[i + 1:6]
    return mk(k, d, f"Find the missing number: {_show(shown)}", ans, [(ans + step, "One term too far."), (ans - step, "One term too early."), (ans + 1, "Off by one.")], f"The common difference is {step}.")


@fam(B2, "Difference patterns", concept="Difference patterns", tip="Subtract each term from the next one to see the pattern.")
def difference_q(r, d, k):
    a, step, seq = _arith(r, d, k)
    if r.random() < 0.5:
        return mk(k, d, f"What is the common difference of {_show(seq[:5])}?", step, [(-step, "The sign is reversed."), (seq[1] + seq[0], "The first two terms were added."), (step + 1, "Off by one.")], "Subtract any term from the one after it.")
    return mk(k, d, f"The numbers in a pattern differ by {step} each time. The third number is {seq[2]}. What is the first number?", a, [(seq[2] + 2 * step, "The difference was added instead of subtracted."), (seq[2] - step, "Only one step back."), (seq[2] - 3 * step, "Three steps back.")], "Go back two differences from the third number.")


@fam(B2, "Geometric sequences", concept="Geometric sequences", tip="Divide a term by the one before it to find the ratio.")
def geometric(r, d, k):
    ratio = r.choice([2, 3, 4, 5] if d > 1 else [2, 3]); a = r.randint(1, 5)
    seq = [a * ratio ** i for i in range(8)]
    kind = r.random()
    if kind < 0.4:
        ans = seq[4]
        return mk(k, d, f"What comes next? {_show(seq[:4])}, ?", ans, [(seq[3] + ratio, "The ratio was added."), (seq[3] * (ratio + 1), "Wrong ratio."), (seq[3] + (seq[3] - seq[2]), "The last difference was repeated.")], f"Each term is multiplied by {ratio}.")
    if kind < 0.7:
        return mk(k, d, f"What is the common ratio of {_show(seq[:4])}?", ratio, [(seq[1] - seq[0], "This is the difference, not the ratio."), (ratio + 1, "Off by one."), (seq[1] + seq[0], "The first two terms were added.")], "Divide a term by the one before it.")
    n = r.randint(5, 7)
    return mk(k, d, f"A geometric sequence starts at {a} with common ratio {ratio}. What is term number {n}?", a * ratio ** (n - 1), [(a * ratio ** n, "One ratio too many."), (a * ratio * (n - 1), "Multiplied by n − 1 instead of using powers."), (a + ratio * (n - 1), "Treated as an arithmetic sequence.")], "Term n = first term × ratio^(n − 1).")


@fam(B2, "Multiplication and division patterns", concept="Multiplication and division patterns", tip="Check whether each number is the last one times or divided by a fixed number.")
def mult_div(r, d, k):
    ratio = r.choice([2, 3, 4, 5] if d > 1 else [2, 3]); a = r.randint(1, 5)
    seq = [a * ratio ** i for i in range(7)]
    if r.random() < 0.5:
        down = seq[::-1][:5]
        return mk(k, d, f"Each number is the previous one divided by the same amount. What comes next? {_show(down)}, ?", seq[1], [(down[-1] - ratio, "Subtracted instead of dividing."), (down[-1] // ratio ** 2 if down[-1] % ratio ** 2 == 0 else down[-1] + 1, "Divided twice."), (seq[0] * ratio, "Went the wrong way.")], f"Each number is divided by {ratio}.")
    i = r.randint(2, 4); shown = seq[:i] + ["?"] + seq[i + 1:6]
    return mk(k, d, f"Each number is the previous one times the same amount. Find the missing number: {_show(shown)}", seq[i], [(seq[i - 1] + ratio, "The ratio was added."), (seq[i] * ratio, "One term too far."), (seq[i - 1] * (ratio + 1), "Wrong ratio.")], f"Each number is multiplied by {ratio}.")


@fam(B2, "Second-difference patterns", "Square and cube number patterns", concept="Second differences", tip="If the differences themselves change evenly, look at the second difference.")
def quadratic(r, d, k):
    if k.endswith("Square and cube number patterns"):
        cube = r.random() < 0.4; s = r.randint(1, 3 + 4 * d)
        seq = [(s + i) ** (3 if cube else 2) for i in range(5)]
        return mk(k, d, f"What comes next? {_show(seq)}, ?", (s + 5) ** (3 if cube else 2), [((s + 5) ** (3 if cube else 2) - 1, "Off by one."), (seq[-1] + (seq[-1] - seq[-2]), "The last difference was repeated."), ((s + 4) * (3 if cube else 2) + seq[-1], "Wrong rule.")], f"These are {'cubes' if cube else 'squares'} of {s}, {s + 1}, ...")
    a, step, inc = r.randint(1, 10), r.randint(1, 5), r.randint(1, 3)
    seq = [a]
    diffs = [step + inc * i for i in range(6)]
    for x in diffs:
        seq.append(seq[-1] + x)
    return mk(k, d, f"What comes next? {_show(seq[:5])}, ?", seq[5], [(seq[4] + diffs[3], "The last difference was repeated."), (seq[4] + diffs[4] + inc, "Increased twice."), (seq[4] + step, "The first difference was reused.")], f"The differences are {_show(diffs[:4])}; each rises by {inc}.")


@fam(B2, "Fibonacci-type sequences", "Combined operations", "Alternating sequences", concept="Recursive and alternating patterns", tip="Test whether each term depends on earlier terms or alternates rules.")
def recursive(r, d, k):
    if k.endswith("Alternating sequences"):
        a, b, sa, sb = r.randint(1, 9), r.randint(20, 40), r.randint(2, 5), r.randint(1, 4)
        seq = [a, b, a + sa, b - sb, a + 2 * sa, b - 2 * sb]
        ans = a + 3 * sa
        return mk(k, d, f"What comes next? {_show(seq)}, ?", ans, [(b - 3 * sb, "This belongs to the other interleaved pattern."), (seq[-1] + sa, "The wrong sequence was continued."), (ans + sa, "Skipped ahead.")], "Two sequences are interleaved; continue the one that is next in turn.")
    if k.endswith("Combined operations"):
        a, m, c = r.randint(1, 5), r.randint(2, 3), r.randint(1, 4)
        seq = [a]
        for _ in range(5):
            seq.append(seq[-1] * m + c)
        return mk(k, d, f"Each term is the previous term × {m} + {c}. What is the 6th term if the first is {a}?", seq[5], [(seq[4], "That is the 5th term."), (seq[5] + c, "Added {c} twice."), (seq[4] * m, "The addition was skipped.")], "Apply the rule repeatedly.")
    a, b = r.randint(1, 4), r.randint(1, 6)
    seq = [a, b]
    while len(seq) < 8:
        seq.append(seq[-1] + seq[-2])
    return mk(k, d, f"Each term is the sum of the two before it: {_show(seq[:6])}, ?", seq[6], [(seq[5] * 2, "Doubled the last term."), (seq[5] + seq[3], "Skipped a term."), (seq[5] + 1, "Off by one.")], f"{seq[4]} + {seq[5]} = {seq[6]}.")
