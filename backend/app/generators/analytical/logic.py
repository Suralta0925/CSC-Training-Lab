"""C2 Logical reasoning. Truth values, equivalences and argument validity are computed by brute force, never assumed."""

import random
from typing import Any

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk
from app.generators.textutil import cap

from . import inference as _inf

P, C, E, V = "C2/Propositions", "C2/Logical connectives", "C2/Truth tables", "C2/Logical equivalences"
AV = "C2/Argument validity"
ROWS = [(True, True), (True, False), (False, True), (False, False)]
T_, F_ = "True", "False"


def tf(b: bool) -> str:
    return "T" if b else "F"


def vec(fn) -> tuple:
    return tuple(fn(p, q) for p, q in ROWS)


def vstr(v) -> str:
    return ", ".join(tf(x) for x in v)


# ------------------------------------------------------------------ statements with computed truth
def is_prime(n: int) -> bool:
    return n > 1 and all(n % k for k in range(2, int(n**0.5) + 1))


def statement(r: random.Random, want: bool | None = None, avoid: set | None = None) -> tuple[str, bool]:
    for _ in range(200):
        k = r.randrange(6)
        n, m = r.randint(3, 60), r.randint(3, 60)
        if k == 0:
            s, t = f"{n} is an even number", n % 2 == 0
        elif k == 1:
            d = r.choice([3, 4, 5, 6, 7])
            s, t = f"{n} is divisible by {d}", n % d == 0
        elif k == 2:
            c = n + m + r.choice([0, 0, 1, -1, 2])
            s, t = f"{n} + {m} = {c}", n + m == c
        elif k == 3 and n != m:
            s, t = f"{n} is greater than {m}", n > m
        elif k == 4:
            s, t = f"{n} is a prime number", is_prime(n)
        else:
            s, t = f"{n} is an odd number", n % 2 == 1
        if (want is None or t == want) and (not avoid or s not in avoid):
            return s, t
    raise GenerationError("statement")


NON_STATEMENTS = [
    "What time does the office open?",
    "Please submit your report today.",
    "How wonderful this view is!",
    "Close the door.",
    "Where is the Records Section?",
    "Come to the meeting on time.",
    "What a long queue!",
    "Is the form complete?",
    "Fill out the application form.",
    "Don't forget your ID.",
]


def open_sentence(r):
    a, b = r.randint(2, 9), r.randint(10, 30)
    return r.choice([f"x + {a} = {b}", f"y − {a} = {b}", f"{a}n = {b}", f"z is greater than {a}"])


@fam(
    P,
    "Statements and non-statements",
    concept="Proposition",
    tip="A proposition is a declarative sentence that is definitely true or definitely false. Questions, commands, exclamations and open sentences (with an unknown) are not.",
)
def p_statement(r, d, leaf):
    s, t = statement(r)
    non = r.sample(NON_STATEMENTS, 2) + [open_sentence(r)]
    return mk(
        leaf,
        d,
        "Which of the following is a proposition (a statement that is either true or false)?",
        s,
        [
            (
                x,
                "A question, command or exclamation is not true or false."
                if x in NON_STATEMENTS
                else "It contains an unknown, so it is not true or false until a value is given.",
            )
            for x in non
        ],
        f"“{s}” is a declarative sentence and is {'true' if t else 'false'}.",
        show=str,
    )


@fam(
    P,
    "True and false propositions",
    concept="Truth value",
    tip="Check each statement by computing; the one that holds is true.",
)
def p_truth(r, d, leaf):
    s, _ = statement(r, True)
    fs: list[str] = []
    for _ in range(3):
        fs.append(statement(r, False, set(fs) | {s})[0])
    return mk(
        leaf,
        d,
        "Which of the following propositions is true?",
        s,
        [(f, "Checking it shows this proposition is false.") for f in fs],
        f"“{s}” is true.",
        show=str,
    )


SIMPLE = [
    ("It is raining", "The road is closed"),
    ("The clerk is present", "The file is complete"),
    ("The office is open", "The queue is long"),
    ("The form is signed", "The fee is paid"),
    ("The printer is on", "The report is ready"),
    ("The bus is late", "The staff are waiting"),
    ("The budget is approved", "The project is funded"),
    ("The window is open", "The room is cold"),
    ("The password is correct", "The user is logged in"),
    ("The clerk is absent", "The counter is closed"),
    ("The permit is valid", "The business may operate"),
    ("The meeting is online", "The room is empty"),
]


