"""C3 figure problems. Answers are checked against the renderer's own geometry, not against the generator's algebra."""

import json
import math
import random
import re

import pytest
from app.generators import analytical, numerical, registry
from app.generators.analytical import figures as F
from app.validators.question import validate

LEAVES = [
    "Shape sequences",
    "Pattern recognition",
    "Missing figures",
    "Figure classification",
    "Figure analogy",
    "Rotations",
    "Reflections",
    "Symmetry",
    "Spatial relationships",
    "Visual transformations",
]
KEYS = [f"C3/{n}" for n in LEAVES]


@pytest.fixture(scope="module", autouse=True)
def _register():
    registry.clear()
    numerical.register_all()
    analytical.register_all()
    yield
    registry.clear()


def gen(key, d, seed):
    r = random.Random(seed)
    return registry.get(key).generate(key, d, r).shuffled(r)


def drawn(key, d, n=80):
    out = []
    for s in range(n):
        try:
            out.append(gen(key, d, s * 11 + d))
        except F.GenerationError:
            continue
    return out


# ---------------------------------------------------------------- the renderer's geometry (frontend/src/components/Stimulus.tsx)
PTS = {
    "flag": [(18, 8), (46, 18), (26, 28), (26, 52), (18, 52)],
    "triangle": [(30, 8), (52, 46), (8, 46)],
    "pentagon": [(30, 7), (52, 23), (44, 50), (16, 50), (8, 23)],
}


def render(g):
    out = set()
    th = math.radians(g["r"])
    for x, y in PTS[g["s"]]:
        if g["m"]:
            x = 60 - x
        dx, dy = x - 30, y - 30
        out.add((round(30 + dx * math.cos(th) - dy * math.sin(th)), round(30 + dx * math.sin(th) + dy * math.cos(th))))
    return frozenset(out)


def lr(p):
    return frozenset((60 - x, y) for x, y in p)


def tb(p):
    return frozenset((x, 60 - y) for x, y in p)


def rot(p, a):
    th = math.radians(a)
    return frozenset(
        (
            round(30 + (x - 30) * math.cos(th) - (y - 30) * math.sin(th)),
            round(30 + (x - 30) * math.sin(th) + (y - 30) * math.cos(th)),
        )
        for x, y in p
    )


def parse(opt):
    return json.loads(opt[4:])


def as_fig(o):
    return F.fig(o["s"], o.get("n", 1), o.get("f", 0), o.get("r", 0), o.get("m", 0))


def correct_fig(q):
    return as_fig(parse(q.options[q.answer]))


def stem_fig(q, i=0):
    return as_fig(parse(q.extra["figs"][i]))


# ---------------------------------------------------------------- geometry of the algebra
@pytest.mark.parametrize("shape", ["flag", "triangle", "pentagon"])
def test_operations_match_the_renderer(shape):
    for m in (0, 1):
        for r in (0, 90, 180, 270):
            g = F.fig(shape, m=m, r=r)
            assert render(F.flip_lr(g)) == lr(render(g))
            assert render(F.flip_tb(g)) == tb(render(g))
            for a in (90, 180, 270):
                assert render(F.turn(g, a)) == rot(render(g), a)


@pytest.mark.parametrize("shape", ["flag", "triangle", "pentagon"])
def test_visual_key_equals_visual_identity(shape):
    states = [F.fig(shape, m=m, r=r) for m in (0, 1) for r in (0, 90, 180, 270)]
    for a in states:
        for b in states:
            assert (F.vkey(a) == F.vkey(b)) == (render(a) == render(b)), (a, b)


# ---------------------------------------------------------------- every figure leaf
@pytest.mark.parametrize("key", KEYS)
def test_questions_validate_and_options_look_different(key):
    n = 0
    for d in (1, 2, 3):
        for q in drawn(key, d):
            n += 1
            assert validate(q) == [], (key, q.stem)
            assert len(q.options) == 4 and 0 <= q.answer < 4
            if q.options[0].startswith("fig:"):
                keys = [F.vkey(as_fig(parse(o))) for o in q.options]
                assert len(set(keys)) == 4, (key, q.options)
            for f in q.extra.get("figs", []):
                assert f == "?" or f.startswith("fig:")
    assert n >= 150, (key, n)


@pytest.mark.parametrize("key", KEYS)
def test_difficulty_levels_are_all_available(key):
    for d in (1, 2, 3):
        assert drawn(key, d, 40), (key, d)


# ---------------------------------------------------------------- rotations
def net_turn(text):
    total = 0
    for part in text.split(", then "):
        total += {
            "90° clockwise": 90,
            "180°": 180,
            "270° clockwise": 270,
            "90° counterclockwise": 270,
            "270° counterclockwise": 90,
        }[part.strip()]
    return total % 360


