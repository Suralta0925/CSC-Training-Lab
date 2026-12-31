"""Phase 1: lesson content is structurally valid, every worked example is recomputed, search and API behave."""

import ast
import json
import operator
import re
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

import pytest
from app.services import lessons, seed
from sqlalchemy.orm import Session

from . import logic_check

SYLLABUS = {lf["key"] for s in json.loads((seed.SEED_DIR / "syllabus.json").read_text()) for lf in s["leaves"]}
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}
ALL = lessons.load_all()
LEAF_INFO = [lf for s in json.loads((seed.SEED_DIR / "syllabus.json").read_text()) for lf in s["leaves"]]
# a leaf that has no lesson yet (the last one in syllabus order); tests of the "no lesson" paths use it so that
# they keep working as coverage grows. If every leaf is covered those tests are skipped.
_UNCOVERED = [lf for lf in LEAF_INFO if lf["key"] not in lessons.leaf_keys_with_lessons()]
NO_LESSON = _UNCOVERED[-1] if _UNCOVERED else None


def calc(expr: str) -> Fraction:
    """Exact arithmetic on a plain expression (numbers, + - * / **, brackets)."""

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return Fraction(str(n.value))
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -ev(n.operand)
        raise ValueError(f"unsupported: {ast.dump(n)}")

    return ev(ast.parse(expr, mode="eval"))


@pytest.fixture()
def db(seeded_engine):
    with Session(seeded_engine) as s:
        seed.ensure_seeded(s)
        s.commit()
        yield s


def test_there_are_lessons_and_ids_are_unique():
    assert len(ALL) >= 12
    ids = [x["id"] for x in ALL]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("lesson", ALL, ids=lambda x: x["id"])
def test_lesson_structure_and_references(lesson):
    for f in (
        "id",
        "title",
        "leaves",
        "status",
        "overview",
        "definition",
        "principles",
        "steps",
        "examples",
        "mistakes",
        "exercises",
    ):
        assert lesson.get(f), f"{lesson['id']} lacks {f}"
    assert lesson["status"] in {"authored", "reviewed"}
    for k in lesson["leaves"] + lesson.get("prerequisites", []) + lesson.get("related", []):
        assert k in SYLLABUS, f"unknown leaf key {k!r}"
    assert not set(lesson["leaves"]) & set(lesson.get("prerequisites", [])), "a concept cannot be its own prerequisite"
    for e in lesson["examples"]:
        assert e["problem"] and e["steps"] and e["answer"]
    for x in lesson["exercises"]:
        assert x["problem"] and x["answer"] and x["hint"]


def test_each_leaf_has_at_most_one_lesson():
    seen = [k for x in ALL for k in x["leaves"]]
    assert len(seen) == len(set(seen))


NUM = re.compile(
    r"(?P<sign>(?<![\w.)])[-\u2212])?(?P<num>\d+(?:\.\d+)? \d+/\d+|\d+(?:\.\d+)?/\d+(?:\.\d+)?|\d+(?:\.\d+)?)"
)


def numbers_in(answer: str) -> set[Fraction]:
    """Every number written in a printed answer: 1,800, 0.375, 3/5, 2 2/5 (mixed), 25%, -3 (a sign counts only
    when it stands before the number, so 5 - 3 contains 5 and 3, not -3)."""
    out = set()
    for m in NUM.finditer(answer.replace(",", "")):
        tok = m.group("num")
        if " " in tok:
            whole, frac = tok.split(" ")
            value = Fraction(whole) + calc(frac)
        else:
            value = calc(tok)
        out.add(-value if m.group("sign") else value)
    return out


