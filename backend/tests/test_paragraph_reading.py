"""A5 paragraph, A6 reading, A2 relationships and the new A4 generators."""

import random
import re

import pytest
from app.generators import registry
from app.generators import verbal as V
from app.generators.verbal import paragraph_data as P
from app.generators.verbal import reading_data as R
from app.validators.question import validate


@pytest.fixture(scope="module", autouse=True)
def _register():
    registry.clear()
    V.register_grammar()
    V.register_vocab()
    yield
    registry.clear()


def gen(key, d, seed):
    r = random.Random(seed)
    return registry.get(key).generate(key, d, r).shuffled(r)


def ok(q):
    return q.options[q.answer]


def new_keys():
    return [
        k
        for k in registry.registered()
        if k.startswith(("A5/", "A6/"))
        or k
        in (
            "A2/Logical sentence relationships",
            "A4/Phrase identification",
            "A4/Logical arrangement of sentence components",
            "A4/Parallel sentence construction",
            "A4/Sentence transformation",
        )
    ]


def test_all_a5_a6_leaves_are_registered():
    ks = new_keys()
    assert sum(k.startswith("A5/") for k in ks) == 12 and sum(k.startswith("A6/") for k in ks) == 15 and len(ks) == 32


def test_every_question_is_valid_and_reproducible():
    bad = []
    for k in new_keys():
        for d in (1, 2, 3):
            for s in range(60):
                q = gen(k, d, s * 11 + d)
                e = validate(q)
                if e:
                    bad.append((k, e))
                assert q.content_hash() == gen(k, d, s * 11 + d).content_hash()
    assert not bad, bad[:3]


def test_irrelevant_sentence_number_points_at_the_off_topic_sentence():
    offtopic = {s for t in P.TOPICS for s in t[3]}
    for s in range(200):
        q = gen("A5/Identifying irrelevant sentences", 1, s)
        lines = dict(re.findall(r"(\d+)\. (.+)", q.passage))
        n = re.search(r"\d+", ok(q))[0]
        assert lines[n] in offtopic
        assert sum(1 for v in lines.values() if v in offtopic) == 1
        assert n != "1"


def test_ordering_questions_rebuild_the_original_order():
    originals = [tuple(x) for v in P.PATTERN_DATA.values() for x in v]
    for key in (
        "A5/Sentence sequencing",
        "A5/Chronological organization",
        "A5/Order of importance",
        "A5/Cause-and-effect organization",
        "A5/Problem-and-solution organization",
    ):
        n = 0
        for s in range(200):
            q = gen(key, 1, s)
            if "Arrange" not in q.stem and "out of order" not in q.stem:
                continue
            shown = [m[1] for m in re.findall(r"(\d+)\. (.+)", q.passage)]
            order = [int(x) - 1 for x in ok(q).split("-")]
            assert tuple(shown[i] for i in order) in originals, (key, ok(q))
            assert len({*q.options}) == 4
            n += 1
        assert n > 20, key


def test_topic_concluding_and_support_questions_use_the_right_pieces():
    tops = {t[0]: t for t in P.TOPICS}
    for s in range(200):
        q = gen("A5/Topic sentences", 1, s)
        t = tops[ok(q)]
        assert q.passage == " ".join(t[1] + [t[2]])
        q = gen("A5/Concluding sentences", 1, s)
        assert ok(q) in {t[2] for t in P.TOPICS} and q.passage.split(" ")[0]
        topic = next(t for t in P.TOPICS if q.passage.startswith(t[0]))
        assert ok(q) == topic[2] and topic[1][3] in q.options
        q = gen("A5/Supporting details", 1, s)
        topic = next(t for t in P.TOPICS if t[0] in q.stem)
        assert ok(q) in topic[1] and all(o not in topic[1] for o in q.options if o != ok(q))


def test_sentence_relationship_and_phrase_tables():
    for s in range(150):
        q = gen("A2/Logical sentence relationships", 1, s)
        a, b = re.search(r"“(.+?\.) (.+?\.)”", q.stem).groups()
        assert (a, b) in P.RELATIONS[ok(q)]
        assert all((a, b) not in P.RELATIONS[o] for o in q.options if o != ok(q))
    for sent, phrase, _typ in P.PHRASES:
        assert phrase in sent
    for s in range(150):
        q = gen("A4/Phrase identification", 1, s)
        sent, phrase = re.search(r"“(.+?)” what kind of phrase is “(.+?)”", q.stem).groups()
        assert (sent, phrase, ok(q)) in P.PHRASES


def test_arrangement_options_only_the_subject_verb_object_order_is_correct():
    for s in range(100):
        q = gen("A4/Logical arrangement of sentence components", 1, s)
        sv = next(x for x in P.SVO if ok(q) == f"{x[0]} {x[1]} {x[2]}.")
        assert all(
            not o.startswith(sv[0]) or o.split(sv[0])[1].strip().startswith(sv[2]) for o in q.options if o != ok(q)
        )


def test_reading_data_is_internally_consistent():
    for p in R.PASSAGES:
        text = p["text"]
        for sent in p["facts"] + p["opinions"] + [p["claim"][1]]:
            assert sent in text
        assert not set(p["facts"]) & set(p["opinions"])
        assert p["vocab"][0] in text and p["vocab"][1] not in p["vocab"][2]
        assert p["purpose"] in R.PURPOSES
        assert p["main"] not in p["main_wrong"] and len(p["main_wrong"]) == 3 and len(p["facts"]) >= 1
        for _q, a, w in p["details"]:
            assert a not in w and len(w) == 3
        for a, w in p["infer"]:
            assert a not in w and len(w) == 3
        assert p["cause"][1] not in p["cause"][2]
    assert len({p["title"] for p in R.PASSAGES}) == len(R.PASSAGES)
    for f in R.FIL:
        assert (
            f["main"] not in f["main_wrong"]
            and f["detail"][1] not in f["detail"][2]
            and f["cause"][1] not in f["cause"][2]
        )


def test_fact_and_opinion_answers_come_from_the_right_side():
    facts = {f for p in R.PASSAGES for f in p["facts"]}
    ops = {o for p in R.PASSAGES for o in p["opinions"]}
    for s in range(200):
        q = gen("A6/Fact versus opinion", 1, s)
        if "opinion" in q.stem:
            assert ok(q) in ops and all(o in facts for o in q.options if o != ok(q))
        else:
            assert ok(q) in facts and all(o in ops for o in q.options if o != ok(q))


def test_passage_questions_carry_their_passage():
    texts = {p["text"] for p in R.PASSAGES} | {p["text"] for p in R.FIL}
    for key in [k for k in new_keys() if k.startswith("A6/")]:
        for s in range(30):
            q = gen(key, 1, s)
            if key.endswith("Fact versus opinion") and not q.passage:
                continue
            assert q.passage in texts, key


def test_a6_passage_reaches_the_client(client):
    s = client.post(
        "/api/sessions", json={"mode": "topic", "leaf_keys": ["A6/Main idea identification"], "count": 5, "seed": 3}
    ).json()
    assert s["total"] == 5 and all(q["passage"] for q in s["questions"])
