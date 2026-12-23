"""B2: number sequences and patterns."""
from .helpers import fam, fmt, mk

B2 = "B2"


def _show(seq):
    return ", ".join(fmt(x) for x in seq)


@fam(B2, "Arithmetic sequences", "Increasing patterns", "Decreasing patterns", "Missing-number problems", "Difference patterns",
     concept="Arithmetic sequences", tip="Find the common difference, then apply it.")
def arithmetic(r, d, k):
    a, step = r.randint(2, 30 * d), r.randint(2, 4 + 3 * d) * (-1 if k.endswith("Decreasing patterns") else 1)
    if step < 0:
        a += abs(step) * 8
    seq = [a + step * i for i in range(7)]
    if k.endswith("Missing-number problems"):
        i = r.randint(2, 4); ans = seq[i]; shown = seq[:i] + ["?"] + seq[i + 1:6]
        return mk(k, d, f"Find the missing number: {_show(shown)}", ans, [(ans + step, "One term too far."), (ans - step, "One term too early."), (ans + 1, "Off by one.")], f"The common difference is {step}.")
    ans = seq[5]
    return mk(k, d, f"What comes next? {_show(seq[:5])}, ?", ans, [(ans + abs(step), "Difference applied twice."), (seq[4] + 1, "Off by one."), (seq[4] - step, "The pattern went the wrong way.")], f"The common difference is {step}, so the next term is {seq[4]} {'+' if step > 0 else '−'} {abs(step)}.")


@fam(B2, "Geometric sequences", "Multiplication and division patterns", concept="Geometric sequences", tip="Divide a term by the one before it to find the ratio.")
def geometric(r, d, k):
    ratio = r.choice([2, 3, 4, 5] if d > 1 else [2, 3]); a = r.randint(1, 5)
    seq = [a * ratio ** i for i in range(6)]
    ans = seq[4]
    return mk(k, d, f"What comes next? {_show(seq[:4])}, ?", ans, [(seq[3] + ratio, "The ratio was added."), (seq[3] * (ratio + 1), "Wrong ratio."), (seq[3] + (seq[3] - seq[2]), "The last difference was repeated.")], f"Each term is multiplied by {ratio}.")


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
