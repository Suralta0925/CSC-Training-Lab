"""C5: inference and deduction.

Every key is computed, never typed in:
- deductive and syllogistic items enumerate the possible worlds consistent with the premises;
- conditional items are checked with truth tables over three atoms;
- ordering and assignment puzzles are solved by brute force;
- evidence items compute rates, totals and orderings from the numbers shown.
"""

from __future__ import annotations

import itertools
from typing import Any

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk
from app.generators.textutil import cap

C5 = "C5"
NAMES = ["Ana", "Ben", "Carlo", "Dina", "Eli", "Faye", "Gino", "Hana", "Iris", "Jun", "Kara", "Luis", "Mara", "Nico"]
SURNAMES = ["Reyes", "Cruz", "Santos", "Garcia", "Mendoza", "Lim", "Bautista", "Aquino", "Ramos", "Torres"]
NONE_OPT = "No conclusion can be drawn from the statements."


def _pick(r, seq, n):
    return r.sample(list(seq), n)


# ------------------------------------------------------------------ deductive reasoning

GROUPS = [
    ("an employee in Section 3", "employee in Section 3"),
    ("a member of the Records Unit", "member of the Records Unit"),
    ("a participant in the training", "participant in the training"),
    ("a resident of Purok 4", "resident of Purok 4"),
    ("a clerk in the Cashier's Office", "clerk in the Cashier's Office"),
    ("a volunteer of the Barangay Council", "volunteer of the Barangay Council"),
]
PREDS = [
    ("speaks Cebuano", "speak Cebuano"),
    ("owns a bicycle", "own a bicycle"),
    ("plays chess", "play chess"),
    ("holds a library card", "hold a library card"),
    ("volunteers on weekends", "volunteer on weekends"),
    ("has a driver's license", "have a driver's license"),
    ("reads the daily bulletin", "read the daily bulletin"),
    ("takes the morning shift", "take the morning shift"),
]

# world = (in group, has property); a premise set keeps the worlds in which it holds
WORLDS = [(a, b) for a in (True, False) for b in (True, False)]
UNIVERSAL = {"ALL": lambda w: (not w[0]) or w[1], "NONE": lambda w: (not w[0]) or (not w[1])}
FACT = {"inA": lambda w: w[0], "notA": lambda w: not w[0], "hasB": lambda w: w[1], "notB": lambda w: not w[1]}


def valid_conclusions(univ, fact):
    worlds = [w for w in WORLDS if UNIVERSAL[univ](w) and FACT[fact](w)]
    return {c for c in FACT if all(FACT[c](w) for w in worlds)}


@fam(
    C5,
    "Deductive reasoning",
    concept="Deduction",
    tip="Take the general rule as true, then ask what MUST be true of the individual. If nothing must be, no conclusion can be drawn.",
)
def deductive(r, d, k):
    combos = {
        1: [("ALL", "inA"), ("NONE", "inA")],
        2: [("ALL", "inA"), ("NONE", "inA"), ("ALL", "notB"), ("NONE", "hasB")],
        3: [(u, f) for u in UNIVERSAL for f in FACT],
    }[d]
    univ, fact = r.choice(combos)
    (art, grp), (p3, pbase) = r.choice(GROUPS), r.choice(PREDS)
    who = f"{r.choice(['Mr.', 'Ms.'])} {r.choice(SURNAMES)}"

    def text(c):
        return {
            "inA": f"{who} is {art}.",
            "notA": f"{who} is not {art}.",
            "hasB": f"{who} {p3}.",
            "notB": f"{who} does not {pbase}.",
        }[c]

    rule = f"Every {grp} {p3}." if univ == "ALL" else f"No {grp} {p3}."
    valid = valid_conclusions(univ, fact) - {fact}
    cands = [c for c in FACT if c != fact]
    why = {
        "ALL": f"The rule covers every {grp}, so it applies to each of them.",
        "NONE": f"The rule rules out the property for every {grp}.",
    }[univ]
    stem = f"Statements: {rule} {text(fact)} Which conclusion must be true?"
    if valid:
        (ans,) = valid
        wrongs = [
            (text(c), "This does not have to be true; it is either contradicted or not forced by the statements.")
            for c in cands
            if c != ans
        ]
        return mk(k, d, stem, text(ans), wrongs + [(NONE_OPT, "A conclusion can be drawn here.")], why, show=str)
    wrongs = [
        (
            text(c),
            "The statements do not force this. The rule only works one way, so reading it backwards or from outside the group is a fallacy.",
        )
        for c in cands
    ]
    return mk(
        k, d, stem, NONE_OPT, wrongs, "The rule says nothing about this case, so no conclusion is forced.", show=str
    )


