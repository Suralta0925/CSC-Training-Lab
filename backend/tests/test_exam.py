import json
from datetime import datetime, timedelta

import pytest
from app.schemas.exam import SessionCreate
from app.services import exam as svc
from sqlalchemy.orm import Session

LEAF = "A1/Word knowledge/Idiomatic expressions"


def make(client, **kw):
    body = {"mode": "topic", "leaf_keys": [LEAF], "count": 3, "seed": 7, **kw}
    r = client.post("/api/sessions", json=body)
    assert r.status_code == 201, r.text
    return r.json()


def test_session_creation_hides_answers_and_is_reproducible(client):
    a, b = make(client), make(client)
    assert a["total"] == 3 and all(q["answer"] is None and q["explanations"] is None for q in a["questions"])
    assert [q["stem"] for q in a["questions"]] == [q["stem"] for q in b["questions"]]  # same seed
    assert [q["options"] for q in a["questions"]] == [q["options"] for q in b["questions"]]
    c = make(client, seed=8)
    assert [q["stem"] for q in a["questions"]] != [q["stem"] for q in c["questions"]] or [
        q["options"] for q in a["questions"]
    ] != [q["options"] for q in c["questions"]]


def test_no_duplicate_questions_within_a_session(client):
    s = make(client, mode="subject", leaf_keys=[], subject_code="D", count=40)
    stems = [(q["stem"], tuple(sorted(q["options"]))) for q in s["questions"]]
    assert len(stems) == len(set(stems)) and len(stems) == 40


def test_practice_answer_feedback_locking_and_progress(client):
    s = make(client)
    r = client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 0}).json()
    q = r["questions"][0]
    assert q["revealed"] and q["locked"] and q["answer"] is not None and len(q["explanations"]) == 4
    assert q["is_correct"] == (q["answer"] == 0)
    assert client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 1}).status_code == 409  # locked in practice
    assert client.get("/api/progress").json()["attempts"] == 1


def test_scoring_and_submit(client):
    s = make(client)
    for i in range(3):
        r = client.put(f"/api/sessions/{s['id']}/answers/{i}", json={"chosen": 0}).json()
    expected = sum(1 for q in r["questions"] if q["is_correct"])
    done = client.post(f"/api/sessions/{s['id']}/submit").json()
    assert done["score"] == expected and done["submitted_at"] and done["answered"] == 3
    assert client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 1}).status_code == 409
    assert client.get("/api/sessions").json()[0]["score"] == expected


def test_timed_exam_hides_answers_allows_changes_and_scores_on_submit(client):
    s = make(client, minutes=30)
    assert s["remaining_s"] is not None and s["remaining_s"] <= 1800
    r = client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 2}).json()
    assert r["questions"][0]["answer"] is None and not r["questions"][0]["locked"]
    r = client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 1}).json()  # change before submit
    assert r["questions"][0]["chosen"] == 1
    assert client.get("/api/progress").json()["attempts"] == 0  # not counted yet
    done = client.post(f"/api/sessions/{s['id']}/submit").json()
    assert done["questions"][0]["answer"] is not None and client.get("/api/progress").json()["attempts"] == 1


def test_timer_expiry_auto_submits(engine):
    with Session(engine) as db:
        from app.services import seed

        seed.seed(db)
        t0 = datetime(2026, 12, 23, 9, 0)
        sess = engine_create(db, t0)
        svc.answer(db, sess.id, 0, 0, now=t0 + timedelta(minutes=1))
        late = svc.get(db, sess.id, now=t0 + timedelta(minutes=11))
        assert late.submitted_at == t0 + timedelta(minutes=10) and late.score in (0, 1)
        with pytest.raises(svc.ExamError):
            svc.answer(db, sess.id, 1, 0, now=t0 + timedelta(minutes=12))


def engine_create(db, t0):
    return svc.create(db, SessionCreate(mode="topic", leaf_keys=[LEAF], count=3, minutes=10, seed=1), now=t0)


def test_mark_for_review_and_reflection(client):
    s = make(client)
    assert client.put(f"/api/sessions/{s['id']}/questions/1/mark", json={"marked": True}).json()["questions"][1][
        "marked"
    ]
    assert client.put(f"/api/sessions/{s['id']}/answers/0/reflection", json={"reflection": "x"}).status_code == 409
    client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 0})
    r = client.put(
        f"/api/sessions/{s['id']}/answers/0/reflection",
        json={"error_category": "Careless mistake", "reflection": "Read too fast"},
    ).json()
    assert r["questions"][0]["reflection"] == "Read too fast"
    bad = client.put(f"/api/sessions/{s['id']}/answers/0/reflection", json={"error_category": "nope"})
    assert bad.status_code == 400


