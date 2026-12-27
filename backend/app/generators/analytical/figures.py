"""C3 figure problems. Figures are drawn by the frontend from a small spec: shape, count, shading, rotation, mirror.

A figure is a dict {s, n, f, r, m}. Rotation r is clockwise in degrees and is applied after the mirror m (a left-right flip),
exactly as the renderer does it. Only the flag, triangle and pentagon are used where rotation must be visible, and only the flag
where a mirror image must be visible. `vkey` is the visual identity of a figure: two figures with the same key look the same, so a
question never offers two options with one key.
"""

import json

from app.generators.base import GenerationError, QuestionDraft
from app.generators.numerical.helpers import fam

C = "C3"


def ffam(*names, concept, tip):
    """Registers a figure family. A draw that cannot give four distinct, unambiguous options is simply drawn again."""

    def deco(fn):
        def wrapped(r, d, leaf):
            for _ in range(60):
                try:
                    return fn(r, d, leaf)
                except GenerationError:
                    continue
            raise GenerationError(f"{fn.__name__}: no valid draw")

        wrapped.__name__ = fn.__name__
        return fam(C, *names, concept=concept, tip=tip)(wrapped)

    return deco


CYCLE = ["square", "triangle", "circle", "diamond", "pentagon", "hexagon"]
TURNABLE = ["flag", "triangle", "pentagon"]
NAMES = {
    "square": "square",
    "triangle": "triangle",
    "circle": "circle",
    "diamond": "diamond",
    "pentagon": "pentagon",
    "hexagon": "hexagon",
    "flag": "flag",
}


def fig(s="square", n=1, f=0, r=0, m=0) -> dict:
    return {"s": s, "n": n, "f": f, "r": r % 360, "m": m}


def spec(g: dict) -> str:
    o = {"s": g["s"]}
    if g["n"] > 1:
        o["n"] = g["n"]
    o["f"] = g["f"]
    if g["r"] % 360:
        o["r"] = g["r"] % 360
    if g["m"]:
        o["m"] = 1
    return "fig:" + json.dumps(o, separators=(",", ":"))


def vkey(g: dict):
    r, m = g["r"] % 360, g["m"]
    if g["s"] == "flag":
        return ("flag", g["n"], g["f"], m, r)
    if g["s"] in ("triangle", "pentagon"):
        return (g["s"], g["n"], g["f"], r)  # mirror is invisible: they are left-right symmetric
    return (g["s"], g["n"], g["f"])  # rotation is invisible for the other shapes in this module


# --- the flag's eight orientations (a mirror state m and a clockwise turn r) ---------------------------------------
def turn(g, a):
    return {**g, "r": (g["r"] + a) % 360}


def flip_lr(g):
    return {**g, "m": g["m"] ^ 1, "r": (-g["r"]) % 360}


def flip_tb(g):
    return {**g, "m": g["m"] ^ 1, "r": (180 - g["r"]) % 360}


def describe_orient(g) -> str:
    m, r = g["m"], g["r"] % 360
    if not m:
        return "unchanged" if r == 0 else f"turned {r}° clockwise"
    base = {0: "reflected left to right", 180: "reflected top to bottom"}
    if r in base:
        return base[r]
    return f"reflected left to right, then turned {r}° clockwise"


def describe(g) -> str:
    bits = []
    if g["n"] > 1:
        bits.append(f"{g['n']}")
    bits.append("shaded" if g["f"] else "unshaded")
    bits.append(NAMES[g["s"]] + ("s" if g["n"] > 1 else ""))
    base = " ".join(bits)
    if g["s"] in TURNABLE and (g["r"] % 360 or g["m"]):
        base += f" ({describe_orient(g)})"
    return base


def figq(leaf, d, stem, figs, ans, wrongs, why, reason, *, concept, tip, cols=None) -> QuestionDraft:
    """Builds a question whose options are figures. `wrongs` is an ordered list of candidate figures."""
    keys = {vkey(ans)}
    opts = [(spec(ans), why)]
    for w in wrongs:
        if vkey(w) not in keys and len(opts) < 4:
            keys.add(vkey(w))
            opts.append((spec(w), reason(w)))
    if len(opts) < 4:
        raise GenerationError("not enough visually distinct options")
    return QuestionDraft(
        leaf_key=leaf,
        difficulty=d,
        stem=stem,
        options=[o[0] for o in opts],
        answer=0,
        explanations=[o[1] for o in opts],
        extra=({"figs": figs, **({"cols": cols} if cols else {})} if figs else {}),
        concept=concept,
        tip=tip,
    )


def textq(leaf, d, stem, ans, wrongs, why, *, concept, tip, figs=None, reasons=None) -> QuestionDraft:
    seen = {ans}
    opts = [(ans, why)]
    for _i, w in enumerate(wrongs):
        if w not in seen and len(opts) < 4:
            seen.add(w)
            opts.append((w, (reasons or {}).get(w) or f"This is not correct; the right answer is {ans}."))
    if len(opts) < 4:
        raise GenerationError("not enough distinct options")
    return QuestionDraft(
        leaf_key=leaf,
        difficulty=d,
        stem=stem,
        options=[o[0] for o in opts],
        answer=0,
        explanations=[o[1] for o in opts],
        extra={"figs": figs} if figs else {},
        concept=concept,
        tip=tip,
    )


def other_orients(base, ans):
    """All eight orientations of the flag-like figure, nearest first, excluding the answer."""
    out = []
    for m in (ans["m"], ans["m"] ^ 1):
        for r in (0, 90, 180, 270):
            out.append({**base, "m": m, "r": r})
    return [o for o in out if vkey(o) != vkey(ans)]