# ------------------------------------------------------------------ inductive reasoning

POPS = [
    ("bags of rice", "from this supplier", "were underweight"),
    ("applicants", "to the training program", "passed the screening"),
    ("jeepneys", "on this route", "run on diesel"),
    ("students", "in the school", "walk to class"),
    ("mangoes", "from this orchard", "were ripe"),
    ("barangay residents", "in this district", "own a mobile phone"),
    ("fire extinguishers", "in the building", "were past their expiry date"),
    ("letters", "received this week", "were addressed by hand"),
]
BINS = [
    (0.9, "Nearly all of the"),
    (0.6, "Most of the"),
    (0.4, "About half of the"),
    (0.1, "Fewer than half of the"),
    (0.0, "Very few of the"),
]


def _bin_of(ratio):
    if ratio >= 0.9:
        return 0
    if ratio >= 0.6:
        return 1
    if ratio > 0.4:
        return 2
    if ratio > 0.1:
        return 3
    return 4


@fam(
    C5,
    "Inductive reasoning",
    concept="Induction",
    tip="Induction moves from a sample to a probable claim about the whole group. A good conclusion is hedged and matches the sample's size and proportion.",
)
def inductive(r, d, k):
    noun, frm, prop = r.choice(POPS)
    small = d == 3 and r.random() < 0.4
    n = r.randint(3, 6) if small else r.choice([20, 24, 30, 40, 50] if d == 1 else [15, 20, 25, 30, 36, 40, 60])
    b = r.randrange(5)
    ratio = {
        0: r.uniform(0.92, 1.0),
        1: r.uniform(0.65, 0.85),
        2: r.uniform(0.45, 0.55),
        3: r.uniform(0.15, 0.35),
        4: r.uniform(0.0, 0.08),
    }[b]
    kk = min(n, max(0, round(n * ratio)))
    if kk == 1 and n > 2:
        kk = 2
    right = _bin_of(kk / n)
    found = "None of them" if kk == 0 else "All of them" if kk == n else f"{kk} of them"
    stem = f"A sample of {n} {noun} {frm}, chosen at random, was checked. {found} {prop}. Which conclusion is best supported by this sample?"

    def stmt(i):
        return f"{BINS[i][1]} {noun} {frm} probably {prop}."

    over = f"It is certain that all the {noun} {frm} are exactly like this sample."
    if small:
        right_text = f"The sample is too small to support a firm conclusion about the {noun} {frm}."
        wrongs = [
            (stmt(right), "A few cases are not enough to conclude anything about the whole group."),
            (
                stmt(min(4, right + 1)) if right < 4 else stmt(3),
                "A very small sample cannot support a proportion claim.",
            ),
            (over, "Induction gives probability, not certainty, and this sample is tiny."),
        ]
        return mk(
            k, d, stem, right_text, wrongs, f"Only {n} items were checked, which is too few to generalize.", show=str
        )
    others = [i for i in range(5) if i != right]
    others.sort(key=lambda i: abs(i - right))
    wrongs = [
        (stmt(others[0]), "This does not match the proportion in the sample."),
        (stmt(others[-1]), "This is the opposite of what the sample shows."),
        (over, "A sample supports a probable claim, not a certain one about every item."),
    ]
    return mk(
        k,
        d,
        stem,
        stmt(right),
        wrongs,
        f"{kk} of {n} is about {round(100 * kk / n)} percent, which supports this wording.",
        show=str,
    )


# ------------------------------------------------------------------ inference: ordering

