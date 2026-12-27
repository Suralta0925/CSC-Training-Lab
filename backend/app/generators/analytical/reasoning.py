"""C4: critical reasoning.

Seven leaves are built from the hand-written arguments in reasoning_data.py (the role of each option is fixed by
which field it comes from). "Recognizing hidden premises" is rule-based: the missing premise is the one option
that makes the conclusion follow in every possible world, checked by enumeration.
"""

from __future__ import annotations

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk

from . import inference as I
from .reasoning_data import ARGS

C4 = "C4"


def cap(s):
    return s[0].upper() + s[1:]


def plain(conclusion):
    """'So the program ...' -> 'The program ...'"""
    return cap(conclusion[3:]) if conclusion.startswith("So ") else conclusion


def denial(a):
    return f"There is no connection between {a['x']} and {a['y']}."


def extreme(a):
    return f"Nothing other than {a['x']} can bring about {a['y']}."


def pick(r):
    return r.choice(ARGS)


def arg_text(r, d, a, lead=None):
    """The passage shown to the student, and the background sentence added at difficulty 3 (or None)."""
    lead = (
        lead
        or {
            1: "Read the argument.",
            2: r.choice(["Consider this argument.", "Study the following argument."]),
            3: "Read the passage.",
        }[d]
    )
    bg = r.choice([x for x in ARGS if x is not a])["irrelevant"] if d == 3 else None
    return f"{lead} {bg + ' ' if bg else ''}{a['premise']} {a['conclusion']}", bg


def irr(r, a, avoid=None):
    """A sentence that mentions neither key term: this argument's own, or another argument's."""
    pool = [a["irrelevant"]] + [x["irrelevant"] for x in ARGS if x is not a]
    return r.choice([p for p in pool if p != avoid])


# ------------------------------------------------------------------ 1. explicit versus implicit


@fam(
    C4,
    "Explicit versus implicit statements",
    concept="Explicit and implicit statements",
    tip="Explicit statements are written in the passage. Implicit ones are needed to make the passage work but are never written down.",
)
def explicit_implicit(r, d, k):
    a = pick(r)
    text, bg = arg_text(r, d, a)
    if d == 1:
        stem = f"{text} " + r.choice(
            [
                "Which statement is explicitly stated in the argument?",
                "Which of these is written outright in the argument?",
            ]
        )
        wrongs = [
            (a["bridge"], "This is needed by the argument but is never written in it."),
            (denial(a), "The argument does not say this."),
            (irr(r, a), "The argument does not say this."),
        ]
        return mk(
            k,
            d,
            stem,
            a["premise"] if r.random() < 0.5 else plain(a["conclusion"]),
            wrongs,
            "It appears in the passage itself.",
            show=str,
        )
    if d == 2:
        stated = {
            "explicit": r.choice([a["premise"], plain(a["conclusion"])]),
            "implicit": a["bridge"],
            "contradicts": denial(a),
            "unrelated": irr(r, a),
        }
        kind = r.choice(list(stated))
        stem = f'{text} How does the following statement relate to the argument? "{stated[kind]}"'
        labels = {
            "explicit": "Explicit: it is written in the argument.",
            "implicit": "Implicit: the argument needs it but does not state it.",
            "contradicts": "Neither: it contradicts the argument's reasoning.",
            "unrelated": "Neither: it has nothing to do with the argument.",
        }
        why = {
            "explicit": "The sentence is in the passage.",
            "implicit": "It is the link between premise and conclusion, and it is never stated.",
            "contradicts": "It denies the link the argument depends on.",
            "unrelated": "It does not touch the premise or the conclusion.",
        }
        wrongs = [(v, "That does not describe this statement.") for key, v in labels.items() if key != kind]
        return mk(k, d, stem, labels[kind], wrongs, why[kind], show=str)
    stem = f"{text} " + r.choice(
        [
            "Which statement is implied by the passage but never stated in it?",
            "Which unstated idea must the writer be taking for granted?",
        ]
    )
    wrongs = [
        (a["premise"], "This is stated outright."),
        (plain(a["conclusion"]), "This is stated outright."),
        (irr(r, a, bg), "The passage does not imply this."),
    ]
    return mk(
        k, d, stem, a["bridge"], wrongs, "The argument only works if this link holds, yet it is not written.", show=str
    )


# ------------------------------------------------------------------ 2. unstated assumptions