def wrong_reason(g):
    return (
        f"This figure is {describe_orient(g)}, which is not what the question asks for."
        if g["s"] == "flag"
        else f"This figure is {describe_orient(g)}."
    )


# ================================================================== rotations
ROT_T = "Turn the figure in your head one quarter at a time: 90° clockwise moves the top to the right."


@ffam("Rotations", concept="Rotation of figures", tip=ROT_T)
def rot_which(r, d, leaf):
    s = r.choice(TURNABLE if d > 1 else ["flag"])
    base = fig(s, n=r.randint(1, 3), f=r.choice([0, 1]))
    if d == 1:
        a, word = r.choice([(90, "90° clockwise"), (180, "180°"), (270, "270° clockwise")])
    elif d == 2:
        a, word = r.choice(
            [
                (90, "90° clockwise"),
                (270, "90° counterclockwise"),
                (180, "180°"),
                (270, "270° clockwise"),
                (90, "270° counterclockwise"),
            ]
        )
    else:
        steps = [r.choice([90, 180, 270]) for _ in range(3)]
        while sum(steps) % 360 == 0:
            steps = [r.choice([90, 180, 270]) for _ in range(3)]
        a = sum(steps) % 360
        txt = []
        for x in steps:
            txt.append({90: "90° clockwise", 180: "180°", 270: "90° counterclockwise"}[x])
        word = ", then ".join(txt)
        # a quarter-turn counterclockwise is +270 clockwise
    ans = turn(base, a)
    wrongs = (
        [turn(base, x) for x in (90, 180, 270)] + [flip_lr(ans)]
        if s == "flag"
        else [turn(base, x) for x in (90, 180, 270, 0)]
    )
    if d == 3:
        wrongs = [
            turn(base, sum(steps) % 360 + 180),
            turn(base, (steps[0] + steps[1]) % 360),
            turn(base, steps[0]),
        ] + wrongs
    why = f"{word} is a net turn of {a}° clockwise, so the figure ends up {describe_orient(ans)}."
    return figq(
        leaf,
        d,
        f"Which figure shows the first figure rotated {word}?",
        [spec(base)],
        ans,
        wrongs,
        why,
        lambda w: f"This is the figure {describe_orient(w)}, not a net turn of {a}° clockwise.",
        concept="Rotation of figures",
        tip=ROT_T,
    )


@ffam("Rotations", concept="Rotation of figures", tip=ROT_T)
def rot_degrees(r, d, leaf):
    s = r.choice(["flag"] if d == 1 else TURNABLE)
    base = fig(s, n=r.randint(1, 3), f=r.choice([0, 1]))
    a = r.choice([90, 180, 270])
    after = turn(base, a)
    opts = ["90°", "180°", "270°"]
    last = "None of these: it was only reflected" if s == "flag" else "45°"
    return textq(
        leaf,
        d,
        "By how many degrees clockwise was the first figure turned to give the second?",
        f"{a}°",
        [o for o in opts if o != f"{a}°"] + [last],
        f"Each quarter-turn clockwise moves the top of the figure towards the right; this figure is turned {a}° clockwise.",
        concept="Rotation of figures",
        tip=ROT_T,
        figs=[spec(base), spec(after)],
    )


# ================================================================== reflections
REF_T = "A mirror image swaps the two sides of the mirror line. A left-right mirror keeps top and bottom; a top-bottom mirror keeps left and right."


@ffam("Reflections", concept="Reflection of figures", tip=REF_T)
def refl_which(r, d, leaf):
    base = fig("flag", n=r.randint(1, 3), f=r.choice([0, 1]), r=r.choice([0] if d == 1 else [0, 90, 180, 270]))
    axis = r.choice(["vertical", "horizontal"])
    ans = flip_lr(base) if axis == "vertical" else flip_tb(base)
    line = "a vertical line on its right" if axis == "vertical" else "a horizontal line below it"
    wrongs = [
        flip_tb(base) if axis == "vertical" else flip_lr(base),
        turn(base, 180),
        turn(base, 90),
        turn(base, 270),
        turn(flip_lr(base), 90),
    ]
    return figq(
        leaf,
        d,
        f"Which figure is the mirror image of the first figure in {line}?",
        [spec(base)],
        ans,
        wrongs,
        f"A mirror in {line} swaps {'left and right' if axis == 'vertical' else 'top and bottom'}; the result is {describe_orient(ans)} compared with the original.",
        lambda w: (
            "This is a rotation or the reflection in the other direction, not the mirror image asked for."
            if not w["m"]
            else "This is the reflection in the other direction."
        ),
        concept="Reflection of figures",
        tip=REF_T,
    )


@ffam("Reflections", concept="Reflection of figures", tip=REF_T)
def refl_line(r, d, leaf):
    base = fig("flag", n=r.randint(1, 3), f=r.choice([0, 1]))
    kinds = {
        "A vertical line": flip_lr(base),
        "A horizontal line": flip_tb(base),
        "Both: it is a half-turn": turn(base, 180),
        "Neither: it is a quarter-turn": turn(base, r.choice([90, 270])),
    }
    ans = r.choice(list(kinds)) if d > 1 else r.choice(["A vertical line", "A horizontal line"])
    why = {
        "A vertical line": "Left and right are swapped while top and bottom stay put.",
        "A horizontal line": "Top and bottom are swapped while left and right stay put.",
        "Both: it is a half-turn": "Reflecting in both lines gives the same picture as a 180° turn.",
        "Neither: it is a quarter-turn": "A quarter-turn is a rotation; no mirror line gives it.",
    }[ans]
    return textq(
        leaf,
        d,
        "The second figure is related to the first by a reflection or turn. Which mirror line gives it?",
        ans,
        [k for k in kinds if k != ans],
        why,
        concept="Reflection of figures",
        tip=REF_T,
        figs=[spec(base), spec(kinds[ans])],
    )