COMPARES = [
    ("taller", "shorter"),
    ("older", "younger"),
    ("heavier", "lighter"),
    ("faster", "slower"),
    ("richer", "poorer"),
    ("earlier", "later"),
]
SUPERLATIVE = {
    "taller": ("tallest", "shortest"),
    "older": ("oldest", "youngest"),
    "heavier": ("heaviest", "lightest"),
    "faster": ("fastest", "slowest"),
    "richer": ("richest", "poorest"),
    "earlier": ("earliest", "latest"),
}


@fam(
    C5,
    "Inference",
    concept="Inference from ordering",
    tip="Chain the comparisons: if A is more than B and B is more than C, then A is more than C. List the people from top to bottom.",
)
def inference(r, d, k):
    cmp_hi, cmp_lo = r.choice(COMPARES)
    n = {1: 3, 2: 4, 3: 5}[d]
    people = _pick(r, NAMES, n)  # people[0] is the highest
    facts = []
    for i in range(n - 1):
        hi, lo = people[i], people[i + 1]
        facts.append(f"{hi} is {cmp_hi} than {lo}." if (d < 3 or r.random() < 0.5) else f"{lo} is {cmp_lo} than {hi}.")
    r.shuffle(facts)
    given = " ".join(facts)
    sup_hi, sup_lo = SUPERLATIVE[cmp_hi]
    kind = r.choice(["top", "bottom", "must"] if d > 1 else ["top", "bottom"])
    if kind in ("top", "bottom"):
        ans = people[0] if kind == "top" else people[-1]
        word = sup_hi if kind == "top" else sup_lo
        wrongs = [(p, "The statements place this person elsewhere in the order.") for p in people if p != ans]
        wrongs = (
            wrongs[:3]
            if len(wrongs) >= 3
            else wrongs
            + [("Cannot be determined", "The statements link all of them in one chain, so it can be determined.")]
        )
        return mk(
            k,
            d,
            f"{given} Who is the {word}?",
            ans,
            wrongs,
            "Order them: " + f" {cmp_hi} than ".join(people) + ".",
            show=str,
        )
    pairs = list(itertools.combinations(range(n), 2))
    i, j = r.choice(pairs)
    i2, j2 = r.choice([p for p in pairs if p != (i, j)])
    ans = f"{people[i]} is {cmp_hi} than {people[j]}."
    wrongs = [
        (f"{people[j]} is {cmp_hi} than {people[i]}.", "This reverses the order."),
        (f"{people[i]} is {cmp_lo} than {people[j]}.", "This reverses the order."),
        (f"{people[j2]} is {cmp_hi} than {people[i2]}.", "This reverses the order."),
    ]
    return mk(
        k,
        d,
        f"{given} Which statement must be true?",
        ans,
        wrongs,
        "Chain the comparisons: " + f" {cmp_hi} than ".join(people) + ".",
        show=str,
    )


# ------------------------------------------------------------------ logical deductions: assignment puzzles

ITEMS = [
    ["red", "blue", "green", "yellow"],
    ["Monday", "Tuesday", "Wednesday", "Thursday"],
    ["clerk", "driver", "nurse", "cook"],
    ["apple", "banana", "mango", "papaya"],
    ["Room 1", "Room 2", "Room 3", "Room 4"],
]
ITEM_FMT = {0: "the {x} folder", 1: "the {x} shift", 2: "the {x}", 3: "the {x}", 4: "{x}"}


def solutions(people, items, clues):
    out = []
    for perm in itertools.permutations(range(len(items))):
        if all(ok(perm) for ok in clues):
            out.append(perm)
    return out


