"""`extra` can hold answer-revealing feedback (worked steps, corrected sentence, source reference), so the API sends it after reveal only."""

from datetime import datetime

from app.models import ExamSession, SessionQuestion, UserAnswer
from app.services.views import STIMULUS_KEYS, session_view, visible_extra

FEEDBACK = {
    "steps": ["25% of 240 is 240 / 4 = 60"],
    "corrected": "He goes home.",
    "ref": "Art. II, Sec. 2",
    "word_keys": [["a", "b"]],
}
STIMULUS = {
    "figs": ["x"],
    "cols": 3,
    "table": {"head": ["a"], "rows": [["1"]]},
    "chart": {"type": "bar", "labels": ["a"], "values": [1]},
}


def test_visible_extra_keeps_only_stimulus_before_reveal():
    assert visible_extra({**STIMULUS, **FEEDBACK}, revealed=False) == STIMULUS
    assert visible_extra({**STIMULUS, **FEEDBACK}, revealed=True) == {**STIMULUS, **FEEDBACK}
    assert visible_extra(None, revealed=False) == {} and visible_extra({}, revealed=True) == {}
    assert set(STIMULUS) == STIMULUS_KEYS  # a new stimulus key must be added on purpose


def _session(answered: bool, mode="topic", submitted=False) -> ExamSession:
    snap = {
        "leaf": "B1/x",
        "difficulty": 1,
        "stem": "What is 25% of 240?",
        "options": ["60", "50", "40", "70"],
        "answer": 0,
        "explanations": ["25% is a quarter.", "a", "b", "c"],
        "extra": {**STIMULUS, **FEEDBACK},
        "concept": "Percent",
        "tip": "Divide by 4.",
    }
    ans = UserAnswer(chosen_position=1, is_correct=False, answered_at=datetime.now()) if answered else None
    sq = SessionQuestion(
        position=0, snapshot_json=snap, answer=ans, category_id=1, content_hash="h", marked_for_review=False
    )
    s = ExamSession(id=1, label="t", mode=mode, started_at=datetime.now(), total=1, questions=[sq])
    s.submitted_at = datetime.now() if submitted else None
    return s


def test_numerical_feedback_is_complete_after_reveal_and_hidden_before():
    before = session_view(_session(answered=False)).questions[0]
    assert before.extra == STIMULUS and before.answer is None and before.explanations is None and before.tip is None
    after = session_view(_session(answered=True)).questions[0]  # practice: revealed as soon as answered
    assert after.answer == 0 and after.explanations[0] == "25% is a quarter." and after.concept == "Percent"
    assert after.extra["steps"] == FEEDBACK["steps"] and after.extra["corrected"] == "He goes home."
    assert after.extra["table"] == STIMULUS["table"]


def test_timed_exam_keeps_feedback_hidden_until_submit():
    mid = session_view(_session(answered=True, mode="mock")).questions[0]
    assert mid.answer is None and mid.extra == STIMULUS
    done = session_view(_session(answered=True, mode="mock", submitted=True)).questions[0]
    assert done.extra["steps"] == FEEDBACK["steps"] and done.answer == 0


def test_api_never_sends_the_corrected_sentence_before_the_answer(client):
    r = client.post(
        "/api/sessions", json={"mode": "topic", "leaf_keys": ["A3/Faulty parallelism"], "count": 2, "seed": 3}
    )
    assert r.status_code == 201
    s = r.json()
    assert all("corrected" not in q["extra"] for q in s["questions"])
    shown = client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 0}).json()["questions"][0]
    assert shown["extra"]["corrected"] == shown["options"][shown["answer"]]
    later = client.get(f"/api/sessions/{s['id']}").json()["questions"]
    assert "corrected" in later[0]["extra"] and "corrected" not in later[1]["extra"]


def test_api_keeps_stimulus_data_for_table_questions(client):
    r = client.post(
        "/api/sessions", json={"mode": "topic", "leaf_keys": ["C2/Truth tables/Conjunction"], "count": 3, "seed": 1}
    )
    assert r.status_code == 201, r.text
    assert any(q["extra"].get("table") for q in r.json()["questions"])