@fam(
    P,
    "Simple propositions",
    concept="Simple proposition",
    tip="A simple proposition has no connective (and, or, if…then, not). It makes one claim.",
)
def p_simple(r, d, leaf):
    pairs = r.sample(SIMPLE, 3)
    a, _ = r.choice(SIMPLE)
    words = [
        lambda x, y: f"{x} and {y.lower()}",
        lambda x, y: f"{x} or {y.lower()}",
        lambda x, y: f"If {x.lower()}, then {y.lower()}",
    ]
    comp = [w(x, y) for w, (x, y) in zip(words, pairs, strict=False)]
    return mk(
        leaf,
        d,
        "Which of the following is a simple proposition?",
        a,
        [(c, "This has a connective, so it is a compound proposition.") for c in comp],
        f"“{a}” has one claim and no connective.",
        show=str,
    )


KINDS = [
    ("conjunction", "and", lambda x, y: f"{x} and {y.lower()}"),
    ("disjunction", "or", lambda x, y: f"{x} or {y.lower()}"),
    ("conditional", "if…then", lambda x, y: f"If {x.lower()}, then {y.lower()}"),
    ("biconditional", "if and only if", lambda x, y: f"{x} if and only if {y.lower()}"),
]


ATOM_SENTENCES = [a[0] for a in _inf.ATOMS]
CONNECTIVE_FORMS: dict[str, Any] = {
    # kind: wording per difficulty tier (1 = plain, 2 = common alternatives, 3 = disguised)
    "conjunction": [
        lambda x, y: f"{cap(x)} and {y}.",
        lambda x, y: f"Both {x} and {y}.",
        lambda x, y: f"{cap(x)}, but {y}.",
    ],
    "disjunction": [
        lambda x, y: f"{cap(x)} or {y}.",
        lambda x, y: f"Either {x} or {y}.",
        lambda x, y: f"At least one of these is true: {x}; {y}.",
    ],
    "conditional": [
        lambda x, y: f"If {x}, then {y}.",
        lambda x, y: f"{cap(x)} only if {y}.",
        lambda x, y: f"{cap(y)} provided that {x}.",
    ],
    "biconditional": [
        lambda x, y: f"{cap(x)} if and only if {y}.",
        lambda x, y: f"{cap(x)} exactly when {y}.",
        lambda x, y: f"{cap(x)} precisely when {y}.",
    ],
    "negation": [None, lambda x, y: f"It is not true that {x}.", lambda x, y: f"It is false that {x}."],
}


def lower_first(s):
    return s[0].lower() + s[1:]


@fam(
    P,
    "Compound propositions",
    concept="Compound proposition",
    tip="Look for the connective: and, or, if…then, if and only if, not. Words like but, only if, provided that and exactly when are connectives in disguise.",
)
def p_compound(r, d, leaf):
    kinds = ["conjunction", "disjunction", "conditional", "biconditional"] + (["negation"] if d >= 2 else [])
    kind = r.choice(kinds)
    x, y = (lower_first(t) for t in (r.choice(SIMPLE) if r.random() < 0.3 else tuple(r.sample(ATOM_SENTENCES, 2))))
    if d == 1:
        x, y = (lower_first(t) for t in r.choice(SIMPLE))
    tier: int = {1: 0, 2: r.choice([0, 1]), 3: r.choice([1, 2])}[d]
    if kind == "negation":
        tier = max(tier, 1)
    text = CONNECTIVE_FORMS[kind][tier](x, y)
    others = r.sample([k for k in kinds if k != kind], 3)
    return mk(
        leaf,
        d,
        f"“{text}” What kind of compound proposition is this?",
        kind,
        [(o, "The connective in the sentence does not match this type.") for o in others],
        f"The connective makes it a {kind}.",
        show=str,
    )


# ------------------------------------------------------------------ connectives
def two(r, want_p=None, want_q=None):
    a = statement(r, want_p)
    b = statement(r, want_q, {a[0]})
    return a, b


def truth_opts(correct: bool, why: str):
    return [
        (T_ if correct else F_, why),
        (F_ if correct else T_, "Apply the rule for this connective to the two truth values."),
    ]


def ask_truth(leaf, d, stem, val, why, r):
    c = T_ if val else F_
    w = F_ if val else T_
    return mk(
        leaf,
        d,
        stem,
        c,
        [
            (w, "Apply the rule for this connective to the truth values of the parts."),
            ("Both true and false", "A proposition has exactly one truth value."),
            (
                "Cannot be determined",
                "Every part is a definite true or false statement, so the compound can be evaluated.",
            ),
        ],
        why,
        show=str,
    )


@fam(C, "AND (conjunction)", concept="Conjunction", tip="p AND q is true only when both p and q are true.")
def c_and(r, d, leaf):
    (a, ta), (b, tb) = two(r)
    return ask_truth(
        leaf,
        d,
        f"Is this proposition true or false? “{a} and {b}.”",
        ta and tb,
        f"“{a}” is {'true' if ta else 'false'} and “{b}” is {'true' if tb else 'false'}; AND needs both true.",
        r,
    )


