from app.models import Question, QuestionCategory, Subject
from app.services import seed
from app.validators.question import validate
from sqlalchemy import func, select
from sqlalchemy.orm import Session


def test_seed_covers_whole_syllabus_and_is_idempotent(engine):
    with Session(engine) as db:
        a = seed.seed(db)
        db.commit()
        assert a["subjects"] == 4 and a["categories"] == 473 and a["questions"] > 3000
        assert seed.seed(db) == {"subjects": 0, "categories": 0, "questions": 0}


def test_seed_does_not_touch_existing_user_edits(engine):
    with Session(engine) as db:
        seed.seed(db)
        db.commit()
        s = db.scalar(select(Subject).where(Subject.code == "A"))
        s.name = "My renamed subject"
        db.commit()
        seed.seed(db)
        db.commit()
        assert db.scalar(select(Subject.name).where(Subject.code == "A")) == "My renamed subject"


def test_every_seed_question_passes_the_validator():
    bad = {}
    for q in (
        seed.load_curated()
        + seed.load_curated("curated_questions_d.json")
        + seed.load_curated("legacy_generated_questions.json", "legacy")
    ):
        probs = validate(q)
        if probs:
            bad[q.stem[:60]] = probs
    assert not bad, bad


def test_each_question_has_exactly_one_correct_option(engine):
    with Session(engine) as db:
        seed.seed(db)
        db.commit()
        rows = db.execute(
            select(func.sum(__import__("app.models", fromlist=["QuestionOption"]).QuestionOption.is_correct)).group_by(
                "question_id"
            )
        ).all()
        assert rows and all(r[0] == 1 for r in rows)


def test_startup_seeds_database(client, engine):
    with Session(engine) as db:
        assert db.scalar(select(func.count()).select_from(QuestionCategory)) == 473
        assert db.scalar(select(func.count()).select_from(Question)) > 3000


def test_every_category_has_questions(engine):
    with Session(engine) as db:
        seed.seed(db)
        db.commit()
        have = {c for (c,) in db.execute(select(Question.category_id).distinct())}
        total = db.scalar(select(func.count()).select_from(QuestionCategory))
        assert len(have) == total, f"{total - len(have)} categories have no questions"
