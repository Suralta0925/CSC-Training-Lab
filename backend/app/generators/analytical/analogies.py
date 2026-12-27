"""C1: verbal analogies, built from the word tables in analogy_data.py.

Three question shapes, chosen by difficulty:
- complete the fourth word ("A : B :: C : ?") or the second word ("A : ? :: C : D");
- the same in words ("A is to B as C is to ?");
- pick the pair that has the same relationship as a given pair (difficulty 3 mostly).

Distractors come from the same table (so they are real words of the right kind) and never from a word that
is also valid, because every word appears once per table. Pair-picking distractors come from other relationships.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk

from . import analogy_data as D

C1 = "C1"
TIP = "Name the relationship between the first two words in a sentence, then apply the same sentence to the third word."


@dataclass
class Rel:
    leaf: str
    hint: str  # shown at difficulty 1 and used in explanations of wrong pairs
    yes: str  # sentence for a pair (a, b) that fits
    no: str  # sentence for a pair (a, b) that does not fit
    pairs: list = field(default_factory=list)
    chains: list | None = None  # for sequence and degree leaves
    what: str = ""  # "sequence", "scale"
    max_step: tuple = (1, 1, 1)  # per difficulty
    back: bool = False  # allow reversed pairs (later word first)


def _rev(pairs):
    return [(b, a) for a, b in pairs]


def _consecutive(chains):
    return [(c[i], c[i + 1]) for c in chains for i in range(len(c) - 1)]


SEQ_CHAINS = list(D.CHAINS.values())
SCALE_CHAINS = list(D.SCALES.values())

RELS = [
    Rel(
        "Synonym relationships",
        "synonyms",
        "'{a}' means the same as '{b}'.",
        "'{b}' does not mean the same as '{a}'.",
        D.SYNONYMS,
    ),
    Rel(
        "Antonym relationships",
        "antonyms",
        "'{a}' is the opposite of '{b}'.",
        "'{b}' is not the opposite of '{a}'.",
        D.ANTONYMS,
    ),
    Rel(
        "Part-to-whole relationships",
        "part to whole",
        "'{a}' is a part of '{b}'.",
        "'{a}' is not a part of '{b}'.",
        D.PARTS,
    ),
    Rel(
        "Whole-to-part relationships",
        "whole to part",
        "'{b}' is a part of '{a}'.",
        "'{b}' is not a part of '{a}'.",
        _rev(D.PARTS),
    ),
    Rel(
        "Object-to-function relationships",
        "object to function",
        "A '{a}' is used to {b}.",
        "A '{a}' is not used to {b}.",
        D.FUNCTIONS,
    ),
    Rel(
        "Cause-and-effect relationships",
        "cause and effect",
        "'{a}' leads to '{b}'.",
        "'{a}' does not lead to '{b}'.",
        D.CAUSES,
    ),
    Rel(
        "Tool-to-user relationships",
        "tool to user",
        "A '{b}' is the person who uses a '{a}'.",
        "A '{b}' is not the person who uses a '{a}'.",
        D.TOOL_USERS,
    ),
    Rel(
        "Category-to-example relationships",
        "category to example",
        "'{b}' is an example of '{a}'.",
        "'{b}' is not an example of '{a}'.",
        D.CATEGORIES,
    ),
    Rel(
        "Degree and intensity relationships",
        "degree of intensity",
        "'{b}' is a stronger form of '{a}'.",
        "'{b}' is not the next stronger form of '{a}'.",
        _consecutive(SCALE_CHAINS),
        SCALE_CHAINS,
        "scale",
    ),
    Rel(
        "Worker-to-workplace relationships",
        "worker to workplace",
        "A '{a}' works in the '{b}'.",
        "A '{a}' does not work in the '{b}'.",
        D.WORKPLACES,
    ),
    Rel(
        "Object-to-characteristic relationships",
        "object to characteristic",
        "'{a}' is typically '{b}'.",
        "'{a}' is not typically '{b}'.",
        D.CHARACTERISTICS,
    ),
    Rel(
        "Sequence and order relationships",
        "sequence or order",
        "'{b}' comes after '{a}' in the order.",
        "'{b}' does not come at that place after '{a}'.",
        _consecutive(SEQ_CHAINS),
        SEQ_CHAINS,
        "sequence",
        (1, 2, 3),
        True,
    ),
]
BY_LEAF = {r.leaf: r for r in RELS}
CONFUSABLE = {
    frozenset({"Degree and intensity relationships", "Sequence and order relationships"}),
    frozenset({"Degree and intensity relationships", "Synonym relationships"}),
}


def _sentence(rel: Rel, a: str, b: str) -> str:
    return rel.yes.format(a=a, b=b)


def _wrong(rel: Rel, a: str, b: str) -> str:
    return rel.no.format(a=a, b=b)


def _clean(words, banned, r, n):
    pool = [w for w in dict.fromkeys(words) if w not in banned]
    r.shuffle(pool)
    return pool[:n]


# ------------------------------------------------------------------ tables


def _stem(r, d, rel, a, b, c, dd, miss):
    first, second, third, fourth = a, b, c, dd
    show = [first, second, third, fourth]
    show[1 if miss == "b" else 3] = "?"
    if d == 1:
        return f"Complete the analogy ({rel.hint}): {show[0]} : {show[1]} :: {show[2]} : {show[3]}"
    if d == 3 or r.random() < 0.5:
        return f"{show[0]} : {show[1]} :: {show[2]} : {show[3]}"
    quoted = [x if x == "?" else f'"{x}"' for x in show]
    return f"{quoted[0]} is to {quoted[1]} as {quoted[2]} is to {quoted[3]}." + (
        " Which word completes the analogy?" if miss == "b" else ""
    )


def _table_q(r, d, k, rel):
    kind = r.choice({1: ["d", "d", "d", "b"], 2: ["d", "b"], 3: ["pair", "pair", "d", "b"]}[d])
    if kind == "pair":
        return _pair_q(r, d, k, rel)
    p1, p2 = r.sample(rel.pairs, 2)
    (a, b), (c, dd) = p1, p2
    others = [p for p in rel.pairs if p not in (p1, p2)]
    banned = {a, b, c, dd}
    bs = _clean([p[1] for p in others], banned, r, 2)
    as_ = _clean([p[0] for p in others], banned | set(bs), r, 1)
    wrongs = bs + as_
    if kind == "d":
        ref, ans = c, dd
        why = f"{_sentence(rel, a, b)} In the same way, {_sentence(rel, c, dd)}"
    else:
        ref, ans = a, b
        why = f"{_sentence(rel, c, dd)} In the same way, {_sentence(rel, a, b)}"
    if len(wrongs) < 3:
        raise GenerationError("not enough distractors")
    return mk(k, d, _stem(r, d, rel, a, b, c, dd, kind), ans, [(w, _wrong(rel, ref, w)) for w in wrongs], why, show=str)


def _pair_q(r, d, k, rel):
    p1 = r.choice(rel.pairs)
    p2 = r.choice([p for p in rel.pairs if not set(p) & set(p1)])
    others = [x for x in RELS if x is not rel and frozenset({x.leaf, rel.leaf}) not in CONFUSABLE]
    picks = r.sample(others, 2 if rel.what == "sequence" else 3)
    options = [(f"{p2[0]} : {p2[1]}", f"{_sentence(rel, *p1)} In the same way, {_sentence(rel, *p2)}")]
    wrongs = []
    for o in picks:
        x, y = r.choice(o.pairs)
        wrongs.append((f"{x} : {y}", f"This pair shows a different relationship ({o.hint}): {_sentence(o, x, y)}"))
    if rel.what == "sequence":  # a pair from a real chain that skips one place
        ch = r.choice([c for c in rel.chains if not set(c[:3]) & set(p1) and len(c) > 2])
        i = r.randrange(len(ch) - 2)
        wrongs.append(
            (f"{ch[i]} : {ch[i + 2]}", f"'{ch[i + 2]}' is two places after '{ch[i]}', not the very next one.")
        )
    return mk(
        k,
        d,
        f'Which pair of words has the same relationship as "{p1[0]} : {p1[1]}"? ({rel.hint})'
        if d == 1
        else f'Which pair of words has the same relationship as "{p1[0]} : {p1[1]}"?',
        options[0][0],
        wrongs,
        options[0][1],
        show=str,
    )


# ------------------------------------------------------------------ chains (sequence and degree)


def _near(chain, exp, excl, n, r):
    idx = [i for i in range(len(chain)) if i not in excl]
    r.shuffle(idx)
    idx.sort(key=lambda i: abs(i - exp))
    return idx[:n]


def _chain_q(r, d, k, rel):
    if d == 3 and r.random() < 0.4:
        return _pair_q(r, d, k, rel)
    step = r.randint(1, rel.max_step[d - 1])
    sign = -1 if (rel.back and d >= 2 and r.random() < 0.35) else 1
    e = step * sign
    ok = [c for c in rel.chains if len(c) > step]
    if len(ok) < 2:
        raise GenerationError("no chains")
    c1, c2 = r.sample(ok, 2)

    def start(c):
        return r.randrange(max(0, -e), len(c) - max(0, e))

    i, j = start(c1), start(c2)
    a, b, c, dd = c1[i], c1[i + e], c2[j], c2[j + e]
    miss = r.choice(["d", "b"])
    if miss == "d":
        chain, ref, exp, ans = c2, j, j + e, dd
        shown = (a, b, c, "?")
    else:
        chain, ref, exp, ans = c1, i, i + e, b
        shown = (a, "?", c, dd)
    same = _near(chain, exp, {ref, exp}, 2, r)
    foreign = [w for ch in rel.chains if ch is not c1 and ch is not c2 for w in ch]
    extra = _clean(foreign, set(), r, 3 - len(same))
    wrongs = []
    for idx in same:
        delta = idx - ref
        if delta * e < 0:
            why = f"'{chain[idx]}' moves the wrong way from '{chain[ref]}'."
        else:
            why = f"'{chain[idx]}' is {abs(delta)} place{'s' if abs(delta) != 1 else ''} from '{chain[ref]}', not {abs(e)}."
        wrongs.append((chain[idx], why))
    for w in extra:
        wrongs.append((w, f"'{w}' belongs to a different {rel.what}."))
    direction = "forward" if e > 0 else "back"
    unit = "place" if abs(e) == 1 else "places"
    if rel.what == "scale":
        move = "one step stronger" if e > 0 else "one step weaker"
    else:
        move = f"{abs(e)} {unit} {direction}"
    why = f"From '{a}' to '{b}' is {move}, so '{ans}' is the word {move} from '{chain[ref]}'."
    if d == 1:
        stem = f"Complete the analogy ({rel.hint}): {shown[0]} : {shown[1]} :: {shown[2]} : {shown[3]}"
    elif r.random() < 0.5 or d == 3:
        stem = f"{shown[0]} : {shown[1]} :: {shown[2]} : {shown[3]}"
    else:
        q = [x if x == "?" else f'"{x}"' for x in shown]
        stem = f"{q[0]} is to {q[1]} as {q[2]} is to {q[3]}." + (
            " Which word completes the analogy?" if miss == "b" else ""
        )
    return mk(k, d, stem, ans, wrongs, why, show=str)


# ------------------------------------------------------------------ registration


def _register(rel: Rel):
    gen_fn = _chain_q if rel.chains else _table_q

    def gen(r, d, k):
        return gen_fn(r, d, k, rel)

    gen.__name__ = gen.__qualname__ = "analogy_" + rel.leaf.replace(" relationships", "").lower().replace(
        "-", "_"
    ).replace(" ", "_")
    gen.__module__ = __name__
    fam(C1, rel.leaf, concept=f"Verbal analogies: {rel.hint}", tip=TIP)(gen)


for _rel in RELS:
    _register(_rel)