@fam(
    C5,
    "Logical deductions",
    concept="Elimination puzzles",
    tip="Write a grid. Mark every 'has' as yes, cross out its row and column, and use the 'does not' clues to eliminate.",
)
def logical_deductions(r, d, k):
    n = 4
    gi = r.randrange(len(ITEMS))
    people = _pick(r, NAMES, n)
    items = list(ITEMS[gi])
    r.shuffle(items)
    truth = list(range(n))
    r.shuffle(truth)  # truth[p] = item of person p
    pool = []
    for p in range(n):
        pool.append(
            (
                f"{people[p]} has {ITEM_FMT[gi].format(x=items[truth[p]])}.",
                (lambda p_, i_: lambda perm: perm[p_] == i_)(p, truth[p]),
            )
        )
        for i in range(n):
            if i != truth[p]:
                pool.append(
                    (
                        f"{people[p]} does not have {ITEM_FMT[gi].format(x=items[i])}.",
                        (lambda p_, i_: lambda perm: perm[p_] != i_)(p, i),
                    )
                )
    r.shuffle(pool)
    neg = [t for t in pool if "does not" in t[0]]
    pos = [t for t in pool if "does not" not in t[0]]
    pool = pos + neg if d == 1 else neg + pos
    chosen: list[Any] = []
    fns: list[Any] = []
    count = len(solutions(people, items, fns))
    for text, fn in pool:
        if count == 1:
            break
        new = len(solutions(people, items, fns + [fn]))
        if new < count:
            chosen.append(text)
            fns.append(fn)
            count = new
    if count != 1:
        raise GenerationError("puzzle not unique")
    r.shuffle(chosen)
    direct = {t.split(" has ")[0] for t in chosen if " has " in t}
    if r.random() < 0.5:
        free = [p for p in range(n) if people[p] not in direct] or list(range(n))
        p = r.choice(free)
        stem = f"{', '.join(people[:-1])} and {people[-1]} each have a different one of these: {', '.join(items)}. {' '.join(chosen)} Which one does {people[p]} have?"
        return mk(
            k,
            d,
            stem,
            items[truth[p]],
            [(it, "The clues rule this out.") for it in items if it != items[truth[p]]],
            f"{people[p]} has {items[truth[p]]}.",
            show=str,
        )
    i = r.randrange(n)
    owner = truth.index(i)
    stem = f"{', '.join(people[:-1])} and {people[-1]} each have a different one of these: {', '.join(items)}. {' '.join(chosen)} Who has {ITEM_FMT[gi].format(x=items[i])}?"
    return mk(
        k,
        d,
        stem,
        people[owner],
        [(p, "The clues rule this out.") for p in people if p != people[owner]],
        f"Working through the clues leaves only {people[owner]}.",
        show=str,
    )


# ------------------------------------------------------------------ syllogistic reasoning

SYL_TERMS = [
    "bakers",
    "singers",
    "drivers",
    "teachers",
    "nurses",
    "writers",
    "runners",
    "painters",
    "farmers",
    "dancers",
    "tailors",
    "pilots",
]
FORMS = ("A", "E", "I", "O")


def stmt_text(form, s, p):
    return {
        "A": f"All {s} are {p}.",
        "E": f"No {s} are {p}.",
        "I": f"Some {s} are {p}.",
        "O": f"Some {s} are not {p}.",
    }[form]


REGIONS = list(itertools.product((0, 1), repeat=3))  # membership in (S, M, P)


def holds(form, x, y, occupied):
    """x, y are indexes into (S, M, P); `occupied` is the set of non-empty regions."""
    inter = any(reg[x] and reg[y] for reg in occupied)
    xnoty = any(reg[x] and not reg[y] for reg in occupied)
    return {"A": not xnoty, "E": not inter, "I": inter, "O": xnoty}[form]


def entailed(premises, form, x, y):
    """premises: list of (form, x, y). True if every model of the premises satisfies the conclusion."""
    for mask in range(1 << 8):
        occ = {REGIONS[i] for i in range(8) if mask >> i & 1}
        if all(holds(f, a, b, occ) for f, a, b in premises) and not holds(form, x, y, occ):
            return False
    return True