def test_rotation_answers_are_geometrically_right():
    seen = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Rotations", d, 120):
            base = stem_fig(q)
            if q.stem.startswith("Which figure shows"):
                text = re.fullmatch(r"Which figure shows the first figure rotated (.+)\?", q.stem)[1]
                assert render(correct_fig(q)) == rot(render(base), net_turn(text)), q.stem
                seen += 1
            else:
                after = stem_fig(q, 1)
                a = int(q.options[q.answer].rstrip("°"))
                assert render(after) == rot(render(base), a)
                # no other offered angle would also give the second figure
                for o in q.options:
                    if re.fullmatch(r"\d+°", o) and o != q.options[q.answer]:
                        assert render(after) != rot(render(base), int(o.rstrip("°")))
                seen += 1
    assert seen > 100


# ---------------------------------------------------------------- reflections
def test_reflection_answers_are_geometrically_right():
    seen = {"which": 0, "line": 0, "letter": 0}
    for d in (1, 2, 3):
        for q in drawn("C3/Reflections", d, 150):
            if q.stem.startswith("Which figure is the mirror image"):
                base = stem_fig(q)
                p = render(base)
                want = lr(p) if "vertical line" in q.stem else tb(p)
                assert "vertical line on its right" in q.stem or "horizontal line below it" in q.stem
                assert render(correct_fig(q)) == want
                seen["which"] += 1
            elif q.stem.startswith("The second figure"):
                a, b = render(stem_fig(q)), render(stem_fig(q, 1))
                ans = q.options[q.answer]
                truth = {
                    "A vertical line": b == lr(a) and b != tb(a),
                    "A horizontal line": b == tb(a) and b != lr(a),
                    "Both: it is a half-turn": b == rot(a, 180),
                    "Neither: it is a quarter-turn": b in (rot(a, 90), rot(a, 270)),
                }
                assert truth[ans], (ans, q.stem)
                assert sum(truth.values()) == 1
                seen["line"] += 1
            else:
                ch, axis = re.search(r"letter “(.)” .* a (vertical|horizontal) mirror", q.stem).groups()
                table = {
                    "b": {"vertical": "d", "horizontal": "p"},
                    "d": {"vertical": "b", "horizontal": "q"},
                    "p": {"vertical": "q", "horizontal": "b"},
                    "q": {"vertical": "p", "horizontal": "d"},
                }
                assert q.options[q.answer] == table[ch][axis]
                seen["letter"] += 1
    assert all(v > 10 for v in seen.values()), seen


# ---------------------------------------------------------------- visual transformations
STEPS = {
    "turn it 90° clockwise": lambda p, f: (rot(p, 90), f),
    "turn it 180°": lambda p, f: (rot(p, 180), f),
    "turn it 90° counterclockwise": lambda p, f: (rot(p, 270), f),
    "reflect it left to right": lambda p, f: (lr(p), f),
    "reflect it top to bottom": lambda p, f: (tb(p), f),
    "switch its shading": lambda p, f: (p, f ^ 1),
}


def test_visual_transformation_answers_are_geometrically_right():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Visual transformations", d, 100):
            base = stem_fig(q)
            text = re.fullmatch(r"Start with the first figure and (.+)\. Which figure do you get\?", q.stem)[1]
            p, f = render(base), base["f"]
            for part in text.split(", then "):
                p, f = STEPS[part](p, f)
            ans = correct_fig(q)
            assert render(ans) == p and ans["f"] == f, q.stem
            # no distractor is also right
            for i, o in enumerate(q.options):
                if i != q.answer:
                    g = as_fig(parse(o))
                    assert not (render(g) == p and g["f"] == f)
            n += 1
    assert n > 100


# ---------------------------------------------------------------- symmetry: lines and order computed from coordinates
def poly(n, rad=1.0):
    return [(rad * math.cos(2 * math.pi * k / n), rad * math.sin(2 * math.pi * k / n)) for k in range(n)]


SHAPES = {
    "square": [(0, 0), (1, 0), (1, 1), (0, 1)],
    "rectangle (not a square)": [(0, 0), (2, 0), (2, 1), (0, 1)],
    "equilateral triangle": [(0, 0), (2, 0), (1, math.sqrt(3))],
    "isosceles triangle (not equilateral)": [(0, 0), (2, 0), (1, 3)],
    "scalene triangle": [(0, 0), (4, 0), (1, 3)],
    "regular pentagon": poly(5),
    "regular hexagon": poly(6),
    "regular octagon": poly(8),
    "rhombus (not a square)": [(-2, 0), (0, 1), (2, 0), (0, -1)],
    "parallelogram (not a rectangle or rhombus)": [(0, 0), (3, 0), (4, 1), (1, 1)],
    "kite (not a rhombus)": [(-1, 0), (0, 1), (3, 0), (0, -1)],
    "isosceles trapezoid": [(0, 0), (4, 0), (3, 2), (1, 2)],
}