@pytest.mark.parametrize("lesson", ALL, ids=lambda x: x["id"])
def test_every_worked_example_and_exercise_is_recomputed(lesson):
    n = 0
    for item in lesson["examples"] + lesson["exercises"]:
        if "check" in item:
            n += 1
            assert calc(item["check"]) == calc(item["expect"]), (
                f"{item['problem']}: {item['check']} != {item['expect']}"
            )
            # the answer printed to the student must contain the value that was recomputed
            assert calc(item["expect"]) in numbers_in(item["answer"]), (
                f"{item['problem']}: answer {item['answer']!r} lacks {item['expect']}"
            )
        if "options" in item:
            # language items cannot be recomputed; keep the data self-consistent and make every distractor explained
            n += 1
            opts, ok, why = item["options"], item["correct"], item["why_not"]
            assert len(opts) >= 3 and len(set(opts)) == len(opts), f"{item['problem']}: options must be distinct"
            assert 0 <= ok < len(opts) and item["answer"].startswith(opts[ok]), f"{item['problem']}: answer != option"
            assert len(why) == len(opts) and why[ok] is None, f"{item['problem']}: why_not misaligned"
            assert all(w and len(w) > 12 for i, w in enumerate(why) if i != ok), (
                f"{item['problem']}: explain each wrong option"
            )
            if "logic" in item:
                got = logic_check.verdict(item["logic"])
                if item["logic"]["kind"] == "choose":
                    assert got == ok, f"{item['problem']}: the equivalent option is {got}, the answer says {ok}"
                elif item["logic"]["kind"] == "count":
                    assert str(got) in re.findall(r"\d+", opts[ok])[:1], f"{item['problem']}: computed {got}"
                elif item["logic"]["kind"] == "num":
                    first = re.findall(r"-?\d+(?:\.\d+)?", opts[ok])[:1]
                    assert first and Fraction(first[0]) == got, f"{item['problem']}: computed {got}, said {opts[ok]!r}"
                else:
                    assert opts[ok].lower().rstrip(".") == got, (
                        f"{item['problem']}: computed {got!r}, said {opts[ok]!r}"
                    )
        if "round" in item:
            n += 1
            value, places, expect = item["round"]
            got = Decimal(value).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
            assert got == Decimal(expect), f"{item['problem']}: rounds to {got}"
            assert Fraction(expect) in numbers_in(item["answer"]), f"{item['problem']}: answer lacks {expect}"
    assert n >= len(lesson["examples"]), "every worked example needs a recomputed check"


def test_examples_state_numbers_the_steps_use():
    """Each worked example has at least two steps with an intermediate calculation (contains an operator, comparison or rounding sign)."""
    for lesson in ALL:
        for e in lesson["examples"]:
            if "options" in e:  # language examples reason in words: they need at least two steps
                assert len(e["steps"]) >= 2, e["problem"]
            else:
                assert any(c in "".join(e["steps"]) for c in "=×÷+−<>≈"), e["problem"]


def test_lookup_by_any_covered_leaf():
    a = lessons.for_leaf("B1/Percentages/Discounts")
    assert a is lessons.for_leaf("B3/Financial problems/Discounts") and a["id"] == "b1-percent-trade"
    if NO_LESSON:
        assert lessons.for_leaf(NO_LESSON["key"]) is None


def test_api_lesson_for_covered_and_uncovered_and_unknown(client, engine):
    with Session(engine) as s:
        seed.ensure_seeded(s)
        s.commit()
    r = client.get("/api/lesson", params={"key": "B1/Percentages/Simple interest"}).json()
    assert r["leaf"]["name"] == "Simple interest" and r["lesson"]["title"] == "Simple interest"
    assert r["lesson"]["prerequisites"][0]["name"] == "Percentage, base, and rate"
    assert {c["leaf_key"] for c in r["lesson"]["covers"]} == {
        "B1/Percentages/Simple interest",
        "B3/Financial problems/Simple interest",
    }
    if NO_LESSON:
        none = client.get("/api/lesson", params={"key": NO_LESSON["key"]}).json()
        assert none["lesson"] is None and none["leaf"]["name"] == NO_LESSON["name"]
    assert client.get("/api/lesson", params={"key": "Z9/none"}).status_code == 404


def test_subjects_marks_which_leaves_have_lessons(client, engine):
    with Session(engine) as s:
        seed.ensure_seeded(s)
        s.commit()
    flags = {
        lf["key"]: lf["lesson"] for s in client.get("/api/subjects").json() for t in s["topics"] for lf in t["leaves"]
    }
    assert flags["B1/Percentages/Discounts"] is True
    if NO_LESSON:
        assert flags[NO_LESSON["key"]] is False
    assert sum(flags.values()) == len(lessons.leaf_keys_with_lessons())