LETTER = {
    ("b", "vertical"): "d",
    ("d", "vertical"): "b",
    ("p", "vertical"): "q",
    ("q", "vertical"): "p",
    ("b", "horizontal"): "p",
    ("p", "horizontal"): "b",
    ("d", "horizontal"): "q",
    ("q", "horizontal"): "d",
}


@ffam("Reflections", concept="Reflection of letters", tip=REF_T)
def refl_letter(r, d, leaf):
    (ch, axis) = r.choice(sorted(LETTER))
    ans = LETTER[(ch, axis)]
    line = (
        "a vertical mirror (left and right swapped)"
        if axis == "vertical"
        else "a horizontal mirror (top and bottom swapped)"
    )
    return textq(
        leaf,
        d,
        f"The lowercase letter “{ch}” is placed in front of {line}. Which letter appears in the mirror?",
        ans,
        [x for x in "bdpq" if x != ans],
        f"Swapping {'left and right' if axis == 'vertical' else 'top and bottom'} turns “{ch}” into “{ans}”.",
        concept="Reflection of letters",
        tip=REF_T,
    )


# ================================================================== symmetry (text facts; the tables are independent of the generator)
LINES = {
    "square": 4,
    "rectangle (not a square)": 2,
    "equilateral triangle": 3,
    "isosceles triangle (not equilateral)": 1,
    "scalene triangle": 0,
    "regular pentagon": 5,
    "regular hexagon": 6,
    "regular octagon": 8,
    "rhombus (not a square)": 2,
    "parallelogram (not a rectangle or rhombus)": 0,
    "kite (not a rhombus)": 1,
    "isosceles trapezoid": 1,
}
ROT_ORDER = {
    "square": 4,
    "rectangle (not a square)": 2,
    "equilateral triangle": 3,
    "regular pentagon": 5,
    "regular hexagon": 6,
    "rhombus (not a square)": 2,
    "parallelogram (not a rectangle or rhombus)": 2,
    "regular octagon": 8,
}
# Sans-serif capital letters with a vertical axis and/or a horizontal axis. Letters whose symmetry depends on the font
# (B and E have a smaller top half in many fonts; I, K, N, S and Z are ambiguous) are left out of every option.
VERT = set("AHMOTUVWXY")
HORIZ = set("CDHOX")
AMBIGUOUS = set("BEIKNSZ")
POOL = set("ACDFGHJLMOPQRTUVWXY")
SYM_T = "Fold the shape in your mind: if the two halves match exactly along a fold, that fold is a line of symmetry."


@ffam("Symmetry", concept="Lines of symmetry", tip=SYM_T)
def sym_lines(r, d, leaf):
    pool = (
        list(LINES)
        if d > 1
        else [
            "square",
            "rectangle (not a square)",
            "equilateral triangle",
            "regular pentagon",
            "regular hexagon",
            "scalene triangle",
        ]
    )
    name = r.choice(pool)
    ans = LINES[name]
    wr = [str(x) for x in (0, 1, 2, 3, 4, 5, 6) if x != ans]
    r.shuffle(wr)
    return textq(
        leaf,
        d,
        f"How many lines of symmetry does a {name} have?",
        str(ans),
        wr,
        f"A {name} has {ans} line{'s' if ans != 1 else ''} of symmetry.",
        concept="Lines of symmetry",
        tip=SYM_T,
    )


@ffam(
    "Symmetry",
    concept="Rotational symmetry",
    tip="Count how many times the shape fits onto itself during one full turn.",
)
def sym_order(r, d, leaf):
    name = r.choice(list(ROT_ORDER))
    ans = ROT_ORDER[name]
    return textq(
        leaf,
        d,
        f"A {name} is turned through one full 360° turn about its centre. How many times (counting the start) does it look exactly the same?",
        str(ans),
        r.sample([str(x) for x in (1, 2, 3, 4, 5, 6, 8) if x != ans], 3),
        f"A {name} fits onto itself {ans} times in a full turn (its order of rotational symmetry is {ans}).",
        concept="Rotational symmetry",
        tip="Count how many times the shape fits onto itself during one full turn.",
    )


@ffam("Symmetry", concept="Symmetry of letters", tip="Test the letter against a vertical fold and a horizontal fold.")
def sym_letters(r, d, leaf):
    kind = r.choice(["both", "vertical only", "horizontal only"] if d > 1 else ["vertical", "horizontal"])
    want = {
        "both": VERT & HORIZ,
        "vertical only": VERT - HORIZ,
        "horizontal only": HORIZ - VERT,
        "vertical": VERT,
        "horizontal": HORIZ,
    }[kind]
    if kind in ("vertical", "horizontal"):
        key = VERT if kind == "vertical" else HORIZ
        a = r.choice(sorted(key))
        others = sorted(POOL - key)
        wrong = r.sample(others, 3)
        stem = f"Which capital letter has a {kind} line of symmetry?"
        why = f"{a} looks the same on both sides of a {kind} fold."
        return textq(
            leaf,
            d,
            stem,
            a,
            wrong,
            why,
            concept="Symmetry of letters",
            tip="Test the letter against a vertical fold and a horizontal fold.",
        )
    a = r.choice(sorted(want))
    wrong = r.sample(sorted(POOL - want), 3)
    stem = f"Which capital letter has {'both a vertical and a horizontal line of symmetry' if kind == 'both' else 'a ' + kind.split()[0] + ' line of symmetry but not a ' + ('horizontal' if kind.startswith('vertical') else 'vertical') + ' one'}?"
    return textq(
        leaf,
        d,
        stem,
        a,
        wrong,
        f"{a}: vertical {'yes' if a in VERT else 'no'}, horizontal {'yes' if a in HORIZ else 'no'}.",
        concept="Symmetry of letters",
        tip="Test the letter against a vertical fold and a horizontal fold.",
    )