def same_set(a, b):
    return all(any(math.dist(p, q) < 1e-6 for q in b) for p in a) and len(a) == len(b)


def count_axes(pts):
    cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
    axes = 0
    for k in range(0, 720):  # axis angle in quarter degrees over 180 degrees
        t = math.radians(k / 4)
        c, s = math.cos(2 * t), math.sin(2 * t)
        refl = [(cx + (x - cx) * c + (y - cy) * s, cy + (x - cx) * s - (y - cy) * c) for x, y in pts]
        axes += same_set(refl, pts)
    return axes


def count_rotations(pts):
    cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
    n = 0
    for a in range(0, 360):
        t = math.radians(a)
        rotd = [
            (cx + (x - cx) * math.cos(t) - (y - cy) * math.sin(t), cy + (x - cx) * math.sin(t) + (y - cy) * math.cos(t))
            for x, y in pts
        ]
        n += same_set(rotd, pts)
    return n


def test_symmetry_tables_match_the_coordinates():
    assert set(SHAPES) >= set(F.LINES)
    for name, n in F.LINES.items():
        assert count_axes(SHAPES[name]) == n, name
    for name, n in F.ROT_ORDER.items():
        assert count_rotations(SHAPES[name]) == n, name


LETTERS = {
    "A": (1, 0),
    "C": (0, 1),
    "D": (0, 1),
    "F": (0, 0),
    "G": (0, 0),
    "H": (1, 1),
    "J": (0, 0),
    "L": (0, 0),
    "M": (1, 0),
    "O": (1, 1),
    "P": (0, 0),
    "Q": (0, 0),
    "R": (0, 0),
    "T": (1, 0),
    "U": (1, 0),
    "V": (1, 0),
    "W": (1, 0),
    "X": (1, 1),
    "Y": (1, 0),
}


def test_letter_tables_agree_with_hand_checked_facts():
    assert set(LETTERS) == F.POOL
    assert {c for c, (v, h) in LETTERS.items() if v} == F.VERT
    assert {c for c, (v, h) in LETTERS.items() if h} == F.HORIZ


def test_letter_questions_have_exactly_one_right_option():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Symmetry", d, 150):
            if "capital letter" not in q.stem:
                continue
            if "both" in q.stem:

                def ok(c):
                    return LETTERS[c] == (1, 1)
            elif "but not a horizontal" in q.stem:

                def ok(c):
                    return LETTERS[c] == (1, 0)
            elif "but not a vertical" in q.stem:

                def ok(c):
                    return LETTERS[c] == (0, 1)
            elif "a vertical line" in q.stem:

                def ok(c):
                    return LETTERS[c][0] == 1
            else:

                def ok(c):
                    return LETTERS[c][1] == 1

            right = [c for c in q.options if ok(c)]
            assert right == [q.options[q.answer]], (q.stem, q.options)
            n += 1
    assert n > 20


def test_symmetry_numbers_questions():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Symmetry", d, 120):
            m = re.match(r"How many lines of symmetry does a (.+) have\?", q.stem)
            if m:
                assert q.options[q.answer] == str(count_axes(SHAPES[m[1]]))
                n += 1
            m = re.match(r"A (.+) is turned through one full", q.stem)
            if m:
                assert q.options[q.answer] == str(count_rotations(SHAPES[m[1]]))
                n += 1
    assert n > 40


# ---------------------------------------------------------------- spatial questions recomputed from the stem
def test_spatial_answers_are_recomputed_from_the_stem():
    dirs = ["north", "east", "south", "west"]
    seen = {"turn": 0, "die": 0, "row": 0}
    for d in (1, 2, 3):
        for q in drawn("C3/Spatial relationships", d, 150):
            m = re.match(r"A person facing (\w+) (.+)\. Which direction", q.stem)
            if m:
                i = dirs.index(m[1])
                for t in m[2].split(", then "):
                    i += {"turns right": 1, "turns left": -1, "turns around": 2}[t]
                assert q.options[q.answer] == dirs[i % 4]
                seen["turn"] += 1
                continue
            m = re.match(
                r"On a standard die .* A die shows (\d) on top and (\d) on the front face. What is on the (\w+) face\?",
                q.stem,
            )
            if m:
                top, front, what = int(m[1]), int(m[2]), m[3]
                assert q.options[q.answer] == str(7 - (top if what == "bottom" else front))
                seen["die"] += 1
                continue
            m = re.match(
                r"\d friends stand in a row from left to right: (.+)\. (Who stands immediately to the (left|right) of (\w+)|How many people stand between)",
                q.stem,
            )
            assert m, q.stem
            row = m[1].split(", ")
            if m[3]:
                i = row.index(m[4])
                assert q.options[q.answer] == row[i - 1 if m[3] == "left" else i + 1]
            else:
                assert q.options[q.answer] == str(len(row) - 2)
            seen["row"] += 1
    assert all(v > 15 for v in seen.values()), seen