@fam(
    C4,
    "Unstated assumptions",
    concept="Unstated assumptions",
    tip="Look for the new idea in the conclusion that the premise never mentions. The assumption connects the two.",
)
def unstated(r, d, k):
    a = pick(r)
    text, bg = arg_text(r, d, a)
    stem = f"{text} " + r.choice(
        ["Which assumption does the argument rely on?", "The argument above assumes which of the following?"]
    )
    pool = {
        1: [
            (denial(a), "This contradicts the link the argument needs."),
            (irr(r, a, bg), "This has nothing to do with the link."),
            (extreme(a), "This is far stronger than the argument needs."),
        ],
        2: [
            (a["premise"], "This is stated in the argument, so it is not an unstated assumption."),
            (extreme(a), "This is far stronger than the argument needs."),
            (denial(a), "This contradicts the link the argument needs."),
        ],
        3: [
            (plain(a["conclusion"]), "This is the conclusion, not an assumption."),
            (extreme(a), "This is far stronger than the argument needs."),
            (a["premise"], "This is stated in the argument, so it is not an unstated assumption."),
        ],
    }[d]
    return mk(
        k,
        d,
        stem,
        a["bridge"],
        pool,
        "It connects the premise to the conclusion, and the argument does not state it.",
        show=str,
    )


# ------------------------------------------------------------------ 3. necessary assumptions


@fam(
    C4,
    "Necessary assumptions",
    concept="Necessary assumptions",
    tip="Negation test: if the assumption were false, would the argument collapse? If yes, it is necessary.",
)
def necessary(r, d, k):
    a = pick(r)
    text, bg = arg_text(r, d, a)
    stem = f"{text} " + r.choice(
        [
            "Which assumption is NECESSARY for the conclusion? (If it were false, the argument would fall apart.)",
            "Which statement must be true for this argument to hold? (Without it, the conclusion would not stand.)",
        ]
    )
    pool = {
        1: [
            (irr(r, a, bg), "The argument does not depend on this."),
            (denial(a), "This is the opposite of what the argument needs."),
            (extreme(a), "The argument does not need anything this strong."),
        ],
        2: [
            (a["strong"], "This is more than is needed. The argument could still work if this were not entirely true."),
            (irr(r, a, bg), "The argument does not depend on this."),
            (extreme(a), "The argument does not need anything this strong."),
        ],
        3: [
            (a["strong"], "This is more than is needed. The argument could still work if this were not entirely true."),
            (a["strengthen"], "This would help the argument, but the argument does not collapse without it."),
            (extreme(a), "The argument does not need anything this strong."),
        ],
    }[d]
    return mk(
        k,
        d,
        stem,
        a["bridge"],
        pool,
        "If this link were false, the premise would give no reason for the conclusion.",
        show=str,
    )


# ------------------------------------------------------------------ 4. sufficient assumptions


@fam(
    C4,
    "Sufficient assumptions",
    concept="Sufficient assumptions",
    tip="A sufficient assumption is strong enough that, with the premise, the conclusion MUST follow. It is usually a general rule with always, every or whenever.",
)
def sufficient(r, d, k):
    a = pick(r)
    text, bg = arg_text(r, d, a)
    stem = f"{text} " + r.choice(
        [
            "Which statement, if true, would be enough to guarantee the conclusion?",
            "Which statement, if added to the premise, would make the conclusion follow with certainty?",
        ]
    )
    pool = {
        1: [
            (irr(r, a, bg), "Even if true, this does not connect the premise to the conclusion."),
            (denial(a), "This works against the conclusion."),
            (a["bridge"], "This is needed, but on its own it does not guarantee the conclusion."),
        ],
        2: [
            (a["bridge"], "This is needed, but on its own it does not guarantee the conclusion."),
            (a["strengthen"], "This supports the argument but does not guarantee the conclusion."),
            (irr(r, a, bg), "Even if true, this does not connect the premise to the conclusion."),
        ],
        3: [
            (a["bridge"], "This is needed, but on its own it does not guarantee the conclusion."),
            (a["strengthen"], "This supports the argument but does not guarantee the conclusion."),
            (a["sup"][0], "This only repeats part of the premise."),
        ],
    }[d]
    return mk(
        k,
        d,
        stem,
        a["strong"],
        pool,
        "A universal link plus the premise leaves no way for the conclusion to be false.",
        show=str,
    )


# ------------------------------------------------------------------ 5. evaluating arguments


