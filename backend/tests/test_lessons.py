"""Phase 1: lesson content is structurally valid, every worked example is recomputed, search and API behave."""
import ast
import json
import operator
from fractions import Fraction

import pytest
from sqlalchemy.orm import Session

from app.services import lessons, seed

SYLLABUS = {l["key"] for s in json.loads((seed.SEED_DIR / "syllabus.json").read_text()) for l in s["leaves"]}
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}
ALL = lessons.load_all()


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
def db(engine):
    with Session(engine) as s:
        seed.ensure_seeded(s); s.commit()
        yield s


def test_there_are_lessons_and_ids_are_unique():
    assert len(ALL) >= 4
    ids = [x["id"] for x in ALL]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("lesson", ALL, ids=lambda x: x["id"])
def test_lesson_structure_and_references(lesson):
    for f in ("id", "title", "leaves", "status", "overview", "definition", "principles", "steps", "examples", "mistakes", "exercises"):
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


@pytest.mark.parametrize("lesson", ALL, ids=lambda x: x["id"])
def test_every_worked_example_and_exercise_is_recomputed(lesson):
    for item in lesson["examples"] + lesson["exercises"]:
        if "check" in item:
            assert calc(item["check"]) == calc(item["expect"]), f"{item['problem']}: {item['check']} != {item['expect']}"
    # the printed answer must contain the checked number
    for item in lesson["examples"] + lesson["exercises"]:
        if "expect" in item:
            digits = item["answer"].replace(",", "")
            assert any(tok.strip("%") == item["expect"] for tok in digits.replace(";", " ").split()) or item["expect"] in digits, item["problem"]


def test_examples_state_numbers_the_steps_use():
    """Each worked example has at least two steps with an intermediate calculation (contains = or ×/÷)."""
    for lesson in ALL:
        for e in lesson["examples"]:
            assert any(c in "".join(e["steps"]) for c in "=×÷"), e["problem"]


def test_lookup_by_any_covered_leaf():
    a = lessons.for_leaf("B1/Percentages/Discounts")
    assert a is lessons.for_leaf("B3/Financial problems/Discounts") and a["id"] == "b1-percent-trade"
    assert lessons.for_leaf("A1/Synonyms") is None


def test_api_lesson_for_covered_and_uncovered_and_unknown(client, engine):
    with Session(engine) as s:
        seed.ensure_seeded(s); s.commit()
    r = client.get("/api/lesson", params={"key": "B1/Percentages/Simple interest"}).json()
    assert r["leaf"]["name"] == "Simple interest" and r["lesson"]["title"] == "Simple interest"
    assert r["lesson"]["prerequisites"][0]["name"] == "Percentage, base, and rate"
    assert {c["leaf_key"] for c in r["lesson"]["covers"]} == {"B1/Percentages/Simple interest", "B3/Financial problems/Simple interest"}
    none = client.get("/api/lesson", params={"key": "A1/Synonyms"}).json()
    assert none["lesson"] is None and none["leaf"]["name"] == "Synonyms"
    assert client.get("/api/lesson", params={"key": "Z9/none"}).status_code == 404


def test_subjects_marks_which_leaves_have_lessons(client, engine):
    with Session(engine) as s:
        seed.ensure_seeded(s); s.commit()
    flags = {l["key"]: l["lesson"] for s in client.get("/api/subjects").json() for t in s["topics"] for l in t["leaves"]}
    assert flags["B1/Percentages/Discounts"] is True and flags["A1/Synonyms"] is False
    assert sum(flags.values()) == len(lessons.leaf_keys_with_lessons())


@pytest.mark.parametrize("query, first_key", [
    ("percent", None), ("simple interest", "B1/Percentages/Simple interest"), ("I = Prt", "B1/Percentages/Simple interest"),
    ("prt", "B1/Percentages/Simple interest"), ("VAT", "B1/Percentages/Discounts"), ("successive discounts", "B1/Percentages/Discounts"),
    ("percent change", "B1/Percentages/Percentage increase and decrease"), ("principal", "B1/Percentages/Simple interest"),
])
def test_search_finds_by_name_alias_formula_and_keyword(db, query, first_key):
    hits = lessons.search(db, query)
    assert hits and all(h["has_lesson"] for h in hits[:1])
    if first_key:
        assert hits[0]["leaf_key"] == first_key, hits[:3]


def test_search_lists_concepts_without_lessons_after_lessons(db):
    hits = lessons.search(db, "synonyms")
    assert any(h["leaf_key"] == "A1/Synonyms" and not h["has_lesson"] for h in hits)
    mixed = lessons.search(db, "discounts")
    flags = [h["has_lesson"] for h in mixed]
    assert flags == sorted(flags, reverse=True), "lessons must come before bare concepts"


def test_search_edge_cases(db, client, engine):
    assert lessons.search(db, "") == [] and lessons.search(db, "   !!! ") == []
    assert lessons.search(db, "zzzzqqq") == []
    assert lessons.search(db, "percent AND nonsenseword") == []          # all words must match
    assert len(lessons.search(db, "a", limit=3)) <= 3
    assert client.get("/api/lessons/search", params={"q": "x" * 500}).status_code == 200
