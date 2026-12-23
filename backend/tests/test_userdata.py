LEAF = "A1/Word knowledge/Idiomatic expressions"


def _answered(client, n=3):
    s = client.post("/api/sessions", json={"mode": "topic", "leaf_keys": [LEAF], "count": n, "seed": 5}).json()
    for i in range(n):
        client.put(f"/api/sessions/{s['id']}/answers/{i}", json={"chosen": 0})
    client.post(f"/api/sessions/{s['id']}/submit")
    return s


def test_export_contains_sessions_answers_and_review_memory(client):
    s = _answered(client)
    d = client.get("/api/export").json()
    assert d["app"] == "csc-training-lab" and d["version"] == 1
    assert len(d["sessions"]) == 1 and d["sessions"][0]["id"] == s["id"]
    qs = d["sessions"][0]["questions"]
    assert len(qs) == 3 and all(q["chosen"] == 0 and q["stem"] and len(q["options"]) == 4 for q in qs)
    assert len(d["question_stats"]) == 3


def test_export_of_a_fresh_database_is_empty_but_valid(client):
    d = client.get("/api/export").json()
    assert d["sessions"] == [] and d["question_stats"] == []


def test_reset_requires_exact_confirmation(client):
    _answered(client)
    assert client.post("/api/progress/reset", json={}).status_code == 400
    assert client.post("/api/progress/reset", json={"confirm": "reset"}).status_code == 400
    assert client.get("/api/progress").json()["attempts"] == 3            # nothing was deleted


def test_reset_clears_history_keeps_bank_and_settings_and_makes_a_backup(client):
    _answered(client)
    client.put("/api/settings", json={"values": {"theme": "dark"}})
    before = client.get("/api/subjects").json()
    r = client.post("/api/progress/reset", json={"confirm": "RESET"})
    assert r.status_code == 200 and r.json()["sessions"] == 1 and r.json()["answers"] == 3
    names = [b["name"] for b in client.get("/api/backups").json()]
    assert r.json()["backup"] in names and "before_reset" in r.json()["backup"]
    assert client.get("/api/sessions").json() == []
    assert client.get("/api/mistakes").json() == []
    p = client.get("/api/progress").json()
    assert p["attempts"] == 0 and p["leaves"] == {}
    a = client.get("/api/analytics").json()
    assert a["attempts"] == 0 and a["streak"] == 0 and a["unfinished"] is None
    assert client.get("/api/subjects").json() == before                    # question bank untouched
    assert client.get("/api/settings").json().get("theme") == "dark"
    _answered(client)                                                       # app is fully usable again
    assert client.get("/api/progress").json()["attempts"] == 3


def test_reset_can_be_undone_by_restoring_the_backup(client):
    _answered(client)
    name = client.post("/api/progress/reset", json={"confirm": "RESET"}).json()["backup"]
    assert client.get("/api/progress").json()["attempts"] == 0
    assert client.post("/api/backups/restore", json={"name": name}).status_code == 200
    assert client.get("/api/progress").json()["attempts"] == 3