@fam(C, "OR (disjunction)", concept="Disjunction", tip="p OR q is false only when both are false.")
def c_or(r, d, leaf):
    (a, ta), (b, tb) = two(r)
    return ask_truth(
        leaf,
        d,
        f"Is this proposition true or false? “{a} or {b}.”",
        ta or tb,
        f"“{a}” is {'true' if ta else 'false'} and “{b}” is {'true' if tb else 'false'}; OR needs at least one true.",
        r,
    )


@fam(C, "NOT (negation)", concept="Negation", tip="NOT reverses the truth value.")
def c_not(r, d, leaf):
    a, ta = statement(r)
    return ask_truth(
        leaf,
        d,
        f"Is this proposition true or false? “It is not true that {a}.”",
        not ta,
        f"“{a}” is {'true' if ta else 'false'}, so its negation is {'false' if ta else 'true'}.",
        r,
    )


@fam(C, "IF-THEN (conditional)", concept="Conditional", tip="If p then q is false only when p is true and q is false.")
def c_if(r, d, leaf):
    (a, ta), (b, tb) = two(r)
    return ask_truth(
        leaf,
        d,
        f"Is this proposition true or false? “If {a}, then {b}.”",
        (not ta) or tb,
        f"“{a}” is {'true' if ta else 'false'} and “{b}” is {'true' if tb else 'false'}. A conditional is false only for true → false.",
        r,
    )


@fam(
    C,
    "IF AND ONLY IF (biconditional)",
    concept="Biconditional",
    tip="p if and only if q is true when p and q have the same truth value.",
)
def c_iff(r, d, leaf):
    (a, ta), (b, tb) = two(r)
    return ask_truth(
        leaf,
        d,
        f"Is this proposition true or false? “{a} if and only if {b}.”",
        ta == tb,
        f"“{a}” is {'true' if ta else 'false'} and “{b}” is {'true' if tb else 'false'}; the biconditional is true when they match.",
        r,
    )


# ------------------------------------------------------------------ truth tables
FUNCS = {
    "¬p": lambda p, q: not p,
    "p ∧ q": lambda p, q: p and q,
    "p ∨ q": lambda p, q: p or q,
    "p → q": lambda p, q: (not p) or q,
    "p ↔ q": lambda p, q: p == q,
    "q → p": lambda p, q: (not q) or p,
    "p ⊻ q": lambda p, q: p != q,
    "¬q": lambda p, q: not q,
    "¬p ∧ ¬q": lambda p, q: (not p) and (not q),
    "¬(p ∧ q)": lambda p, q: not (p and q),
}


def table_q(r, d, leaf, name):
    correct = vec(FUNCS[name])
    pool = [(n, vec(f)) for n, f in FUNCS.items() if vec(f) != correct]
    seen: set[Any] = {correct}
    wr: list[Any] = []
    r.shuffle(pool)
    for n, v in pool:
        if v not in seen and len(wr) < 3:
            seen.add(v)
            wr.append((vstr(v), f"These values are the truth table of {n}."))
    q = mk(
        leaf,
        d,
        f"Complete the last column of the truth table for {name}. Which list gives its values from the top row to the bottom row?",
        vstr(correct),
        wr,
        "Row by row: " + "; ".join(f"p={tf(p)}, q={tf(q_)} gives {tf(FUNCS[name](p, q_))}" for p, q_ in ROWS) + ".",
        show=str,
    )
    q.extra = {"table": {"head": ["p", "q", name], "rows": [[tf(p), tf(q_), "?"] for p, q_ in ROWS]}}
    return q


for _n, _leaf in [
    ("¬p", "Negation"),
    ("p ∧ q", "Conjunction"),
    ("p ∨ q", "Disjunction"),
    ("p → q", "Conditional statements"),
    ("p ↔ q", "Biconditional statements"),
]:
    fam(E, _leaf, concept=f"Truth table of {_n}", tip="Fill the table row by row using the connective's rule.")(
        (lambda name: lambda r, d, leaf: table_q(r, d, leaf, name))(_n)
    )


# ------------------------------------------------------------------ equivalences
FORMS = {
    "p ∧ q": lambda p, q: p and q,
    "p ∨ q": lambda p, q: p or q,
    "¬p ∧ ¬q": lambda p, q: (not p) and (not q),
    "¬p ∨ ¬q": lambda p, q: (not p) or (not q),
    "¬(p ∧ q)": lambda p, q: not (p and q),
    "¬(p ∨ q)": lambda p, q: not (p or q),
    "p → q": lambda p, q: (not p) or q,
    "q → p": lambda p, q: (not q) or p,
    "¬p → ¬q": lambda p, q: p or (not q),
    "¬q → ¬p": lambda p, q: q or (not p),
    "¬p ∨ q": lambda p, q: (not p) or q,
    "p ∨ ¬q": lambda p, q: p or (not q),
    "p ∧ ¬q": lambda p, q: p and (not q),
    "¬(p → q)": lambda p, q: not ((not p) or q),
    "p ↔ q": lambda p, q: p == q,
    "¬p ∧ q": lambda p, q: (not p) and q,
    "¬p": lambda p, q: not p,
    "¬q": lambda p, q: not q,
}