# ---------------------------------------------------------------- the questions do not repeat inside a leaf
@pytest.mark.parametrize("key", KEYS)
def test_enough_variety(key):
    hashes = {q.content_hash() for d in (1, 2, 3) for q in drawn(key, d, 80)}
    assert len(hashes) >= 25, (key, len(hashes))


def test_grid_questions_ask_for_three_columns():
    seen = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Missing figures", d, 60):
            assert len(q.extra["figs"]) == 9 and q.extra["figs"][-1] == "?" and q.extra["cols"] == 3
            seen += 1
    assert seen > 100


# ---------------------------------------------------------------- sequences and analogies, checked by rule rather than by the generator's own rule table
_fits, sequence_fits, b_fits = F._fits, F.sequence_fits, F.b_fits


def test_sequence_answers_continue_the_shown_rule_and_distractors_do_not():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Shape sequences", d, 100):
            shown = [as_fig(parse(f)) for f in q.extra["figs"][:4]]
            assert q.extra["figs"][4] == "?"
            ok = as_fig(parse(q.options[q.answer]))
            assert sequence_fits(shown + [ok]), q.extra["figs"]
            for i, o in enumerate(q.options):
                if i != q.answer:
                    assert not sequence_fits(shown + [as_fig(parse(o))]), (q.extra["figs"], o)
            n += 1
    assert n > 100


def test_missing_figure_in_a_pattern_fits_its_gap_and_distractors_do_not():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Pattern recognition", d, 120):
            figs = q.extra["figs"]
            if q.stem.startswith("Which figure is missing"):
                row = [as_fig(parse(f)) if f != "?" else None for f in figs]

                def fill(o):
                    return [o if x is None else x for x in row]

                assert sequence_fits(fill(as_fig(parse(q.options[q.answer]))))
                for i, o in enumerate(q.options):
                    if i != q.answer:
                        assert not sequence_fits(fill(as_fig(parse(o))))
                n += 1
            elif q.stem.startswith("Two patterns"):
                row = [as_fig(parse(f)) for f in figs[:5]]
                ok = as_fig(parse(q.options[q.answer]))
                second = [row[1], row[3], ok]
                assert b_fits(second)
                for i, o in enumerate(q.options):
                    if i != q.answer:
                        g = as_fig(parse(o))
                        s2 = [row[1], row[3], g]
                        assert not b_fits(s2), (figs, o)
                n += 1
    assert n > 60


def test_analogy_answer_repeats_the_change_from_first_to_second():
    n = 0
    for d in (1, 2, 3):
        for q in drawn("C3/Figure analogy", d, 120):
            a, b, c = (as_fig(parse(x)) for x in q.extra["figs"][:3])
            ans = correct_fig(q)
            if a["s"] == "flag":
                pa, pb, pc, pans = render(a), render(b), render(c), render(ans)
                for name, fn in (
                    ("r90", lambda p: rot(p, 90)),
                    ("r180", lambda p: rot(p, 180)),
                    ("lr", lr),
                    ("same", lambda p: p),
                ):
                    if fn(pa) == pb and True:
                        # the same change applied to the third figure gives the answer
                        assert fn(pc) == pans, (name, q.extra["figs"])
                        break
                else:
                    raise AssertionError("unexplained change")
                assert (b["f"] ^ a["f"]) == (ans["f"] ^ c["f"])
            else:
                assert (b["n"] - a["n"]) == (ans["n"] - c["n"])
                assert (b["f"] ^ a["f"]) == (ans["f"] ^ c["f"])
                shapes = F.CYCLE
                assert (shapes.index(b["s"]) - shapes.index(a["s"])) % 6 == (
                    shapes.index(ans["s"]) - shapes.index(c["s"])
                ) % 6
            n += 1
    assert n > 100


def test_exactly_one_figure_breaks_the_pattern():
    n = 0
    ordinal = ["first", "second", "third", "fourth", "fifth"]
    for d in (1, 2, 3):
        for q in drawn("C3/Pattern recognition", d, 150):
            if not q.stem.startswith("One figure"):
                continue
            row = [as_fig(parse(f)) for f in q.extra["figs"]]
            culprit = ordinal.index(q.options[q.answer].split()[1])
            assert F.fixable_positions(row) == [culprit], q.extra["figs"]
            n += 1
    assert n > 20
