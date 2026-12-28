"""Phase 0.1: examinations, content packs and concept prerequisites. CSC behaviour must be unchanged."""

import copy
import json

import pytest
from app.models import ConceptPrerequisite, Examination, QuestionCategory, Subject
from app.repositories import examinations as exam_repo
from app.services import content_pack, migrate, seed
from app.services import exam as exam_svc
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

FIXTURE_PACK = {
    "manifest": {"pack_id": "fixture_exam", "examination_key": "fixture_exam", "version": "1", "schema_version": 1},
    "examination": {
        "name": "Fixture Examination",
        "is_active": False,
        "sort_order": 9,
        "settings": {"mock": {"items": 6, "minutes": 10, "distribution": {"FX": 4, "FY": 2}}},
    },
    "subjects": [
        {
            "code": "FX",
            "name": "Fixture subject X",
            "leaves": [
                {"key": "fixture:X1/Base", "topic_code": "X1", "topic_name": "Basics", "group": None, "name": "Base"},
                {
                    "key": "fixture:X1/Advanced",
                    "topic_code": "X1",
                    "topic_name": "Basics",
                    "group": None,
                    "name": "Advanced",
                },
            ],
        },
        {
            "code": "FY",
            "name": "Fixture subject Y",
            "leaves": [
                {"key": "fixture:Y1/Link", "topic_code": "Y1", "topic_name": "Links", "group": None, "name": "Link"}
            ],
        },
    ],
    "prerequisites": [
        {"concept": "fixture:X1/Advanced", "requires": "fixture:X1/Base"},
        {"concept": "fixture:Y1/Link", "requires": "fixture:X1/Base"},
        {"concept": "fixture:Y1/Link", "requires": "fixture:X1/Advanced"},
    ],
}


@pytest.fixture()
def seeded(seeded_engine):
    with Session(seeded_engine) as s:
        seed.ensure_seeded(s)
        s.commit()
    return seeded_engine


def pack():
    return copy.deepcopy(FIXTURE_PACK)


def test_csc_is_registered_with_stable_key_and_all_subjects(seeded):
    with Session(seeded) as s:
        e = exam_repo.current(s)
        assert e.key == "csc_professional" and e.is_active and e.content_version == "1"
        subs = s.scalars(select(Subject).where(Subject.examination_id == e.id).order_by(Subject.id)).all()
        assert [x.code for x in subs] == ["A", "B", "C", "D"]
        assert s.query(QuestionCategory).count() == 473
        assert s.query(Subject).filter(Subject.examination_id.is_(None)).count() == 0


def test_mock_structure_comes_from_examination_settings(seeded):
    with Session(seeded) as s:
        m = exam_svc.mock_structure(s)
        assert m == {"items": 150, "minutes": 190, "distribution": {"A": 45, "B": 40, "C": 45, "D": 20}}


def test_second_examination_registers_but_stays_hidden(seeded, client):
    before_subjects = client.get("/api/subjects").json()
    before_exams = client.get("/api/examinations").json()
    with Session(seeded) as s:
        added = content_pack.install(s, pack())
        s.commit()
    assert added == {"subjects": 2, "categories": 3, "prerequisites": 3}
    with Session(seeded) as s:
        assert s.scalar(select(Examination).where(Examination.key == "fixture_exam")) is not None  # stored
        assert content_pack.prerequisites_of(s, "fixture:Y1/Link") == ["fixture:X1/Base", "fixture:X1/Advanced"]
        assert exam_repo.current(s).key == "csc_professional"
    assert client.get("/api/subjects").json() == before_subjects  # CSC list unchanged, no fixture subjects
    assert client.get("/api/examinations").json() == before_exams
    assert [e["key"] for e in before_exams] == ["csc_professional"]
    assert "fixture" not in json.dumps(before_subjects).lower()


