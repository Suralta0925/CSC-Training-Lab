import pytest
from app.generators.base import QuestionDraft
from app.validators.question import is_valid, validate


def draft(**kw):
    base = dict(
        leaf_key="A1/Topic/Leaf",
        stem="Pick the right one.",
        options=["a", "b", "c", "d"],
        answer=1,
        explanations=["no", "yes", "no", "no"],
        difficulty=2,
    )
    base.update(kw)
    return QuestionDraft(**base)


def test_a_well_formed_question_is_valid():
    assert validate(draft()) == []
    assert is_valid(draft())


@pytest.mark.parametrize(
    "change, problem",
    [
        ({"stem": "  "}, "empty stem"),
        ({"options": ["a"], "explanations": ["x"], "answer": 0}, "fewer than two options"),
        ({"options": ["a", " ", "c", "d"]}, "empty option"),
        ({"options": ["a", "a", "c", "d"]}, "duplicate options"),
        ({"options": ["a", "a  ", "c", "d"]}, "duplicate options"),
        ({"answer": 4}, "answer key out of range"),
        ({"answer": -1}, "answer key out of range"),
        ({"explanations": ["x", "y", "z"]}, "every option needs an explanation"),
        ({"explanations": ["x", "", "z", "w"]}, "every option needs an explanation"),
        ({"difficulty": 4}, "difficulty must be 1, 2 or 3"),
        ({"leaf_key": "nokey"}, "invalid category key"),
    ],
)
def test_each_defect_is_reported(change, problem):
    assert problem in validate(draft(**change))


def test_case_differences_are_not_duplicates():
    assert validate(draft(options=["Paris", "paris", "c", "d"])) == []


def test_duplicate_within_session_uses_the_content_hash():
    q = draft()
    assert "duplicate within session" in validate(q, seen_hashes={q.content_hash()})
    assert validate(q, seen_hashes=set()) == []