def equiv_q(r, d, leaf, targets, stem_fmt, why_fmt, tip):
    for _ in range(50):
        t = r.choice(targets)
        tv_ = vec(FORMS[t])
        same = [n for n, f in FORMS.items() if vec(f) == tv_ and n != t]
        diff = [n for n, f in FORMS.items() if vec(f) != tv_]
        if same and len(diff) >= 3:
            ans = r.choice(same)
            wr = r.sample(diff, 3)
            return mk(
                leaf,
                d,
                stem_fmt.format(t),
                ans,
                [(w, f"Its truth table differs from that of {t}.") for w in wr],
                why_fmt.format(t, ans),
                show=str,
            )
    raise GenerationError("equiv")


fam(
    V,
    "De Morgan's laws",
    concept="De Morgan's laws",
    tip="¬(p ∧ q) ≡ ¬p ∨ ¬q and ¬(p ∨ q) ≡ ¬p ∧ ¬q: negate each part and swap AND/OR.",
)(
    lambda r, d, leaf: equiv_q(
        r,
        d,
        leaf,
        ["¬(p ∧ q)", "¬(p ∨ q)", "¬p ∨ ¬q", "¬p ∧ ¬q"],
        "Which expression is logically equivalent to {0}?",
        "{0} and {1} have identical truth tables.",
        "",
    )
)
fam(
    V,
    "Conditional equivalence",
    concept="Conditional as disjunction",
    tip="p → q ≡ ¬p ∨ q, and it is also equivalent to its contrapositive ¬q → ¬p.",
)(
    lambda r, d, leaf: equiv_q(
        r,
        d,
        leaf,
        ["p → q", "¬p ∨ q", "¬(p → q)", "p ∧ ¬q"],
        "Which expression is logically equivalent to {0}?",
        "{0} and {1} have identical truth tables.",
        "",
    )
)


@fam(V, "Double negation", concept="Double negation", tip="¬¬p ≡ p. Two negations cancel.")
def v_double(r, d, leaf):
    v = r.choice("pqrst")
    k = r.choice([2, 3, 4, 5])
    expr = "¬" * k + v
    base = v if k % 2 == 0 else "¬" + v

    def sub(t):
        return t.replace("p", v)

    cands = ["p", "¬p", "p ∧ ¬p", "p ∨ ¬p", "¬¬¬p"]

    def truth(t):
        return tuple(
            eval(t.replace("¬", " not ").replace("∧", " and ").replace("∨", " or "), {"p": x}) for x in (True, False)
        )

    target = tuple(eval(" ".join(["not"] * k) + " p", {"p": x}) for x in (True, False))
    wr = [c for c in cands if truth(c) != target and sub(c) != base]
    if truth(base.replace(v, "p")) != target:
        raise GenerationError("double negation")
    return mk(
        leaf,
        d,
        f"Which is logically equivalent to {expr}?",
        base,
        [(sub(w), f"{sub(w)} has a different truth table from {expr}.") for w in r.sample(wr, 3)],
        f"Each pair of negations cancels, so {expr} ≡ {base}.",
        show=str,
    )


@fam(V, "Double negation", concept="Double negation", tip="“It is not true that it is not true that A” means A.")
def v_double_verbal(r, d, leaf):
    a, ta = statement(r)
    b, _ = statement(r, None, {a})
    return mk(
        leaf,
        d,
        f"Which statement is equivalent to “It is not true that it is not true that {a}”?",
        a,
        [
            (f"It is not true that {a}", "One negation remains, so this says the opposite."),
            (b, "This is a different statement."),
            (f"{a} is neither true nor false", "Every proposition is true or false."),
        ],
        "The two negations cancel.",
        show=str,
    )