def test_hidden_examination_does_not_leak_into_practice_or_mock(seeded, client):
    with Session(seeded) as s:
        content_pack.install(s, pack())
        s.commit()
    r = client.post("/api/sessions", json={"mode": "subject", "subject_code": "FX", "count": 5})
    assert r.status_code == 404  # fixture subject is not selectable
    r = client.post("/api/sessions", json={"mode": "mixed", "count": 20, "seed": 3})
    assert r.status_code == 201
    keys = {q["leaf"] for q in client.get(f"/api/sessions/{r.json()['id']}").json()["questions"]}
    assert keys and not any(k.startswith("fixture:") for k in keys)


def test_mastery_code_accepts_a_second_examinations_concept(seeded):
    """The mastery functions take only a category id; nothing in them names CSC (a not-started concept reports so)."""
    from app.services import progress

    with Session(seeded) as s:
        content_pack.install(s, pack())
        cid = s.scalar(select(QuestionCategory.id).where(QuestionCategory.leaf_key == "fixture:X1/Base"))
        assert progress.leaf_status(s, cid, 5)["code"] == "none"


def test_activating_the_fixture_makes_it_current_and_uses_its_own_mock(seeded):
    p = pack()
    p["examination"]["is_active"] = True
    p["examination"]["sort_order"] = -1
    with Session(seeded) as s:
        content_pack.install(s, p)
        s.flush()
        assert exam_svc.mock_structure(s)["distribution"] == {"FX": 4, "FY": 2}
        assert {x.code for x in exam_svc.repo.subjects(s)} == {"FX", "FY"}


def test_install_is_idempotent_and_keeps_student_data(seeded):
    with Session(seeded) as s:
        content_pack.install(s, pack())
        s.commit()
        n = s.query(QuestionCategory).count()
        assert content_pack.install(s, pack()) == {"subjects": 0, "categories": 0, "prerequisites": 0}
        assert s.query(QuestionCategory).count() == n


@pytest.mark.parametrize(
    "mutate, expect",
    [
        (lambda p: p["manifest"].pop("version"), "manifest.version"),
        (lambda p: p["manifest"].update(schema_version=2), "schema_version"),
        (lambda p: p["subjects"][0]["leaves"].append(dict(p["subjects"][0]["leaves"][0])), "duplicate leaf key"),
        (lambda p: p["subjects"][1].update(code="A"), "already belongs to examination 'csc_professional'"),
        (
            lambda p: p["subjects"][0]["leaves"][0].update(key="A1/Synonyms"),
            "already belongs to examination 'csc_professional'",
        ),
        (lambda p: p["prerequisites"].append({"concept": "fixture:X1/Base", "requires": "nope"}), "unknown concept"),
        (
            lambda p: p["prerequisites"].append({"concept": "fixture:X1/Base", "requires": "fixture:X1/Base"}),
            "cannot require itself",
        ),
        (
            lambda p: p["prerequisites"].append({"concept": "fixture:X1/Base", "requires": "fixture:Y1/Link"}),
            "prerequisite cycle",
        ),
        (lambda p: p["examination"]["settings"]["mock"]["distribution"].update(FX=5), "adds up to"),
        (lambda p: p["examination"]["settings"]["mock"]["distribution"].update(ZZ=0), "unknown subjects"),
    ],
)
def test_validation_reports_problems_and_installs_nothing(seeded, mutate, expect):
    p = pack()
    mutate(p)
    with Session(seeded) as s:
        problems = content_pack.validate(p, s)
        assert any(expect in x for x in problems), problems
        before = s.query(QuestionCategory).count()
        with pytest.raises(content_pack.PackError):
            content_pack.install(s, p)
        assert s.query(QuestionCategory).count() == before
        assert s.scalar(select(Examination).where(Examination.key == "fixture_exam")) is None


def test_cycle_across_installed_and_new_prerequisites_is_rejected(seeded):
    with Session(seeded) as s:
        content_pack.install(s, pack())
        s.commit()
        p2 = {
            "manifest": {
                "pack_id": "fixture_exam",
                "examination_key": "fixture_exam",
                "version": "2",
                "schema_version": 1,
            },
            "examination": pack()["examination"],
            "subjects": pack()["subjects"],
            "prerequisites": [{"concept": "fixture:X1/Base", "requires": "fixture:Y1/Link"}],
        }
        assert any("cycle" in x for x in content_pack.validate(p2, s))