def _wrong_choice(engine, sid, pos):
    from app.models import SessionQuestion

    with Session(engine) as db:
        sq = db.query(SessionQuestion).filter_by(session_id=sid, position=pos).one()
        return (sq.snapshot_json["answer"] + 1) % len(sq.snapshot_json["options"]), sq.snapshot_json["answer"]


def test_mistake_review_and_spaced_repetition(client, engine):
    from app.models import QuestionStat

    assert client.post("/api/sessions", json={"mode": "mistakes"}).status_code == 409  # nothing missed yet
    s = client.post("/api/sessions", json={"mode": "topic", "topic_code": "A2", "count": 4, "seed": 5}).json()
    for i in range(4):
        wrong, _ = _wrong_choice(engine, s["id"], i)
        client.put(f"/api/sessions/{s['id']}/answers/{i}", json={"chosen": wrong})
    ms = client.get("/api/mistakes").json()
    assert len(ms) == 4 and all(m["status"] == "wrong" for m in ms)
    rev = client.post("/api/sessions", json={"mode": "mistakes", "count": 10}).json()
    assert rev["total"] == 4
    _, right = _wrong_choice(engine, rev["id"], 0)
    r = client.put(f"/api/sessions/{rev['id']}/answers/0", json={"chosen": right}).json()
    assert r["questions"][0]["is_correct"] is True
    statuses = sorted(m["status"] for m in client.get("/api/mistakes").json())
    assert statuses == ["recovering", "wrong", "wrong", "wrong"]
    with Session(engine) as db:
        st = db.query(QuestionStat).filter_by(streak=1).one()
        assert st.last_ok and st.ever_wrong and st.due_at > datetime.now() + timedelta(hours=23)  # 1-day gap


def test_invalid_inputs_and_errors(client):
    assert client.post("/api/sessions", json={"mode": "bogus"}).status_code == 422
    assert client.post("/api/sessions", json={"mode": "topic", "leaf_keys": ["nope/none"]}).status_code == 404
    assert client.post("/api/sessions", json={"mode": "topic", "leaf_keys": [LEAF], "count": 0}).status_code == 422
    assert client.get("/api/sessions/9999").status_code == 404
    s = make(client)
    assert client.put(f"/api/sessions/{s['id']}/answers/99", json={"chosen": 0}).status_code == 404
    assert client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 7}).status_code == 400
    assert client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": -1}).status_code == 422


def test_history_survives_restart(data_dir):
    from app.database import session as dbs
    from app.main import create_app
    from fastapi.testclient import TestClient

    url = f"sqlite:///{data_dir / 'csc_training.db'}"
    dbs.set_engine(dbs.make_engine(url))
    with TestClient(create_app()) as c:
        s = c.post("/api/sessions", json={"mode": "topic", "leaf_keys": [LEAF], "count": 2, "seed": 3}).json()
        c.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 0})
        c.post(f"/api/sessions/{s['id']}/submit")
    dbs.get_engine().dispose()
    dbs.set_engine(dbs.make_engine(url))  # "restart"
    with TestClient(create_app()) as c:
        h = c.get("/api/sessions").json()
        assert len(h) == 1 and h[0]["submitted_at"]
        assert c.get(f"/api/sessions/{s['id']}").json()["questions"][0]["answer"] is not None
        assert c.get("/api/progress").json()["attempts"] == 1


def test_catalog_lists_every_category(client):
    subs = client.get("/api/subjects").json()
    assert [s["code"] for s in subs] == ["A", "B", "C", "D"]
    assert sum(len(t["leaves"]) for s in subs for t in s["topics"]) == 473


def test_mock_exam_has_150_items_with_the_practice_distribution(client):
    r = client.post("/api/sessions", json={"mode": "mock", "seed": 11}).json()
    assert r["total"] == 150 and r["remaining_s"] is not None and 189 * 60 < r["remaining_s"] <= 190 * 60
    assert all(q["answer"] is None for q in r["questions"])
    by = {}
    for q in r["questions"]:
        by[q["leaf"][0]] = by.get(q["leaf"][0], 0) + 1
    assert by == {"A": 45, "B": 40, "C": 45, "D": 20}
    keys = {
        json.dumps({k: v for k, v in q.items() if k not in ("id", "position")}, sort_keys=True, default=str)
        for q in r["questions"]
    }  # stem alone is not enough: two tables can share a stem
    assert len(keys) == 150  # no duplicates inside the mock


def test_session_labels_name_what_is_practised(client):
    assert make(client)["label"] == "Idiomatic expressions"
    assert make(client, label="  My own name ")["label"] == "My own name"
    assert make(client, mode="subject", leaf_keys=[], subject_code="D", count=5)["label"] == "General Information"
    assert make(client, mode="mixed", leaf_keys=[])["label"] == "Mixed practice"
    topic = make(client, leaf_keys=[], topic_code="A1", count=5)
    assert topic["label"] and topic["label"] != "Topic"