# ================================================================== sequences of figures
SEQ_T = "Compare each figure with the one before it and write down what changed: shape, number, shading or turn."


def seq_rule(r, d, kinds=None):
    """Returns (list of figures of length 6, text of the rule). Position 5 is the answer."""
    base_shape = r.choice(CYCLE)
    kinds = kinds or (
        ["count", "shade", "shape"]
        if d == 1
        else ["count", "shade", "shape", "turn", "count+shade"]
        if d == 2
        else ["shape+shade", "count+shade", "turn+shade", "shape+count"]
    )
    k = r.choice(kinds)
    out = []
    cyc = r.sample(CYCLE, 3)
    for i in range(6):
        if k == "count":
            out.append(fig(base_shape, n=i + 1))
            rule = "one more shape is added each time"
        elif k == "shade":
            out.append(fig(base_shape, f=i % 2))
            rule = "the shading alternates each time"
        elif k == "shape":
            out.append(fig(cyc[i % 3]))
            rule = f"the shapes repeat in the order {', '.join(cyc)}"
        elif k == "turn":
            out.append(fig("flag", r=90 * i))
            rule = "the figure turns 90° clockwise each time"
        elif k == "count+shade":
            out.append(fig(base_shape, n=i + 1, f=i % 2))
            rule = "one shape is added each time and the shading alternates"
        elif k == "shape+shade":
            out.append(fig(cyc[i % 3], f=i % 2))
            rule = f"the shapes repeat in the order {', '.join(cyc)} while the shading alternates"
        elif k == "turn+shade":
            out.append(fig("triangle", f=i % 2, r=90 * i))
            rule = "the figure turns 90° clockwise each time while the shading alternates"
        else:
            out.append(fig(cyc[i % 3], n=1 + i % 3))
            rule = (
                f"the shapes repeat in the order {', '.join(cyc)} while the number of shapes goes 1, 2, 3 and repeats"
            )
    return out, rule, k


def _fits(vals):
    """True if the values follow a constant step, repeat every 2 figures, or (with five or more) repeat every 3."""
    n = len(vals)
    if n < 2:
        return True
    ints = all(isinstance(v, int) for v in vals)
    step = (
        all(vals[i + 1] - vals[i] == vals[1] - vals[0] for i in range(n - 1))
        if ints
        else all(a == b for a, b in zip(vals, vals[1:], strict=False))
    )
    return (
        step
        or all(vals[i] == vals[i - 2] for i in range(2, n))
        or (n >= 5 and all(vals[i] == vals[i - 3] for i in range(3, n)))
    )


def _turn_fits(vals):
    return all((vals[i + 1] - vals[i]) % 360 == (vals[1] - vals[0]) % 360 for i in range(len(vals) - 1)) or _fits(vals)


def sequence_fits(figs):
    """Does every attribute of the row (count, shading, shape, turn) follow a simple rule? A distractor must make this false."""
    return (
        all(_fits([g[k] for g in figs]) for k in ("n", "f"))
        and _fits([g["s"] for g in figs])
        and _turn_fits([g["r"] for g in figs])
    )


def b_fits(figs):
    """The second pattern of an interleaved row: the same shape, with a simple rule for count and shading."""
    return len({g["s"] for g in figs}) == 1 and _fits([g["n"] for g in figs]) and _fits([g["f"] for g in figs])


UNIVERSE = [
    fig(sh, n, f, r)
    for sh in CYCLE + ["flag"]
    for n in range(1, 6)
    for f in (0, 1)
    for r in ((0, 90, 180, 270) if sh in TURNABLE else (0,))
]


def fixable_positions(row):
    """Positions where some replacement figure makes the whole row follow a simple rule."""
    return [j for j in range(len(row)) if any(sequence_fits(row[:j] + [u] + row[j + 1 :]) for u in UNIVERSE)]


def single_slips(g, seq_k):
    outs = [
        {**g, "f": g["f"] ^ 1},
        {**g, "n": g["n"] + 1 if g["n"] < 5 else g["n"] - 1},
        {**g, "s": next(c for c in CYCLE if c != g["s"])},
        {**g, "r": (g["r"] + 90) % 360},
        {**g, "n": max(1, g["n"] - 1)},
    ]
    return outs


@ffam("Shape sequences", concept="Figure sequences", tip=SEQ_T)
def shape_seq(r, d, leaf):
    figs, rule, k = seq_rule(r, d)
    ans = figs[4]
    wrongs = single_slips(ans, k) + [figs[3], figs[2]]
    if k == "turn":
        wrongs = [turn(ans, 90), turn(ans, 180), turn(ans, 270)] + wrongs
    wrongs = [w for w in wrongs if not sequence_fits(figs[:4] + [w])]
    return figq(
        leaf,
        d,
        "Which figure comes next in the sequence?",
        [spec(x) for x in figs[:4]] + ["?"],
        ans,
        wrongs,
        f"In this sequence {rule}, so the next figure is a {describe(ans)}.",
        lambda w: f"This figure ({describe(w)}) breaks the rule: {rule}.",
        concept="Figure sequences",
        tip=SEQ_T,
    )