PHRASES = [
    ("it rains", "the game is cancelled", "it does not rain", "the game is not cancelled"),
    ("the employee is late", "a deduction is made", "the employee is not late", "a deduction is not made"),
    (
        "a number is divisible by 6",
        "it is divisible by 3",
        "a number is not divisible by 6",
        "it is not divisible by 3",
    ),
    ("the application is complete", "it is accepted", "the application is not complete", "it is not accepted"),
    ("the account is overdrawn", "a fee is charged", "the account is not overdrawn", "a fee is not charged"),
    (
        "the document is notarized",
        "it is valid for filing",
        "the document is not notarized",
        "it is not valid for filing",
    ),
    ("the power is off", "the computers shut down", "the power is not off", "the computers do not shut down"),
    ("Ana passes the exam", "she gets the license", "Ana does not pass the exam", "she does not get the license"),
    ("the shape is a square", "it has four sides", "the shape is not a square", "it does not have four sides"),
    ("the bill is paid on time", "no penalty applies", "the bill is not paid on time", "a penalty applies"),
]
PHRASES += [
    (p, q, np_, nq)
    for p, q, np_, nq in [
        ("the printer is on", "the report prints", "the printer is not on", "the report does not print"),
        ("the fee is paid", "the permit is issued", "the fee is not paid", "the permit is not issued"),
        ("the road is flooded", "the bus is delayed", "the road is not flooded", "the bus is not delayed"),
        ("the budget is approved", "the project starts", "the budget is not approved", "the project does not start"),
        (
            "the password is correct",
            "the user is logged in",
            "the password is not correct",
            "the user is not logged in",
        ),
        (
            "the exam is passed",
            "the certificate is awarded",
            "the exam is not passed",
            "the certificate is not awarded",
        ),
        ("the light is red", "the cars stop", "the light is not red", "the cars do not stop"),
        ("the battery is empty", "the phone turns off", "the battery is not empty", "the phone does not turn off"),
    ]
]


ARBITRARY = [
    (pp, qp, pn, qn) for i, (pp, pn) in enumerate(_inf.ATOMS) for j, (qp, qn) in enumerate(_inf.ATOMS) if i != j
]


def phrase_pool(r, d, curated):
    """Sensible phrases first; at higher difficulty more arbitrary but logically identical pairs."""
    if d == 1:
        return curated
    return curated if r.random() < (0.5 if d == 2 else 0.3) else ARBITRARY


STYLES = {
    "std": lambda p, q: f"If {p}, then {q}.",
    "if": lambda p, q: f"{cap(q)} if {p}.",
    "only if": lambda p, q: f"{cap(p)} only if {q}.",
    "whenever": lambda p, q: f"Whenever {p}, {q}.",
}
STYLE_NOTE = {
    "std": "",
    "if": " “Q if P” means: if P, then Q.",
    "only if": " “P only if Q” means: if P, then Q.",
    "whenever": " “Whenever P, Q” means: if P, then Q.",
}


def forms(ph):
    p, q, np_, nq = ph
    return {
        "original": f"If {p}, then {q}.",
        "converse": f"If {q}, then {p}.",
        "inverse": f"If {np_}, then {nq}.",
        "contrapositive": f"If {nq}, then {np_}.",
    }


def conditional_q(r, d, leaf, target):
    ph = r.choice(phrase_pool(r, d, PHRASES))
    f = forms(ph)
    style = "std" if d == 1 else r.choice(list(STYLES) if d == 3 else ["std", "if", "only if"])
    shown = STYLES[style](ph[0], ph[1])[:-1]
    stem = (
        r.choice([f"What is the {target} of the statement “{shown}”?", f"Which of these is the {target} of “{shown}”?"])
        if d > 1
        else f"What is the {target} of the statement “{shown}”?"
    )
    return mk(
        leaf,
        d,
        stem,
        f[target],
        [
            (
                f[k],
                "This is the original statement itself." if k == "original" else f"This is the {k} of the statement.",
            )
            for k in ("original", "converse", "inverse", "contrapositive")
            if k != target
        ],
        f"Original: If P, then Q. Converse: If Q, then P. Inverse: If not P, then not Q. Contrapositive: If not Q, then not P.{STYLE_NOTE[style]} The {target} is: {f[target]}",
        show=str,
    )


@fam(
    V,
    "Contrapositive",
    concept="Contrapositive",
    tip="Contrapositive: swap the parts AND negate both. It always has the same truth value as the original.",
)
def v_contra(r, d, leaf):
    return conditional_q(r, d, leaf, "contrapositive")


@fam(
    V,
    "Converse and inverse",
    concept="Converse and inverse",
    tip="Converse swaps the parts; inverse negates both parts. Neither is guaranteed to match the original.",
)
def v_conv(r, d, leaf):
    return conditional_q(r, d, leaf, r.choice(["converse", "inverse"]))


@fam(
    V,
    "Conditional equivalence",
    concept="Equivalent conditional",
    tip="Only the contrapositive is logically equivalent to a conditional statement.",
)
def v_cond_verbal(r, d, leaf):
    ph = r.choice(PHRASES)
    f = forms(ph)
    return mk(
        leaf,
        d,
        f"Which statement is logically equivalent to “{f['original'][:-1]}”?",
        f["contrapositive"],
        [
            (f["converse"], "The converse is not equivalent to the original."),
            (f["inverse"], "The inverse is not equivalent to the original."),
            (
                f"{ph[0][0].upper() + ph[0][1:]} and {ph[3]}.",
                "This asserts the opposite case, which would make the original false.",
            ),
        ],
        "Only the contrapositive always has the same truth value as the conditional.",
        show=str,
    )


