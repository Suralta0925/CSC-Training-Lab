"""The hand-written General Information questions (scripts/build_curated_d.py): structure, references, and that existing databases receive them."""

import json
from collections import Counter

from app.models import Question, QuestionCategory
from app.repositories import settings as settings_repo
from app.services import seed
from sqlalchemy import func, select
from sqlalchemy.orm import Session

DATA = json.loads((seed.SEED_DIR / "curated_questions_d.json").read_text())
LEAVES = {lf["key"] for s in json.loads((seed.SEED_DIR / "syllabus.json").read_text()) for lf in s["leaves"]}


def test_every_question_has_a_reference_a_real_leaf_and_one_correct_option():
    assert DATA
    for q in DATA:
        assert q["leaf"] in LEAVES and q["leaf"].startswith("D")
        assert q["extra"]["ref"].strip()
        assert len(q["options"]) == 4 and len(set(q["options"])) == 4
        assert 0 <= q["answer"] < 4 and q["difficulty"] in (1, 2, 3)
        assert len(q["explanations"]) == 4 and q["explanations"][q["answer"]].startswith("Correct")
        assert all(e.startswith("Not correct") for i, e in enumerate(q["explanations"]) if i != q["answer"])


def test_no_duplicate_questions_and_answers_are_spread_over_positions():
    assert len({(q["leaf"], q["stem"]) for q in DATA}) == len(DATA)
    pos = Counter(q["answer"] for q in DATA)
    assert all(pos[i] > len(DATA) * 0.15 for i in range(4)), pos


def test_each_covered_leaf_now_has_at_least_ten_stored_questions(engine):
    covered = {q["leaf"] for q in DATA}
    with Session(engine) as db:
        seed.seed(db)
        db.commit()
        counts = dict(
            db.execute(
                select(QuestionCategory.leaf_key, func.count(Question.id))
                .join(Question)
                .group_by(QuestionCategory.leaf_key)
            ).all()
        )
    assert all(counts[k] >= 10 for k in covered), {k: counts[k] for k in covered if counts[k] < 10}


def test_existing_database_at_seed_version_2_receives_the_new_questions(engine):
    with Session(engine) as db:
        seed.seed(db)
        db.commit()
        d_ids = [
            i
            for (i,) in db.execute(
                select(Question.id)
                .where(Question.source == "curated")
                .where(Question.stem.in_([q["stem"] for q in DATA]))
            )
        ]
        assert d_ids
        before = db.scalar(select(func.count(Question.id)))
        for i in d_ids:  # simulate a database created before this file existed
            db.delete(db.get(Question, i))
        settings_repo.put(db, "seed_version", 2)
        db.commit()
        assert seed.ensure_seeded(db) is not None
        db.commit()
        assert db.scalar(select(func.count(Question.id))) == before
        assert seed.ensure_seeded(db) is None  # now at version 3: nothing more to do