# ================================================================== pattern recognition
PAT_T = "If the sequence seems irregular, look at every second figure; two patterns may be taking turns."


@ffam("Pattern recognition", concept="Interleaved figure patterns", tip=PAT_T)
def pat_interleaved(r, d, leaf):
    shapes = r.sample(["square", "triangle", "circle", "diamond"], 2)
    a = [fig(shapes[0], n=i + 1) for i in range(3)]
    if d == 1:
        b = [fig(shapes[1], f=i % 2) for i in range(3)]
        rule_b = f"the {shapes[1]}s alternate between unshaded and shaded"
    else:
        b = [fig(shapes[1], n=3 - i, f=1) for i in range(3)]
        rule_b = f"the shaded {shapes[1]}s lose one shape each time"
    seq = [x for p in zip(a, b, strict=False) for x in p]  # a1 b1 a2 b2 a3 b3
    ans = seq[5]
    wrongs = [w for w in single_slips(ans, "") + [seq[4], seq[3]] if not b_fits([seq[1], seq[3], w])]
    return figq(
        leaf,
        d,
        "Two patterns take turns in this sequence. Which figure comes next?",
        [spec(x) for x in seq[:5]] + ["?"],
        ans,
        wrongs,
        f"Every other figure follows its own rule: the {shapes[0]}s gain one shape each time and {rule_b}. The next figure is a {describe(ans)}.",
        lambda w: f"This ({describe(w)}) follows neither of the two interleaved rules.",
        concept="Interleaved figure patterns",
        tip=PAT_T,
    )


@ffam(
    "Pattern recognition",
    concept="Missing figure in a pattern",
    tip="Check the figures on both sides of the gap; the missing one must fit the same rule.",
)
def pat_middle(r, d, leaf):
    figs, rule, k = seq_rule(r, max(d, 2))
    i = r.choice([1, 2, 3])
    ans = figs[i]
    shown = [spec(x) if j != i else "?" for j, x in enumerate(figs[:5])]
    wrongs = [
        w
        for w in single_slips(ans, k) + [figs[i - 1], figs[i + 1]]
        if not sequence_fits([w if j == i else x for j, x in enumerate(figs[:5])])
    ]
    return figq(
        leaf,
        d,
        "Which figure is missing from the pattern?",
        shown,
        ans,
        wrongs,
        f"In this pattern {rule}, so the missing figure is a {describe(ans)}.",
        lambda w: f"This ({describe(w)}) does not fit the rule: {rule}.",
        concept="Missing figure in a pattern",
        tip="Check the figures on both sides of the gap; the missing one must fit the same rule.",
    )


@ffam(
    "Pattern recognition",
    concept="Spotting the figure that breaks a pattern",
    tip="Find the rule from the figures that agree, then see which one disagrees.",
)
def pat_breaker(r, d, leaf):
    # only progressions whose rule is fixed by the figures that agree (a plain alternation could be read two ways)
    figs, rule, k = seq_rule(r, 3, kinds=["count", "turn", "shape", "count+shade", "turn+shade", "shape+shade"])
    figs = figs[:5]
    i = r.randint(1, 4)
    g = figs[i]
    if k in ("count", "count+shade"):
        bad = {**g, "n": g["n"] + 1 if r.random() < 0.5 else max(1, g["n"] - 1)}
    elif k in ("turn", "turn+shade"):
        bad = turn(g, r.choice([90, 180]))
    else:
        bad = {**g, "s": r.choice([c for c in CYCLE if c != g["s"]])}
    if vkey(bad) == vkey(g):
        raise GenerationError("invisible change")
    shown = [x if j != i else bad for j, x in enumerate(figs)]
    if fixable_positions(shown) != [i]:
        raise GenerationError("the row could be read two ways")
    ordinal = ["first", "second", "third", "fourth", "fifth"]
    return textq(
        leaf,
        d,
        "One figure in this row does not follow the pattern. Which one is it?",
        f"The {ordinal[i]} figure",
        [f"The {ordinal[j]} figure" for j in range(5) if j != i],
        f"The row follows the rule that {rule}. The {ordinal[i]} figure should be a {describe(g)}, but a {describe(bad)} is shown.",
        concept="Spotting the figure that breaks a pattern",
        tip="Find the rule from the figures that agree, then see which one disagrees.",
        figs=[spec(x) for x in shown],
    )


# ================================================================== missing figures in a grid
GRID_T = "Look along each row and down each column for what stays the same and what changes."


@ffam("Missing figures", concept="Missing figure in a grid", tip=GRID_T)
def grid_latin(r, d, leaf):
    shapes = r.sample(["square", "triangle", "circle", "diamond", "pentagon"], 3)
    f_ = r.choice([0, 1])

    def cell(i, j):
        return fig(shapes[(i + j) % 3], n=j + 1 if d > 1 else 1, f=f_)

    grid = [[cell(i, j) for j in range(3)] for i in range(3)]
    ans = grid[2][2]
    wrongs = [grid[2][1], grid[1][2], {**ans, "f": ans["f"] ^ 1}] + [
        fig(s_, n=ans["n"], f=ans["f"]) for s_ in shapes if s_ != ans["s"]
    ]
    return figq(
        leaf,
        d,
        "Which figure completes the grid? Read the grid in rows of three.",
        [spec(grid[i][j]) if (i, j) != (2, 2) else "?" for i in range(3) for j in range(3)],
        ans,
        wrongs,
        f"Each row and each column uses every shape once{', and the number of shapes equals the column number' if d > 1 else ''}. The missing figure is a {describe(ans)}.",
        lambda w: f"This ({describe(w)}) repeats a figure already in its row or column, or has the wrong count.",
        concept="Missing figure in a grid",
        tip=GRID_T,
        cols=3,
    )