# ------------------------------------------------------------------ arguments
def valid(prem, concl) -> bool:
    return all(concl(p, q) for p, q in ROWS if all(f(p, q) for f in prem))


CPAIRS = [
    ("it rains", "the road is wet", "it does not rain", "the road is not wet"),
    ("the file is complete", "it is approved", "the file is not complete", "it is not approved"),
    ("Ben studies", "Ben passes", "Ben does not study", "Ben does not pass"),
    (
        "the alarm sounds",
        "the staff leave the building",
        "the alarm does not sound",
        "the staff do not leave the building",
    ),
    ("the form is signed", "the request is processed", "the form is not signed", "the request is not processed"),
    ("the account is verified", "the loan is released", "the account is not verified", "the loan is not released"),
    ("the printer is on", "the report prints", "the printer is not on", "the report does not print"),
    ("the clerk is absent", "the window is closed", "the clerk is not absent", "the window is not closed"),
    ("the fee is paid", "the permit is issued", "the fee is not paid", "the permit is not issued"),
    (
        "the applicant is qualified",
        "the applicant is hired",
        "the applicant is not qualified",
        "the applicant is not hired",
    ),
    ("the road is flooded", "the bus is delayed", "the road is not flooded", "the bus is not delayed"),
    ("the server is down", "the portal is unavailable", "the server is not down", "the portal is available"),
    (
        "Liza submits the report",
        "she receives a receipt",
        "Liza does not submit the report",
        "she does not receive a receipt",
    ),
    ("the light is red", "the cars stop", "the light is not red", "the cars do not stop"),
    ("the budget is approved", "the project starts", "the budget is not approved", "the project does not start"),
    ("the password is correct", "the user is logged in", "the password is not correct", "the user is not logged in"),
    ("the exam is passed", "the certificate is awarded", "the exam is not passed", "the certificate is not awarded"),
    ("the battery is empty", "the phone turns off", "the battery is not empty", "the phone does not turn off"),
]


def arg(form, pair):
    p, q, np_, nq = pair

    def c(x):
        return cap(x) + "."

    return {
        "modus ponens": ([f"If {p}, then {q}.", c(p)], c(q), True),
        "modus tollens": ([f"If {p}, then {q}.", c(nq)], c(np_), True),
        "affirming the consequent": ([f"If {p}, then {q}.", c(q)], c(p), False),
        "denying the antecedent": ([f"If {p}, then {q}.", c(np_)], c(nq), False),
    }[form]


QUESTIONS = ["Which conclusion follows necessarily?", "What can be validly concluded?", "Which statement must be true?"]


def mp_mt(r, d, leaf, form):
    pair = r.choice(phrase_pool(r, d, CPAIRS))
    p, q, np_, nq = pair
    style = "std" if d == 1 else r.choice(list(STYLES))
    cond = STYLES[style](p, q)
    fact, concl, _ = arg(form, pair)
    fact = fact[1]
    premises = [cond, fact]
    extra = None
    if d == 3:
        pos, neg = r.choice([a for a in _inf.ATOMS if not ({a[0], a[1]} & {p, q, np_, nq})])
        extra = cap(r.choice([pos, neg])) + "."
        premises.append(extra)
    if d >= 2:
        r.shuffle(premises)
    abstract = {
        "modus ponens": ([lambda a, b: (not a) or b, lambda a, b: a], lambda a, b: b),
        "modus tollens": ([lambda a, b: (not a) or b, lambda a, b: not b], lambda a, b: not a),
    }[form]
    if not valid(*abstract):
        raise GenerationError("form table mismatch")
    if form == "modus ponens":
        wrongs = [
            (cap(nq) + ".", "That contradicts the conclusion that must follow."),
            (cap(np_) + ".", "The second premise says the opposite."),
        ]
        name, why = "modus ponens", "From “if p then q” and p, conclude q (modus ponens)."
    else:
        wrongs = [
            (cap(p) + ".", "That affirms the antecedent, which the premises do not support."),
            (cap(q) + ".", "The second premise says q is false."),
        ]
        name, why = "modus tollens", "From “if p then q” and not q, conclude not p (modus tollens)."
    if extra:
        wrongs[1] = (
            extra if extra not in (concl,) else wrongs[1][0],
            "This is a separate fact; it is not a consequence of the other statements.",
        )
    wrongs.append(("No conclusion follows.", f"{cap(name)} always allows the conclusion."))
    stem = f"Premises: {' '.join(premises)} " + (QUESTIONS[0] if d == 1 else r.choice(QUESTIONS))
    return mk(leaf, d, stem, concl, wrongs, why + (STYLE_NOTE[style] and " " + STYLE_NOTE[style].strip()), show=str)


@fam(AV, "Modus ponens", concept="Modus ponens", tip="If p then q; p is true; therefore q.")
def a_mp(r, d, leaf):
    return mp_mt(r, d, leaf, "modus ponens")


