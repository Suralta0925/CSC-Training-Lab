from datetime import date, timedelta

from app.services.analytics import streak

LEAF = "A1/Word knowledge/Idiomatic expressions"


def _session(client, n=3, **kw):
    r = client.post("/api/sessions", json={"mode": "topic", "leaf_keys": [LEAF], "count": n, "seed": 3, **kw})
    assert r.status_code == 201, r.text
    return r.json()


def test_streak_rules():
    t = date(2026, 12, 24)
    assert streak(set(), t) == 0
    assert streak({t}, t) == 1
    assert streak({t, t - timedelta(1), t - timedelta(2)}, t) == 3
    assert streak({t - timedelta(1), t - timedelta(2)}, t) == 2  # nothing yet today does not break it
    assert streak({t - timedelta(2), t - timedelta(3)}, t) == 0  # a missed day does
    assert streak({t, t - timedelta(2)}, t) == 1


def test_empty_state(client):
    a = client.get("/api/analytics").json()
    assert a["attempts"] == 0 and a["accuracy"] is None and a["streak"] == 0 and a["leaves"] == []
    assert a["unfinished"] is None and a["due_for_review"] == 0
    assert len(a["by_subject"]) == 4 and all(s["attempts"] == 0 and s["categories_total"] > 0 for s in a["by_subject"])
    assert a["bank"]["categories"] == 473 and a["bank"]["questions"] > 3000


def test_numbers_match_what_was_answered(client):
    s = _session(client)
    right = wrong = 0
    for i in range(3):
        q = client.put(f"/api/sessions/{s['id']}/answers/{i}", json={"chosen": 0}).json()["questions"][i]
        right += q["is_correct"]
        wrong += not q["is_correct"]
    a = client.get("/api/analytics").json()
    assert (a["attempts"], a["correct"]) == (3, right)
    assert a["streak"] == 1
    assert a["by_day"][-1]["total"] == 3 and a["by_day"][-1]["correct"] == right
    leaf = a["leaves"][0]
    assert leaf["key"] == LEAF and leaf["attempts"] == 3 and leaf["wrong"] == wrong
    assert leaf["first_attempt_accuracy"] == round(right / 3, 3)
    verbal = next(x for x in a["by_subject"] if x["code"] == "A")
    assert verbal["attempts"] == 3 and verbal["categories_tried"] == 1
    assert next(x for x in a["by_subject"] if x["code"] == "B")["accuracy"] is None
    assert a["recent_leaves"][0]["key"] == LEAF
    assert a["unfinished"] == {"id": s["id"], "label": s["label"]}
    client.post(f"/api/sessions/{s['id']}/submit")
    assert client.get("/api/analytics").json()["unfinished"] is None


def test_error_causes_count_reflections_on_wrong_answers(client):
    s = _session(client, n=5)
    wrong_pos = []
    for i in range(5):
        q = client.put(f"/api/sessions/{s['id']}/answers/{i}", json={"chosen": 0}).json()["questions"][i]
        if not q["is_correct"]:
            wrong_pos.append(i)
    if not wrong_pos:
        import pytest

        pytest.skip("all answers happened to be right for this seed")
    for i in wrong_pos:
        assert (
            client.put(
                f"/api/sessions/{s['id']}/answers/{i}/reflection",
                json={"error_category": "Careless mistake", "note": "slow down"},
            ).status_code
            == 200
        )
    causes = client.get("/api/analytics").json()["error_causes"]
    assert causes == [{"category": "Careless mistake", "count": len(wrong_pos)}]


def test_timed_session_answers_do_not_count_until_submit(client):
    s = _session(client, minutes=10)
    client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 1})
    assert client.get("/api/analytics").json()["attempts"] == 0
    client.post(f"/api/sessions/{s['id']}/submit")
    assert client.get("/api/analytics").json()["attempts"] == 1


def test_repeat_attempt_does_not_change_first_attempt_accuracy(client):
    s = _session(client, n=1)
    first = client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 0}).json()["questions"][0]
    s2 = _session(client, n=1)  # same seed, same question again
    q = client.put(f"/api/sessions/{s2['id']}/answers/0", json={"chosen": first["answer"]}).json()["questions"][0]
    leaf = client.get("/api/analytics").json()["leaves"][0]
    assert leaf["attempts"] == 2
    assert leaf["first_attempt_accuracy"] == (1.0 if first["is_correct"] else 0.0)