@ffam("Missing figures", concept="Missing figure in a grid", tip=GRID_T)
def grid_sum(r, d, leaf):
    s = r.sample(["square", "triangle", "circle", "diamond"], 3)
    rows = []
    for _i in range(3):
        a = r.randint(1, 3)
        b = r.randint(1, 5 - a if a < 4 else 1)
        rows.append((a, b, a + b))
    grid = [[fig(s[i], n=x) for x in rows[i]] for i in range(3)]
    ans = grid[2][2]
    wrongs = [
        {**ans, "n": ans["n"] + 1},
        {**ans, "n": max(1, ans["n"] - 1)},
        {**ans, "n": rows[2][0]},
        fig(s[1], n=ans["n"]),
        {**ans, "f": 1},
    ]
    return figq(
        leaf,
        d,
        "Which figure completes the grid? Read the grid in rows of three.",
        [spec(grid[i][j]) if (i, j) != (2, 2) else "?" for i in range(3) for j in range(3)],
        ans,
        wrongs,
        f"In each row the third figure has as many shapes as the first two together: {rows[2][0]} + {rows[2][1]} = {rows[2][2]}.",
        lambda w: (
            f"This figure has {w['n']} shape(s) or a different shading; the rule needs {rows[2][2]} unshaded {s[2]}s."
        ),
        concept="Missing figure in a grid",
        tip=GRID_T,
        cols=3,
    )


@ffam("Missing figures", concept="Missing figure in a grid", tip=GRID_T)
def grid_counts(r, d, leaf):
    """Each column has its own shape; every row and column holds one, two and three shapes."""
    s = r.sample(["square", "triangle", "circle", "diamond"], 3)
    f_ = r.choice([0, 1])
    grid = [[fig(s[j], n=(i + j) % 3 + 1, f=f_) for j in range(3)] for i in range(3)]
    ans = grid[2][2]
    wrongs = [{**ans, "n": n} for n in (1, 2, 3) if n != ans["n"]] + [
        grid[2][1],
        grid[1][2],
        {**ans, "f": ans["f"] ^ 1},
    ]
    return figq(
        leaf,
        d,
        "Which figure completes the grid? Read the grid in rows of three.",
        [spec(grid[i][j]) if (i, j) != (2, 2) else "?" for i in range(3) for j in range(3)],
        ans,
        wrongs,
        f"Each column has its own shape, and every row and column holds one, two and three shapes once. The missing figure shows {ans['n']} {ans['s']}{'s' if ans['n'] > 1 else ''}.",
        lambda w: f"This ({describe(w)}) repeats a count already in its row or column, or is the wrong shape.",
        concept="Missing figure in a grid",
        tip=GRID_T,
        cols=3,
    )


# ================================================================== classification
CLS_T = "Name the feature three figures share, then find the figure without it."


FEATS = {
    "shaded": lambda g: g["f"] == 1,
    "single": lambda g: g["n"] == 1,
    "pair": lambda g: g["n"] == 2,
    "triple": lambda g: g["n"] == 3,
    **{f"is {c}": (lambda g, c=c: g["s"] == c) for c in CYCLE},
}


def split_features(figs):
    """For each feature that splits four figures 3-1 or 1-3, returns the index of the lone figure."""
    out = {}
    for name, fn in FEATS.items():
        flags = [bool(fn(g)) for g in figs]
        t = sum(flags)
        if t in (1, 3):
            out[name] = flags.index(False) if t == 3 else flags.index(True)
    return out


def make_member(r, kind):
    if kind == "shaded":
        return fig(r.choice(CYCLE), n=r.randint(1, 3), f=1)
    if kind == "unshaded":
        return fig(r.choice(CYCLE), n=r.randint(1, 3), f=0)
    if kind == "pair":
        return fig(r.choice(CYCLE), n=2, f=r.choice([0, 1]))
    if kind == "circle":
        return fig("circle", n=r.randint(1, 3), f=r.choice([0, 1]))
    return fig(r.choice(CYCLE), n=1, f=r.choice([0, 1]))


def make_nonmember(r, kind):
    if kind == "shaded":
        return fig(r.choice(CYCLE), n=r.randint(1, 3), f=0)
    if kind == "unshaded":
        return fig(r.choice(CYCLE), n=r.randint(1, 3), f=1)
    if kind == "pair":
        return fig(r.choice(CYCLE), n=r.choice([1, 3]), f=r.choice([0, 1]))
    if kind == "circle":
        return fig(r.choice([s for s in CYCLE if s != "circle"]), n=r.randint(1, 3), f=r.choice([0, 1]))
    return fig(r.choice(CYCLE), n=r.choice([2, 3]), f=r.choice([0, 1]))


FEATURE_TEXT = {
    "shaded": "is shaded",
    "unshaded": "is unshaded",
    "pair": "has exactly two shapes",
    "circle": "is made of circles",
    "single": "has a single shape",
}
KIND_FEATS = {
    "shaded": lambda g: g["f"] == 1,
    "unshaded": lambda g: g["f"] == 0,
    "pair": lambda g: g["n"] == 2,
    "circle": lambda g: g["s"] == "circle",
    "single": lambda g: g["n"] == 1,
}