@fam(AV, "Modus tollens", concept="Modus tollens", tip="If p then q; q is false; therefore p is false.")
def a_mt(r, d, leaf):
    return mp_mt(r, d, leaf, "modus tollens")


LABEL = {
    "modus ponens": "Valid (modus ponens)",
    "modus tollens": "Valid (modus tollens)",
    "affirming the consequent": "Invalid (affirming the consequent)",
    "denying the antecedent": "Invalid (denying the antecedent)",
}


@fam(
    AV,
    "Valid and invalid arguments",
    concept="Validity",
    tip="An argument is valid if the conclusion must be true whenever the premises are true.",
)
def a_valid(r, d, leaf):
    form = r.choice(list(LABEL))
    pair = r.choice(CPAIRS)
    prem, concl, expect = arg(form, pair)
    # independent check by truth table over the abstract form
    abstract = {
        "modus ponens": ([lambda a, b: (not a) or b, lambda a, b: a], lambda a, b: b),
        "modus tollens": ([lambda a, b: (not a) or b, lambda a, b: not b], lambda a, b: not a),
        "affirming the consequent": ([lambda a, b: (not a) or b, lambda a, b: b], lambda a, b: a),
        "denying the antecedent": ([lambda a, b: (not a) or b, lambda a, b: not a], lambda a, b: not b),
    }
    if valid(*abstract[form]) != expect:
        raise GenerationError("form table mismatch")
    others = [LABEL[k] for k in LABEL if k != form]
    return mk(
        leaf,
        d,
        f"Premises: {' '.join(prem)} Conclusion: {concl} Which describes this argument?",
        LABEL[form],
        [(o, "This label does not match the pattern of the argument.") for o in others],
        f"The pattern is {form}, so the argument is {'valid' if expect else 'invalid'}.",
        show=str,
    )


CONCLUDE = ["Therefore", "Thus", "Hence", "So"]


@fam(
    AV,
    "Premises and conclusions",
    concept="Premises and conclusions",
    tip="The conclusion is the claim the premises support; it often follows words like therefore, thus, hence.",
)
def a_pc(r, d, leaf):
    pair = r.choice(CPAIRS)
    prem, concl, _ = arg(r.choice(["modus ponens", "modus tollens"]), pair)
    w = r.choice(CONCLUDE)
    text = f"{prem[0]} {prem[1]} {w}, {concl[0].lower() + concl[1:]}"
    return mk(
        leaf,
        d,
        f"“{text}” Which statement is the conclusion?",
        concl.rstrip("."),
        [(x.rstrip("."), "This is a premise, offered as support.") for x in prem]
        + [("None of the statements", "The sentence after “" + w.lower() + "” is the conclusion.")],
        f"The sentence after “{w}” is the conclusion; the others are premises.",
        show=str,
    )


TRIPLES = [
    ("mangoes", "fruits", "plants"),
    ("clerks", "employees", "workers"),
    ("squares", "rectangles", "polygons"),
    ("dogs", "mammals", "animals"),
    ("nurses", "health workers", "professionals"),
    ("tricycles", "vehicles", "machines"),
    ("sonnets", "poems", "literary works"),
    ("sedans", "cars", "vehicles"),
    ("roses", "flowers", "plants"),
    ("typhoons", "storms", "weather events"),
    ("auditors", "accountants", "finance staff"),
    ("laptops", "computers", "electronic devices"),
    ("carabaos", "farm animals", "animals"),
    ("mayors", "local officials", "public servants"),
]


@fam(
    AV,
    "Syllogisms",
    concept="Categorical syllogism",
    tip="Chain the categories: All S are M and all M are P, so all S are P. Check each conclusion against the premises only.",
)
def a_syl(r, d, leaf):
    if d == 3:
        return _syl_engine(r, d, leaf)
    s, m, p = r.choice(TRIPLES)
    form = r.choice(["Barbara", "Celarent"] if d == 1 else ["Barbara", "Darii"])
    if form == "Barbara":
        prem = f"All {s} are {m}. All {m} are {p}."
        ans = f"All {s} are {p}."
        wr = [
            (
                f"All {p} are {s}.",
                "This reverses the chain; the premises do not say all of the larger group belong to the smaller.",
            ),
            (f"All {m} are {s}.", "This reverses the first premise."),
            (f"No {s} are {p}.", "This contradicts the premises."),
        ]
    elif form == "Darii":
        prem = f"All {m} are {p}. Some {s} are {m}."
        ans = f"Some {s} are {p}."
        wr = [
            (
                f"All {s} are {p}.",
                "Only some of the first group are linked to the middle group, so “all” is too strong.",
            ),
            (f"No {s} are {p}.", "This contradicts the premises."),
            (f"Some {s} are not {p}.", "This contradicts the premises."),
        ]
    else:
        prem = f"No {m} are {p}. All {s} are {m}."
        ans = f"No {s} are {p}."
        wr = [
            (f"All {s} are {p}.", "This contradicts the first premise."),
            (f"Some {s} are {p}.", "This contradicts the first premise."),
            (f"All {p} are {s}.", "Nothing in the premises supports this."),
        ]
    if r.random() < 0.5 and form == "Barbara":
        wr[0] = (f"Some {p} are not {s}.", "That may be true in real life, but it is not forced by these premises.")
    return mk(
        leaf,
        d,
        f"Premises: {prem} Which conclusion follows necessarily?",
        ans,
        wr,
        f"{form}: the premises chain the categories, so only “{ans}” is guaranteed.",
        show=str,
    )