@fam(
    C4,
    "Evaluating arguments",
    concept="Strengthening and weakening",
    tip="To weaken, attack the link between premise and conclusion. To strengthen, support that link. Facts that only repeat the premise do neither.",
)
def evaluating(r, d, k):
    a = pick(r)
    text, bg = arg_text(r, d, a)
    weaken = r.random() < 0.5
    ask = (
        r.choice(["most WEAKENS the argument", "casts the most doubt on the conclusion"])
        if weaken
        else r.choice(["most STRENGTHENS the argument", "gives the most support to the conclusion"])
    )
    stem = f"{text} Which statement, if true, {ask}?"
    right, wrong_kind = (a["weaken"], a["strengthen"]) if weaken else (a["strengthen"], a["weaken"])
    neutral = {1: irr(r, a, bg), 2: a["sup"][0], 3: a["sup"][1]}[d]
    other = irr(r, a, bg) if neutral not in (a["sup"][0], a["sup"][1]) else a["sup"][1 - a["sup"].index(neutral)]
    if other == neutral:
        other = a["sup"][0] if neutral != a["sup"][0] else a["sup"][1]
    wrongs = [
        (wrong_kind, "This does the opposite."),
        (neutral, "This neither supports nor attacks the link between premise and conclusion."),
        (other, "This neither supports nor attacks the link between premise and conclusion."),
    ]
    why = "It attacks the link the argument depends on." if weaken else "It supports the link the argument depends on."
    return mk(k, d, stem, right, wrongs, why, show=str)


# ------------------------------------------------------------------ 6. evidence versus assumptions


@fam(
    C4,
    "Distinguishing evidence from assumptions",
    concept="Evidence versus assumption",
    tip="Evidence is a fact the author offers. An assumption is a belief the author needs but does not prove. The conclusion is what the author wants you to accept.",
)
def evidence_assumption(r, d, k):
    a = pick(r)
    text, bg = arg_text(r, d, a)
    kind = r.choice(["evidence", "assumption", "conclusion"])
    filler = a["strong"] if d == 3 else irr(r, a, bg)
    if kind == "evidence":
        q, right, why = (
            r.choice(
                [
                    "Which statement is the EVIDENCE the author offers?",
                    "Which statement is a fact the author gives in support?",
                ]
            ),
            a["premise"],
            "It is a fact given in the passage in support of the conclusion.",
        )
        wrongs = [
            (a["bridge"], "This is assumed, not offered as evidence."),
            (plain(a["conclusion"]), "This is the claim the author wants accepted."),
            (filler, "This is not evidence given in the passage."),
        ]
    elif kind == "assumption":
        q, right, why = (
            r.choice(
                [
                    "Which statement is an ASSUMPTION the author needs but does not state?",
                    "Which statement does the author take for granted without proof?",
                ]
            ),
            a["bridge"],
            "It is the unstated link between the evidence and the conclusion.",
        )
        wrongs = [
            (a["premise"], "This is stated as evidence."),
            (plain(a["conclusion"]), "This is the conclusion."),
            ((a["strengthen"] if d == 3 else irr(r, a, bg)), "This is not what the argument depends on."),
        ]
    else:
        q, right, why = (
            r.choice(
                [
                    "Which statement is the author's CONCLUSION?",
                    "Which statement is the claim the author wants you to accept?",
                ]
            ),
            plain(a["conclusion"]),
            "It is the claim the rest of the passage is meant to support.",
        )
        wrongs = [
            (a["premise"], "This is the evidence offered."),
            (a["bridge"], "This is an unstated assumption."),
            (filler, "This is not in the passage."),
        ]
    return mk(k, d, f"{text} {q}", right, wrongs, why, show=str)


# ------------------------------------------------------------------ 7. unsupported claims


@fam(
    C4,
    "Identifying unsupported claims",
    concept="Unsupported claims",
    tip="A claim is supported only if the evidence given guarantees it. Claims about everyone, forever, or about causes the evidence never mentions go beyond it.",
)
def unsupported(r, d, k):
    a = pick(r)
    lead = {
        1: "A report states:",
        2: r.choice(["An official report states:", "A news item reports:"]),
        3: "A report states:",
    }[d]
    bg = r.choice([x for x in ARGS if x is not a])["irrelevant"] if d == 3 else None
    head = f"{bg + ' ' if bg else ''}{lead} {a['premise']}"
    if r.random() < 0.6:
        stem = f"{head} " + r.choice(
            [
                "Which of the following claims is NOT supported by the report?",
                "Which claim goes beyond what the report shows?",
            ]
        )
        wrongs = [
            (a["sup"][0], "The report states or directly implies this."),
            (a["sup"][1], "The report states or directly implies this."),
            (a["premise"], "This is exactly what the report states."),
        ]
        return mk(k, d, stem, a["over"], wrongs, "The report gives no evidence for such a broad claim.", show=str)
    right = r.choice(a["sup"])
    stem = f"{head} " + r.choice(
        [
            "Which of the following claims is supported by the report?",
            "Which claim can be drawn directly from the report?",
        ]
    )
    pool = [
        (a["over"], "The report gives no evidence for such a broad claim."),
        (denial(a), "The report does not say this."),
        (extreme(a), "The report does not say this."),
        (irr(r, a, bg), "The report does not say this."),
    ]
    r.shuffle(pool)
    return mk(k, d, stem, right, pool[:3], "The report states or directly implies it.", show=str)