@fam(
    C5,
    "Syllogistic reasoning",
    concept="Syllogisms",
    tip="Draw three overlapping circles. 'All' empties a region, 'Some' marks one as occupied. A conclusion is valid only if it is true in every drawing that fits the premises.",
)
def syllogism(r, d, k):
    terms = _pick(r, SYL_TERMS, 3)
    S, M, P = terms
    for _ in range(200):
        f1, f2 = r.choice(FORMS), r.choice(FORMS if d > 1 else ("A", "E", "I"))
        fig = r.choice([1, 2, 3, 4])
        # premise 1 relates (M,P) or (P,M); premise 2 relates (S,M) or (M,S)
        p1 = (f1, 1, 2) if fig in (1, 3) else (f1, 2, 1)
        p2 = (f2, 0, 1) if fig in (1, 2) else (f2, 1, 0)
        concl = [(f, 0, 2) for f in FORMS]
        valid = [f for f, x, y in concl if entailed([p1, p2], f, x, y)]
        if len(valid) > 1:
            continue
        if d == 1 and not valid:
            continue
        if d == 3 and valid and r.random() < 0.5:
            continue
        break
    else:
        raise GenerationError("no suitable premises")
    names = [S, M, P]

    def t(p):
        return stmt_text(p[0], names[p[1]], names[p[2]])

    stem = f"Premises: {t(p1)} {t(p2)} Which conclusion follows?"
    texts = {f: stmt_text(f, S, P) for f in FORMS}
    if valid:
        f = valid[0]
        wrongs = [
            (texts[g], "This is not true in every situation that fits the premises.")
            for g in r.sample([g for g in FORMS if g != f], 2)
        ]
        wrongs.append((NONE_OPT, "A valid conclusion does follow."))
        return mk(k, d, stem, texts[f], wrongs, "It holds in every case allowed by the premises.", show=str)
    wrongs = [(texts[g], "The premises allow situations where this is false.") for g in r.sample(FORMS, 3)]
    return mk(
        k,
        d,
        stem,
        NONE_OPT,
        wrongs,
        "For each statement about the first and last term there is a possible situation that makes it false, so none is forced.",
        show=str,
    )


# ------------------------------------------------------------------ conditional reasoning

ATOMS = [
    ("the form is signed", "the form is not signed"),
    ("the clerk is present", "the clerk is absent"),
    ("the report is filed", "the report is not filed"),
    ("the fee is paid", "the fee is not paid"),
    ("the office is open", "the office is closed"),
    ("the permit is approved", "the permit is not approved"),
    ("the supervisor attends", "the supervisor does not attend"),
    ("the budget is released", "the budget is not released"),
    ("the meeting starts on time", "the meeting does not start on time"),
    ("the roads are clear", "the roads are not clear"),
    ("the files are complete", "the files are not complete"),
    ("the system is online", "the system is offline"),
]


def lit(atom, positive):
    return ATOMS[atom][0 if positive else 1]