def _syl_engine(r, d, leaf):
    """Difficulty 3: any pair of premises over unrelated groups; the answer may be that nothing follows."""
    S, M, P = r.sample(_inf.SYL_TERMS, 3)
    names = [S, M, P]
    for _ in range(200):
        f1, f2 = r.choice(_inf.FORMS), r.choice(_inf.FORMS)
        fig = r.choice([1, 2, 3, 4])
        p1 = (f1, 1, 2) if fig in (1, 3) else (f1, 2, 1)
        p2 = (f2, 0, 1) if fig in (1, 2) else (f2, 1, 0)
        valid_forms = [f for f in _inf.FORMS if _inf.entailed([p1, p2], f, 0, 2)]
        if len(valid_forms) <= 1:
            break
    else:
        raise GenerationError("no premises")
    texts = {f: _inf.stmt_text(f, S, P) for f in _inf.FORMS}
    prem = " ".join(_inf.stmt_text(f, names[x], names[y]) for f, x, y in (p1, p2))
    if valid_forms:
        f = valid_forms[0]
        wr = [
            (texts[g], "This is not true in every case that fits the premises.")
            for g in r.sample([g for g in _inf.FORMS if g != f], 2)
        ] + [(_inf.NONE_OPT, "A conclusion does follow.")]
        return mk(
            leaf,
            d,
            f"Premises: {prem} Which conclusion follows necessarily?",
            texts[f],
            wr,
            "It is true in every case the premises allow.",
            show=str,
        )
    wr = [(texts[g], "The premises allow a case where this is false.") for g in r.sample(_inf.FORMS, 3)]
    return mk(
        leaf,
        d,
        f"Premises: {prem} Which conclusion follows necessarily?",
        _inf.NONE_OPT,
        wr,
        "Each statement about the first and last group can fail in some case the premises allow.",
        show=str,
    )


FALLACIES = {
    "ad hominem": [
        "Rosa's proposal to cut paper use must be wrong because Rosa is always late to work.",
        "Don't trust Mr. {n}'s budget report; he failed at the last election.",
    ],
    "hasty generalization": [
        "Two clients at the counter were rude, so all clients are rude.",
        "{n} met one careless clerk and concluded that everyone in that office is careless.",
    ],
    "false dilemma": [
        "Either we approve this plan completely, or the whole office fails.",
        "You are either with {n}'s team or against the agency.",
    ],
    "circular reasoning": [
        "The policy is right because it is the correct policy to follow.",
        "{n} is honest because {n} always tells the truth.",
    ],
    "appeal to authority": [
        "The movie star says this supplement cures colds, so it must work.",
        "A famous singer says this tax plan is best, so it must be.",
    ],
    "bandwagon": [
        "Everyone is switching to this app, so it must be the best one.",
        "All the other offices use this form, so it must be correct.",
    ],
    "affirming the consequent": [
        "If the pump is broken, the floor is wet. The floor is wet. So the pump is broken.",
        "If it rains, the court is wet. The court is wet. Therefore it rained.",
    ],
    "denying the antecedent": [
        "If the form is signed, it is accepted. The form is not signed. So it is not accepted... because a signed form is the only way, assumed without any rule saying so.",
        "If it rains, the court is wet. It did not rain. So the court is not wet.",
    ],
}


@fam(
    AV,
    "Logical fallacies",
    concept="Logical fallacy",
    tip="A fallacy is an error in reasoning. Name the pattern: attacking the person, one sample, only two choices, going in a circle, famous voice, or popularity.",
)
def a_fallacy(r, d, leaf):
    names = ["Dela Cruz", "Reyes", "Santos", "Garcia"]
    k = r.choice(list(FALLACIES))
    text = r.choice(FALLACIES[k]).format(n=r.choice(names))
    others = r.sample([x for x in FALLACIES if x != k], 3)
    return mk(
        leaf,
        d,
        f"“{text}” Which fallacy is committed?",
        k,
        [(o, "The argument does not follow this pattern.") for o in others],
        f"This is {k}.",
        show=str,
    )