@ffam("Figure classification", concept="Odd figure out", tip=CLS_T)
def cls_odd(r, d, leaf):
    kind = r.choice(["shaded", "unshaded", "pair"] if d == 1 else ["shaded", "unshaded", "pair", "circle", "single"])
    for _ in range(60):
        members = [make_member(r, kind) for _ in range(3)]
        odd = make_nonmember(r, kind)
        figs = members + [odd]
        if len({vkey(x) for x in figs}) == 4 and all(lone == 3 for lone in split_features(figs).values()):
            break
    else:
        raise GenerationError("could not build an unambiguous row")
    order = list(range(4))
    r.shuffle(order)
    shown = [figs[i] for i in order]
    pos = order.index(3)
    # every feature that splits the row 3-1 (or 1-3) must point at the same figure, otherwise the question has two answers
    ordinal = ["first", "second", "third", "fourth"]
    return textq(
        leaf,
        d,
        "Which figure does not belong with the other three?",
        f"The {ordinal[pos]} figure",
        [f"The {ordinal[j]} figure" for j in range(4) if j != pos],
        f"Three of the figures each {FEATURE_TEXT[kind]}; the {ordinal[pos]} figure does not.",
        concept="Odd figure out",
        tip=CLS_T,
        figs=[spec(x) for x in shown],
    )


@ffam("Figure classification", concept="Which figure belongs to the group", tip=CLS_T)
def cls_group(r, d, leaf):
    kind = r.choice(["shaded", "unshaded", "pair", "circle", "single"])
    for _ in range(60):
        group = [make_member(r, kind) for _ in range(3)]
        ans = make_member(r, kind)
        shared = [fn for fn in FEATS.values() if all(fn(g) for g in group)] + [KIND_FEATS[kind]]
        if all(fn(ans) for fn in shared) and len({vkey(x) for x in group + [ans]}) == 4:
            break
    else:
        raise GenerationError("answer must share every feature of the group")
    wrongs = [w for w in (make_nonmember(r, kind) for _ in range(8)) if not all(fn(w) for fn in shared)]
    return figq(
        leaf,
        d,
        "All three figures in the group share one feature. Which of these figures belongs to the group?",
        [spec(x) for x in group],
        ans,
        wrongs,
        f"Every figure in the group {FEATURE_TEXT[kind]}, and so does this one.",
        lambda w: f"This ({describe(w)}) does not have the feature that the group shares.",
        concept="Which figure belongs to the group",
        tip=CLS_T,
    )


# ================================================================== analogies
ANA_T = "Describe what changes from the first figure to the second, then make the same change to the third."


def t_shade(g):
    return {**g, "f": g["f"] ^ 1}, "the shading is switched"


def t_more(g):
    return {**g, "n": g["n"] + 1}, "one more shape is added"


def t_turn(a):
    return lambda g: (turn(g, a), f"the figure is turned {a}° clockwise")


def t_mirror(g):
    return flip_lr(g), "the figure is reflected left to right"


def t_next(g):
    if g["s"] not in CYCLE:
        return g, "the shape does not change"
    i = CYCLE.index(g["s"])
    return {**g, "s": CYCLE[(i + 1) % len(CYCLE)]}, "the shape changes to the next one in the list " + ", ".join(CYCLE)


@ffam("Figure analogy", concept="Figure analogies", tip=ANA_T)
def fig_analogy(r, d, leaf):
    plain = [("shade", t_shade), ("more", t_more)]
    orient = [("turn90", t_turn(90)), ("turn180", t_turn(180)), ("mirror", t_mirror)]
    choices = plain if d == 1 else plain + orient + [("next", t_next)]
    name, op = r.choice(choices)
    if name in ("turn90", "turn180", "mirror"):
        a = fig("flag", f=r.choice([0, 1]), r=r.choice([0, 90, 180, 270]))
        c = fig("flag", f=a["f"] ^ 1, r=r.choice([0, 90, 180, 270]))
    else:
        s1, s2 = r.sample(CYCLE, 2)
        a = fig(s1, n=r.randint(1, 3), f=r.choice([0, 1]))
        c = fig(s2, n=r.randint(1, 3), f=r.choice([0, 1]))
    b, what = op(a)
    ans, _ = op(c)
    if ans["n"] > 5 or b["n"] > 5:
        raise GenerationError("too many shapes")
    wrongs = [c, t_shade(c)[0], t_more(c)[0], turn(c, 90), flip_lr(c), op(ans)[0], t_next(c)[0]]
    return figq(
        leaf,
        d,
        "The first figure is to the second as the third is to which figure?",
        [spec(a), spec(b), spec(c), "?"],
        ans,
        wrongs,
        f"From the first figure to the second, {what}. Doing the same to the third gives a {describe(ans)}.",
        lambda w: f"This ({describe(w)}) does not apply the change ({what}) to the third figure exactly once.",
        concept="Figure analogies",
        tip=ANA_T,
    )


# ================================================================== spatial relationships (text)
DIRS = ["north", "east", "south", "west"]
SPA_T = "Draw a small sketch: spatial puzzles are much easier on paper."