@fam(
    C5,
    "Conditional reasoning",
    concept="If-then reasoning",
    tip="From 'if p then q' you may conclude q when p is true, or not-p when q is false. You may NOT go from q to p, or from not-p to not-q.",
)
def conditional(r, d, k):
    a, b, c = _pick(r, range(len(ATOMS)), 3)
    kinds = {
        1: ["chain_fact", "chain_fact", "ponens"],
        2: ["chain_rule", "only_if", "ponens", "affirm"],
        3: ["tollens_chain", "chain_rule", "affirm", "only_if_back", "deny"],
    }[d]
    kind = r.choice(kinds)
    P, Q, R = (lit(x, True) for x in (a, b, c))
    nP, nQ, nR = (lit(x, False) for x in (a, b, c))

    def IF(x, y):
        return f"If {x}, then {y}."

    if kind == "ponens":
        stem = f"{IF(P, Q)} {cap(P)}. Which conclusion must be true?"
        return mk(
            k,
            d,
            stem,
            cap(Q) + ".",
            [
                (cap(nQ) + ".", "This contradicts the rule."),
                (cap(R) + ".", "Nothing links the rule to this."),
                (NONE_OPT, "The rule and the fact force the result."),
            ],
            "The condition is met, so the result follows.",
            show=str,
        )
    if kind == "chain_fact":
        stem = f"{IF(P, Q)} {IF(Q, R)} {cap(P)}. Which conclusion must be true?"
        return mk(
            k,
            d,
            stem,
            cap(R) + ".",
            [
                (cap(nR) + ".", "This contradicts the chain."),
                (cap(nQ) + ".", "The first rule makes the middle step true."),
                (NONE_OPT, "Two rules chained to a true start give a result."),
            ],
            "p gives q, and q gives r.",
            show=str,
        )
    if kind == "chain_rule":
        stem = f"{IF(P, Q)} {IF(Q, R)} Which statement must be true?"
        ans = IF(P, R)
        return mk(
            k,
            d,
            stem,
            ans,
            [
                (IF(R, P), "This is the converse and is not guaranteed."),
                (IF(nP, nR), "This is the inverse and is not guaranteed."),
                (IF(Q, P), "This reverses the first rule, which is not guaranteed."),
            ],
            "Chaining 'if p then q' with 'if q then r' gives 'if p then r'.",
            show=str,
        )
    if kind == "only_if":
        stem = f"{cap(P)} only if {Q}. {cap(P)}. Which conclusion must be true?"
        return mk(
            k,
            d,
            stem,
            cap(Q) + ".",
            [
                (cap(nQ) + ".", "This contradicts the first statement."),
                (cap(R) + ".", "Nothing links the statements to this."),
                (NONE_OPT, "'Only if' makes the second part necessary."),
            ],
            "'p only if q' means: if p, then q.",
            show=str,
        )
    if kind == "only_if_back":
        stem = f"{cap(P)} only if {Q}. {cap(Q)}. Which conclusion must be true?"
        return mk(
            k,
            d,
            stem,
            NONE_OPT,
            [
                (cap(P) + ".", "'Only if' makes q necessary, not sufficient."),
                (cap(nP) + ".", "q being true does not rule p out."),
                (cap(nQ) + ".", "This contradicts the given fact."),
            ],
            "q is needed for p, but q alone does not make p happen.",
            show=str,
        )
    if kind == "affirm":
        stem = f"{IF(P, Q)} {cap(Q)}. Which conclusion must be true?"
        return mk(
            k,
            d,
            stem,
            NONE_OPT,
            [
                (cap(P) + ".", "This affirms the consequent, which is a fallacy."),
                (cap(nP) + ".", "Nothing rules p out."),
                (cap(nQ) + ".", "This contradicts the given fact."),
            ],
            "q could be true for other reasons, so p is not forced.",
            show=str,
        )
    if kind == "deny":
        stem = f"{IF(P, Q)} {cap(nP)}. Which conclusion must be true?"
        return mk(
            k,
            d,
            stem,
            NONE_OPT,
            [
                (cap(nQ) + ".", "This denies the antecedent, which is a fallacy."),
                (cap(Q) + ".", "q may or may not hold when p is false."),
                (cap(P) + ".", "This contradicts the given fact."),
            ],
            "The rule only speaks about what happens when p is true.",
            show=str,
        )
    stem = f"{IF(P, Q)} {IF(Q, R)} {cap(nR)}. Which conclusion must be true?"
    return mk(
        k,
        d,
        stem,
        cap(nP) + ".",
        [
            (cap(P) + ".", "If p were true, r would be true."),
            (cap(Q) + ".", "If q were true, r would be true."),
            (NONE_OPT, "Working back from not-r reaches not-p."),
        ],
        "Not r gives not q, and not q gives not p.",
        show=str,
    )


# ------------------------------------------------------------------ cause-and-effect conclusions

FACTORS = [
    ("attended the safety seminar", "did not attend", "had no accidents this year", "employees"),
    ("received the vaccine", "did not receive it", "stayed well all season", "residents"),
    ("used the new filing system", "kept the old system", "met the monthly deadline", "offices"),
    ("joined the reading program", "did not join", "passed the reading test", "pupils"),
    ("took the review course", "did not take it", "passed the exam", "examinees"),
]