def test_shipped_csc_pack_is_valid(seeded):
    manifest = json.loads((seed.SEED_DIR / "csc_professional.json").read_text())
    subs = json.loads((seed.SEED_DIR / "syllabus.json").read_text())
    with Session(seeded) as s:
        assert content_pack.validate(manifest, s, subs) == []


def test_upgrade_from_0003_links_subjects_and_keeps_rows(data_dir):
    from alembic import command
    from app.database import session as dbs
    from app.services.migrate import _config

    eng = dbs.make_engine(f"sqlite:///{data_dir / 'old.db'}")
    command.upgrade(_config(eng), "0003")
    with eng.begin() as c:
        c.execute(text("INSERT INTO subjects(code,name,description) VALUES('A','Verbal','')"))
        c.execute(
            text(
                "INSERT INTO question_categories(subject_id,topic_code,topic_name,name,leaf_key) VALUES(1,'A1','t','n','A1/n')"
            )
        )
        c.execute(
            text(
                "INSERT INTO study_progress(category_id,attempts,correct,streak,mastery_status) VALUES(1,7,5,2,'learning')"
            )
        )
    assert migrate.upgrade(eng, data_dir / "old.db") is True
    with eng.connect() as c:
        assert c.execute(text("SELECT examination_id FROM subjects")).scalar() == 1
        assert c.execute(text("SELECT key, is_active FROM examinations")).one() == ("csc_professional", 1)
        assert tuple(c.execute(text("SELECT attempts, correct, streak FROM study_progress")).one()) == (7, 5, 2)
    with Session(eng) as s:  # seeding the upgraded database adds the rest and keeps the old rows
        seed.ensure_seeded(s)
        s.commit()
        assert s.scalar(select(Examination.content_version)) == "1"
        assert s.query(Subject).count() == 4


def test_prerequisite_rows_reject_self_reference(seeded):
    with Session(seeded) as s:
        cid = s.scalar(select(QuestionCategory.id).limit(1))
        s.add(ConceptPrerequisite(concept_id=cid, prerequisite_id=cid))
        with pytest.raises(IntegrityError):
            s.commit()


def test_downgrade_to_0003_keeps_subjects_and_progress(data_dir):
    from alembic import command
    from app.database import session as dbs
    from app.services.migrate import _config

    eng = dbs.make_engine(f"sqlite:///{data_dir / 'down.db'}")
    command.upgrade(_config(eng), "head")
    with eng.begin() as c:
        c.execute(text("INSERT INTO subjects(code,name,description,examination_id) VALUES('A','Verbal','',1)"))
    command.downgrade(_config(eng), "0003")
    with eng.connect() as c:
        assert c.execute(text("SELECT code FROM subjects")).scalar() == "A"
        assert not c.execute(
            text("SELECT name FROM sqlite_master WHERE name IN ('examinations','concept_prerequisites')")
        ).all()


def test_switching_the_current_examination_keeps_other_endpoints_working(seeded, client):
    """Student data of examination A must not break or leak into examination B (regression: KeyError and StopIteration)."""
    s = client.post("/api/sessions", json={"mode": "topic", "topic_code": "B1", "count": 6, "seed": 1}).json()
    for q in s["questions"]:
        client.put(f"/api/sessions/{s['id']}/answers/{q['position']}", json={"chosen": 0})
    assert client.get("/api/progress").json()["attempts"] == 6 and len(client.get("/api/mistakes").json()) >= 1
    p = pack()
    p["examination"]["is_active"] = True
    p["examination"]["sort_order"] = -1
    with Session(seeded) as db:
        content_pack.install(db, p)
        db.commit()
    prog = client.get("/api/progress")
    assert prog.status_code == 200 and prog.json()["attempts"] == 0 and prog.json()["leaves"] == {}
    assert client.get("/api/mistakes").json() == []
    r = client.post("/api/sessions", json={"mode": "mistakes", "count": 5})
    assert r.status_code == 409 and "no missed questions" in r.json()["detail"].lower()
    for path in ("/api/subjects", "/api/analytics", "/api/export", "/api/sessions"):
        assert client.get(path).status_code == 200, path