@ffam("Spatial relationships", concept="Direction and turns", tip=SPA_T)
def spa_turns(r, d, leaf):
    start = r.randrange(4)
    k = {1: 2, 2: 3, 3: 5}[d]
    turns = [r.choice([("right", 1), ("left", -1)]) for _ in range(k)]
    if d >= 2 and r.random() < 0.4:
        turns[r.randrange(k)] = ("around", 2)
    end = start
    parts = []
    for t, v in turns:
        end = (end + v) % 4
        parts.append("turns right" if t == "right" else "turns left" if t == "left" else "turns around")
    ans = DIRS[end]
    return textq(
        leaf,
        d,
        f"A person facing {DIRS[start]} {', then '.join(parts)}. Which direction is the person facing now?",
        ans,
        [x for x in DIRS if x != ans],
        f"Start facing {DIRS[start]}; each right turn moves one step clockwise on the compass, each left turn one step counterclockwise, and turning around moves two steps. The final direction is {ans}.",
        concept="Direction and turns",
        tip=SPA_T,
    )


@ffam("Spatial relationships", concept="Position in a row", tip=SPA_T)
def spa_row(r, d, leaf):
    names = r.sample(["Ana", "Ben", "Carla", "Dino", "Ella", "Felix", "Gina"], 4 + d)
    order = names[:]
    r.shuffle(order)
    i = r.randrange(1, len(order) - 1)
    mid = order[i]
    q = r.choice(["left", "right", "between"])
    if q == "left":
        stem = f"{len(order)} friends stand in a row from left to right: {', '.join(order)}. Who stands immediately to the left of {mid}?"
        ans, why = order[i - 1], f"Reading from the left, {order[i - 1]} comes just before {mid}."
        wrong = r.sample([x for x in order if x not in (ans, mid)], 3)
    elif q == "right":
        stem = f"{len(order)} friends stand in a row from left to right: {', '.join(order)}. Who stands immediately to the right of {mid}?"
        ans, why = order[i + 1], f"Reading from the left, {order[i + 1]} comes just after {mid}."
        wrong = r.sample([x for x in order if x not in (ans, mid)], 3)
    else:
        stem = f"{len(order)} friends stand in a row from left to right: {', '.join(order)}. How many people stand between {order[0]} and {order[-1]}?"
        ans, why = str(len(order) - 2), f"{len(order)} people minus the two at the ends leaves {len(order) - 2}."
        wrong = r.sample([str(x) for x in range(1, len(order) + 1) if str(x) != ans], 3)
    return textq(leaf, d, stem, ans, wrong, why, concept="Position in a row", tip=SPA_T)


@ffam("Spatial relationships", concept="Opposite faces of a die", tip="On a standard die, opposite faces add up to 7.")
def spa_die(r, d, leaf):
    top, front = r.sample(range(1, 7), 2)
    while top + front == 7:
        top, front = r.sample(range(1, 7), 2)
    what = r.choice(["bottom", "back"])
    ans = 7 - (top if what == "bottom" else front)
    return textq(
        leaf,
        d,
        f"On a standard die opposite faces add up to 7. A die shows {top} on top and {front} on the front face. What is on the {what} face?",
        str(ans),
        r.sample([str(x) for x in range(1, 7) if x != ans], 3),
        f"The {what} face is opposite the {'top' if what == 'bottom' else 'front'} face ({top if what == 'bottom' else front}), so it shows 7 − {top if what == 'bottom' else front} = {ans}.",
        concept="Opposite faces of a die",
        tip="On a standard die, opposite faces add up to 7.",
    )


# ================================================================== visual transformations (two or more steps)
VT_T = "Apply the steps one at a time, drawing the figure after each step."


def apply_step(g, st):
    if st == "turn90":
        return turn(g, 90)
    if st == "turn180":
        return turn(g, 180)
    if st == "turn270":
        return turn(g, 270)
    if st == "flip_lr":
        return flip_lr(g)
    if st == "flip_tb":
        return flip_tb(g)
    if st == "shade":
        return {**g, "f": g["f"] ^ 1}
    raise ValueError(st)


STEP_TEXT = {
    "turn90": "turn it 90° clockwise",
    "turn180": "turn it 180°",
    "turn270": "turn it 90° counterclockwise",
    "flip_lr": "reflect it left to right",
    "flip_tb": "reflect it top to bottom",
    "shade": "switch its shading",
}


@ffam("Visual transformations", concept="Several transformations in a row", tip=VT_T)
def vis_steps(r, d, leaf):
    k = {1: 2, 2: 2, 3: 3}[d]
    pool = ["turn90", "turn180", "turn270", "flip_lr", "flip_tb"] + (["shade"] if d > 1 else [])
    base = fig("flag", f=r.choice([0, 1]))
    steps = r.sample(pool, k)
    if not any(s_.startswith("flip") for s_ in steps) and d > 1:
        steps[r.randrange(k)] = r.choice(["flip_lr", "flip_tb"])
    g = base
    trail = [base]
    for st in steps:
        g = apply_step(g, st)
        trail.append(g)
    if vkey(g) == vkey(base):
        raise GenerationError("identity")
    wrongs = [trail[-2], trail[1], flip_lr(g), flip_tb(g), turn(g, 90), turn(g, 180)]
    text = ", then ".join(STEP_TEXT[s_] for s_ in steps)
    return figq(
        leaf,
        d,
        f"Start with the first figure and {text}. Which figure do you get?",
        [spec(base)],
        g,
        wrongs,
        "Step by step: "
        + "; ".join(f"after you {STEP_TEXT[s_]} it is {describe(t)}" for s_, t in zip(steps, trail[1:], strict=False))
        + ".",
        lambda w: f"This ({describe(w)}) misses a step or applies one in the wrong direction.",
        concept="Several transformations in a row",
        tip=VT_T,
    )