# ------------------------------------------------------------------ 8. hidden premises (rule-based)

WORLDS = [(a, b) for a in (True, False) for b in (True, False)]  # (is in the group, has the property)


def constraint(kind):
    return {
        "ALL": lambda w: (not w[0]) or w[1],
        "NONE": lambda w: (not w[0]) or (not w[1]),
        "CONV": lambda w: (not w[1]) or w[0],
        "SOME": lambda w: True,
        "inA": lambda w: w[0],
        "notA": lambda w: not w[0],
        "hasB": lambda w: w[1],
        "notB": lambda w: not w[1],
        "OTHER": lambda w: True,
    }[kind]


def entails(premise_kinds, concl_kind):
    worlds = [w for w in WORLDS if all(constraint(p)(w) for p in premise_kinds)]
    return bool(worlds) and all(constraint(concl_kind)(w) for w in worlds)


@fam(
    C4,
    "Recognizing hidden premises",
    concept="Hidden premises",
    tip="Write the argument as premises plus a conclusion, then find the missing premise: the one that, once added, makes the conclusion follow every time.",
)
def hidden_premise(r, d, k):
    (art, grp), (p3, pbase) = r.choice(I.GROUPS), r.choice(I.PREDS)
    who = f"{r.choice(['Mr.', 'Ms.'])} {r.choice(I.SURNAMES)}"
    text = {
        "ALL": f"Every {grp} {p3}.",
        "NONE": f"No {grp} {p3}.",
        "CONV": f"Everyone who {p3} is {art}.",
        "SOME": f"At least one {grp} {p3}.",
        "inA": f"{who} is {art}.",
        "notA": f"{who} is not {art}.",
        "hasB": f"{who} {p3}.",
        "notB": f"{who} does not {pbase}.",
    }
    other = r.choice(
        [
            f"{who} arrived early at the office today.",
            f"{who} was born in the same province as the supervisor.",
            f"{who} has worked in the building for years.",
        ]
    )
    shapes = {
        1: ["fact_missing", "rule_missing"],
        2: ["fact_missing", "rule_missing", "rule_missing_no"],
        3: ["contra", "fact_missing_no", "rule_missing_no", "contra"],
    }[d]
    shape = r.choice(shapes)
    # (given premises, conclusion, hidden premise, other options)
    if shape == "fact_missing":
        given, concl, hidden, rest = ["ALL"], "hasB", "inA", ["notA", "SOME", "OTHER"]
    elif shape == "rule_missing":
        given, concl, hidden, rest = ["inA"], "hasB", "ALL", ["SOME", "CONV", "NONE"]
    elif shape == "rule_missing_no":
        given, concl, hidden, rest = ["inA"], "notB", "NONE", ["SOME", "ALL", "OTHER"]
    elif shape == "fact_missing_no":
        given, concl, hidden, rest = ["NONE"], "notB", "inA", ["notA", "hasB", "OTHER"]
    else:
        given, concl, hidden, rest = ["notB"], "notA", "ALL", ["CONV", "NONE", "SOME"]
    options = [hidden] + rest
    if not entails(given + [hidden], concl) or any(entails(given + [o], concl) for o in rest) or entails(given, concl):
        raise GenerationError("option set is not unique")
    t = lambda kind: other if kind == "OTHER" else text[kind]
    sentences = " ".join(text[g] for g in given)
    stem = f"Argument: {sentences} Therefore, {text[concl]} Which statement is the hidden premise that must be added for the conclusion to follow?"
    wrongs = [(t(o), "Even with this added, the conclusion still does not have to be true.") for o in rest]
    return mk(
        k,
        d,
        stem,
        t(hidden),
        wrongs,
        "With this added, the conclusion is true in every case the premises allow.",
        show=str,
    )