@pytest.mark.parametrize(
    "query, first_key",
    [
        ("percent", None),
        ("simple interest", "B1/Percentages/Simple interest"),
        ("I = Prt", "B1/Percentages/Simple interest"),
        ("prt", "B1/Percentages/Simple interest"),
        ("VAT", "B1/Percentages/Discounts"),
        ("successive discounts", "B1/Percentages/Discounts"),
        ("percent change", "B1/Percentages/Percentage increase and decrease"),
        ("principal interest", "B1/Percentages/Simple interest"),
    ],
)
def test_search_finds_by_name_alias_formula_and_keyword(db, query, first_key):
    hits = lessons.search(db, query)
    assert hits and all(h["has_lesson"] for h in hits[:1])
    if first_key:
        assert hits[0]["leaf_key"] == first_key, hits[:3]


def test_search_lists_concepts_without_lessons_after_lessons(db):
    if NO_LESSON:
        hits = lessons.search(db, NO_LESSON["name"].lower(), limit=50)
        assert any(h["leaf_key"] == NO_LESSON["key"] and not h["has_lesson"] for h in hits)
    mixed = lessons.search(db, "discounts")
    flags = [h["has_lesson"] for h in mixed]
    assert flags == sorted(flags, reverse=True), "lessons must come before bare concepts"


def test_search_edge_cases(db, client, engine):
    assert lessons.search(db, "") == [] and lessons.search(db, "   !!! ") == []
    assert lessons.search(db, "zzzzqqq") == []
    assert lessons.search(db, "percent AND nonsenseword") == []  # all words must match
    assert len(lessons.search(db, "a", limit=3)) <= 3
    assert client.get("/api/lessons/search", params={"q": "x" * 500}).status_code == 200


def test_lesson_prerequisites_are_stored_as_acyclic_edges(db):
    from app.services import content_pack, lessons

    edges = lessons.prerequisite_edges()
    assert edges, "the lesson files declare prerequisites"
    for leaf_key in {e["concept"] for e in edges}:
        stored = set(content_pack.prerequisites_of(db, leaf_key))
        assert {e["requires"] for e in edges if e["concept"] == leaf_key} <= stored
    assert not content_pack._cycle({(e["concept"], e["requires"]) for e in edges})


def test_logic_checker_knows_the_standard_results():
    lc = logic_check
    assert lc.equivalent("not (p and q)", "not p or not q")  # De Morgan
    assert lc.equivalent("p -> q", "not q -> not p")  # contrapositive
    assert not lc.equivalent("p -> q", "q -> p")  # converse is not equivalent
    assert not lc.equivalent("p -> q", "not p -> not q")  # inverse is not equivalent
    assert lc.equivalent("q -> p", "not p -> not q")  # converse and inverse are equivalent to each other
    assert lc.valid(["p -> q", "p"], "q")  # modus ponens
    assert lc.valid(["p -> q", "not q"], "not p")  # modus tollens
    assert not lc.valid(["p -> q", "q"], "p")  # affirming the consequent
    assert not lc.valid(["p -> q", "not p"], "not q")  # denying the antecedent
    assert lc.valid(["p -> q", "q -> r"], "p -> r")  # hypothetical syllogism
    assert lc.valid(["p or q", "not p"], "q")  # disjunctive syllogism
    assert [lc.count_true(e) for e in ("p and q", "p or q", "p -> q", "p <-> q", "not p")] == [1, 3, 3, 2, 1]
    assert lc.classify("p or not p") == "tautology" and lc.classify("p and not p") == "contradiction"
    assert lc.classify("p -> q") == "contingency"
    assert lc.value("p -> q -> r", {"p": True, "q": False, "r": False}) is True  # right associative: p -> (q -> r)
    assert lc.value("not p and q", {"p": False, "q": True}) is True  # not binds tighter than and
    with pytest.raises(AssertionError):
        lc.parse("p ? q")


def test_turn_and_number_checkers():
    lc = logic_check
    assert lc.turn("up", ["cw90"]) == "right" and lc.turn("up", ["cw270"]) == "left"
    assert lc.turn("up", ["cw90", "fliplr"]) == "left"  # turn first, then mirror
    assert lc.turn("up", ["fliplr", "cw90"]) == "right"  # the order matters
    assert lc.turn("right", ["flipud"]) == "right" and lc.turn("up", ["flipud"]) == "down"
    assert lc.turn("left", ["cw180"]) == "right"
    assert lc.number("(18 * 3) / 2") == 27 and lc.number("7 / 2") == lc.number("3.5")
    with pytest.raises(AssertionError):
        lc.number("2 ** 3")
    with pytest.raises(AssertionError):
        lc.turn("up", ["spin"])