@fam(
    C5,
    "Cause-and-effect conclusions",
    concept="Cause versus association",
    tip="Compare rates, not raw counts. A difference between two groups shows an association; it does not prove that one thing caused the other.",
)
def cause_effect(r, d, k):
    fa, fb, out, who = r.choice(FACTORS)
    for _ in range(100):
        n1, n2 = r.choice([40, 50, 60, 80, 100]), r.choice([40, 50, 60, 80, 100])
        if d == 3:
            n1, n2 = r.choice([20, 30, 40]), r.choice([80, 100, 120, 150])
            if r.random() < 0.5:
                n1, n2 = n2, n1
        r1 = r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
        r2 = r1 if (d >= 2 and r.random() < 0.25) else r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
        k1, k2 = round(n1 * r1), round(n2 * r2)
        raw_counts_wrong_way = d == 3 and not ((k1 - k2) * (k1 / n1 - k2 / n2) < 0)
        if raw_counts_wrong_way and r.random() < 0.8:
            continue
        if d == 1 and k1 / n1 == k2 / n2:
            continue
        break
    q1, q2 = k1 / n1, k2 / n2
    stem = (
        f"Of {n1} {who} who {fa}, {k1} {out}. Of {n2} {who} who {fb}, {k2} {out}. "
        f"Which conclusion is best supported by these figures?"
    )
    higher_a = f"{cap(who)} who {fa} were more likely to have {out}."
    higher_b = f"{cap(who)} who {fb} were more likely to have {out}."
    same = f"The two groups had the same rate of {who} who {out}."
    cause = "The figures prove that doing this caused the difference, so it should be required of everyone."
    raw = f"More {who} who {fb if k2 > k1 else fa} {out}, so that group is more likely to have {out}."
    if abs(q1 - q2) < 1e-12:
        ans, why = same, f"Both rates equal {round(100 * q1)} percent."
        wrongs = [
            (higher_a, "The rates are equal."),
            (higher_b, "The rates are equal."),
            (cause, "The figures show no difference to explain."),
        ]
    else:
        ans = higher_a if q1 > q2 else higher_b
        why = f"{k1}/{n1} = {round(100 * q1)} percent against {k2}/{n2} = {round(100 * q2)} percent."
        other = higher_b if q1 > q2 else higher_a
        third = raw if (k1 - k2) * (q1 - q2) < 0 else same
        wrongs = [
            (other, "This reverses the comparison of rates."),
            (third, "Compare rates, not raw counts." if third == raw else "The rates are not equal."),
            (cause, "These figures show an association only; they do not prove cause."),
        ]
    return mk(k, d, stem, ans, wrongs, why, show=str)


# ------------------------------------------------------------------ evidence: supported and unestablished conclusions

SERIES = [
    ("Documents processed by the Records Section", "documents", ["January", "February", "March", "April"]),
    ("Visitors to the municipal library", "visitors", ["Monday", "Tuesday", "Wednesday", "Thursday"]),
    ("Permits issued by the Licensing Office", "permits", ["May", "June", "July", "August"]),
    ("Calls answered by the help desk", "calls", ["Monday", "Tuesday", "Wednesday", "Thursday"]),
    ("Tax payments received by the Treasury", "payments", ["January", "February", "March", "April"]),
]
CAUSES = [
    "a new promotion",
    "the arrival of extra staff",
    "the change in office hours",
    "a rise in public awareness",
    "the new online system",
]


