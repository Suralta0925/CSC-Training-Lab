"""C3 number and symbol patterns and odd-one-out problems. The rule is applied to build the sequence and again to check options."""

from math import isqrt
from typing import Any

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk

N = OTHER = "C3"
SYMS = "▲●■◆★"


def seq_arith(r, d):
    a, k = r.randint(2, 30), r.randint(2, 12)
    return [a + k * i for i in range(6)], f"adds {k} each time"


def seq_geom(r, d):
    a, k = r.randint(1, 5), r.choice([2, 3, 4])
    return [a * k**i for i in range(6)], f"is multiplied by {k} each time"


def seq_squares(r, d):
    s = r.randint(1, 6)
    return [(s + i) ** 2 for i in range(6)], "is the square of consecutive integers"


def seq_growing(r, d):
    a, k = r.randint(1, 20), r.randint(1, 4)
    out = [a]
    for i in range(1, 6):
        out.append(out[-1] + k * i)
    return out, f"increases by {k}, then {2 * k}, then {3 * k}, and so on"


def seq_fib(r, d):
    a, b = r.randint(1, 6), r.randint(1, 6)
    out = [a, b]
    for _ in range(4):
        out.append(out[-1] + out[-2])
    return out, "each term is the sum of the two terms before it"


def seq_alt(r, d):
    a, k, b, m = r.randint(2, 20), r.randint(2, 7), r.randint(30, 60), r.randint(2, 7)
    out = []
    for i in range(3):
        out += [a + k * i, b - m * i]
    return out, f"two interleaved patterns: one adds {k}, the other subtracts {m}"


GENS = [seq_arith, seq_geom, seq_squares, seq_growing, seq_fib, seq_alt]


@fam(
    N,
    "Number and symbol patterns",
    concept="Number patterns",
    tip="Find the rule from the differences or ratios between neighbours, then apply it once more.",
)
def n_next(r, d, leaf):
    g = r.choice(GENS[:3] if d == 1 else GENS[:5] if d == 2 else GENS)
    seq, rule = g(r, d)
    shown, ans = seq[:5], seq[5]
    wr: list[tuple[Any, str | None]] = [(ans + k, None) for k in (-2, 2, shown[-1] - shown[-2], 5) if ans + k != ans]
    wr = [(shown[-1] + (shown[-1] - shown[-2]), "That repeats the last difference, but the rule is different.")] + wr
    return mk(
        leaf,
        d,
        f"What number comes next? {', '.join(map(str, shown))}, ?",
        ans,
        wr,
        f"The sequence {rule}, so the next term is {ans}.",
    )


@fam(
    N,
    "Number and symbol patterns",
    concept="Missing term",
    tip="Use the terms on both sides of the gap to find the rule.",
)
def n_missing(r, d, leaf):
    g = r.choice(GENS[:3] if d == 1 else GENS[:5])
    seq, rule = g(r, d)
    i = r.randint(1, 4)
    shown = [str(x) if j != i else "?" for j, x in enumerate(seq)]
    ans = seq[i]
    return mk(
        leaf,
        d,
        f"Find the missing term: {', '.join(shown)}",
        ans,
        [(ans + k, None) for k in (-1, 1, 3, -3)],
        f"The sequence {rule}, so the missing term is {ans}.",
    )


@fam(
    N,
    "Number and symbol patterns",
    concept="Symbol pattern",
    tip="Write the repeating block, then count how far the position is into the block.",
)
def n_symbol(r, d, leaf):
    size = r.choice([3, 4]) if d < 3 else r.choice([4, 5])
    block = r.sample(SYMS, size)
    shown = block * 2 + block[: r.randint(1, size - 1)]
    nxt = block[len(shown) % size]
    pos = r.randint(15, 40)
    if d == 1:
        stem, ans, why = (
            f"What symbol comes next? {' '.join(shown)} ?",
            nxt,
            f"The block {' '.join(block)} repeats, so the next symbol is {nxt}.",
        )
    else:
        stem = f"The pattern {' '.join(block)} repeats forever. Which symbol is in position {pos}?"
        ans = block[(pos - 1) % size]
        why = f"The block has {size} symbols. {pos} = {(pos - 1) // size} full blocks and position {(pos - 1) % size + 1} in the block, which is {ans}."
    others = [x for x in block if x != ans]
    return mk(
        leaf,
        d,
        stem,
        ans,
        [(o, "This symbol is in a different place in the repeating block.") for o in others[:3]]
        + [(x, "This symbol is not in the pattern.") for x in SYMS if x not in block][:2],
        why,
        show=str,
    )


# ------------------------------------------------------------------ odd one out
def pick_diff(r, same_pool, diff_pool):
    return r.sample(same_pool, 3), r.choice(diff_pool)


@fam(
    OTHER,
    "Odd-one-out problems",
    concept="Odd one out (numbers)",
    tip="Test each number against a property (even, prime, square, multiple) and see which one breaks it.",
)
def o_numbers(r, d, leaf):
    kinds = {
        "even": (lambda n: n % 2 == 0, "even numbers", "odd"),
        "odd": (lambda n: n % 2 == 1, "odd numbers", "even"),
        "prime": (lambda n: n > 1 and all(n % k for k in range(2, isqrt(n) + 1)), "prime numbers", "not prime"),
        "square": (lambda n: isqrt(n) ** 2 == n, "perfect squares", "not a perfect square"),
    }
    k = r.choice(list(kinds) if d > 1 else ["even", "odd"])
    fn, plural, neg = kinds[k]
    rng_ = range(2, 60)
    same = [n for n in rng_ if fn(n)]
    diff = [n for n in rng_ if not fn(n)]
    if len(same) < 3 or not diff:
        raise GenerationError("odd")
    a = r.sample(same, 3)
    b = r.choice(diff)
    return mk(
        leaf,
        d,
        f"Which number does not belong with the others? ({', '.join(map(str, sorted(a + [b], key=lambda _: r.random())))})",
        b,
        [(x, f"{x} is among the {plural} like the others.") for x in a],
        f"Three of the numbers are {plural}; {b} is {neg}.",
    )


WORDS = {
    "fruits": ["mango", "banana", "papaya", "pineapple", "guava", "durian", "lanzones"],
    "vegetables": ["eggplant", "squash", "okra", "cabbage", "carrot", "ampalaya"],
    "birds": ["eagle", "sparrow", "maya", "parrot", "owl", "kingfisher"],
    "tools": ["hammer", "saw", "wrench", "pliers", "chisel", "drill"],
    "offices": ["clerk", "cashier", "auditor", "registrar", "secretary", "accountant"],
    "shapes": ["circle", "triangle", "square", "pentagon", "hexagon", "rectangle"],
    "colors": ["red", "blue", "green", "yellow", "violet", "orange"],
}


@fam(
    OTHER,
    "Odd-one-out problems",
    concept="Odd one out (categories)",
    tip="Name the group the three words share, then find the word outside it.",
)
def o_words(r, d, leaf):
    g, h = r.sample(list(WORDS), 2)
    a = r.sample(WORDS[g], 3)
    b = r.choice(WORDS[h])
    items = a + [b]
    r.shuffle(items)
    return mk(
        leaf,
        d,
        f"Which word does not belong with the others? ({', '.join(items)})",
        b,
        [(x, f"{x} belongs to the group of {g} like the others.") for x in a],
        f"{', '.join(a)} are {g}; {b} is in the group of {h}.",
        show=str,
    )