class Series:
    def __init__(self, r, d):
        self.title, self.unit, periods = r.choice(SERIES)
        self.whole = "week" if periods[0] == "Monday" else "year"
        n = 3 if d == 1 else 4
        self.periods = periods[:n]
        base = r.randrange(80, 400, 10)
        pattern = r.choice(["up", "down", "mixed"] if d > 1 else ["up", "down"])
        vals = [base]
        for _ in range(n - 1):
            step = r.randrange(10, 80, 5)
            if pattern == "mixed":
                step *= r.choice([-1, 1])
            else:
                step *= 1 if pattern == "up" else -1
            vals.append(max(10, vals[-1] + step))
        if len(set(vals)) < n or (pattern == "mixed" and (vals == sorted(vals) or vals == sorted(vals, reverse=True))):
            vals = [base + 15 * i * (1 if pattern != "down" else -1) + (7 if i == 2 else 0) for i in range(n)]
            if pattern == "mixed":
                vals[2] = vals[1] - 20
            vals = [max(10, v) for v in vals]
        if len(set(vals)) < n:
            raise GenerationError("tied values")
        self.vals = vals
        self.d = d

    def intro(self):
        return (
            f"{self.title} (first {len(self.periods)} periods): "
            + ", ".join(f"{p} {v}" for p, v in zip(self.periods, self.vals, strict=False))
            + "."
        )

    def v(self, p):
        return self.vals[self.periods.index(p)]

    # statements: (text, truth) where truth True/False is computed; None means not derivable from the data
    def true_statements(self, r):
        P, V = self.periods, self.vals
        out = []
        hi, lo = P[V.index(max(V))], P[V.index(min(V))]
        out.append(f"The number of {self.unit} was highest in {hi}.")
        out.append(f"The number of {self.unit} was lowest in {lo}.")
        a, b = r.sample(P, 2)
        out.append(
            f"The number of {self.unit} in {a} was {abs(self.v(a) - self.v(b))} {'higher' if self.v(a) > self.v(b) else 'lower'} than in {b}."
        )
        a, b = r.sample(P, 2)
        out.append(f"{a} and {b} together had {self.v(a) + self.v(b)} {self.unit}.")
        if sorted(V) == V:
            out.append(f"The number of {self.unit} rose in every period shown.")
        elif sorted(V, reverse=True) == V:
            out.append(f"The number of {self.unit} fell in every period shown.")
        else:
            out.append(f"The number of {self.unit} did not move in the same direction in every period shown.")
        r.shuffle(out)
        return out

    def false_statements(self, r):
        P, V = self.periods, self.vals
        out = []
        hi = P[V.index(max(V))]
        out.append(f"The number of {self.unit} was highest in {r.choice([p for p in P if p != hi])}.")
        lo = P[V.index(min(V))]
        out.append(f"The number of {self.unit} was lowest in {r.choice([p for p in P if p != lo])}.")
        a, b = r.sample(P, 2)
        diff = abs(self.v(a) - self.v(b))
        out.append(
            f"The number of {self.unit} in {a} was {diff + r.choice([10, 20, 30])} {'higher' if self.v(a) > self.v(b) else 'lower'} than in {b}."
        )
        a, b = r.sample(P, 2)
        out.append(f"{a} and {b} together had {self.v(a) + self.v(b) + r.choice([10, 20, 30])} {self.unit}.")
        if sorted(V) == V:
            out.append(f"The number of {self.unit} fell in every period shown.")
        elif sorted(V, reverse=True) == V:
            out.append(f"The number of {self.unit} rose in every period shown.")
        else:
            out.append(f"The number of {self.unit} rose in every period shown.")
        r.shuffle(out)
        return out

    def unestablished(self, r):
        P = self.periods
        return [
            f"The number of {self.unit} in {r.choice(P)} was affected by {r.choice(CAUSES)}.",
            f"The number of {self.unit} will be higher in the period after {P[-1]}.",
            f"{P[V_idx(self)]} had the highest number of {self.unit} of the whole {self.whole}.",
            "Most people who used this service were satisfied with it.",
        ]


def V_idx(s):
    return s.vals.index(max(s.vals))


@fam(
    C5,
    "Identifying conclusions supported by evidence",
    concept="Evidence",
    tip="A supported conclusion can be checked against the numbers shown. Predictions, causes and claims about what was not measured are not supported.",
)
def supported(r, d, k):
    s = Series(r, d)
    good = s.true_statements(r)[0]
    bad = s.false_statements(r)
    bad = [b for b in bad if b != good][:2]
    ext = s.unestablished(r)
    wrongs = [
        (bad[0], "The numbers shown contradict this."),
        (bad[1], "The numbers shown contradict this."),
        (r.choice(ext), "The data do not show this; it goes beyond the evidence."),
    ]
    return mk(
        k,
        d,
        f"{s.intro()} Which conclusion is supported by the data?",
        good,
        wrongs,
        "Check the statement against the figures: it matches them.",
        show=str,
    )


@fam(
    C5,
    "Identifying conclusions that cannot be established",
    concept="Limits of the evidence",
    tip="Ask of each statement: can I check it using only the numbers shown? Causes, predictions and anything not measured cannot be established.",
)
def unestablished(r, d, k):
    s = Series(r, d)
    ext = r.choice(s.unestablished(r))
    goods = s.true_statements(r)[:3]
    wrongs = [(g, "The figures shown establish this.") for g in goods]
    return mk(
        k,
        d,
        f"{s.intro()} Which of these conclusions CANNOT be established from the data?",
        ext,
        wrongs,
        "The data say nothing about causes, the future, other periods or opinions.",
        show=str,
    )
