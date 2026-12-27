"""WordNet vocabulary generators: quality screens, offline operation and graceful absence of the corpus."""

import contextlib
import random
import socket

import pytest
from app.generators import registry
from app.generators.base import GenerationError
from app.generators.verbal import lexicon, register_all
from app.generators.verbal.wordnet_vocab import ANT, ANTC, DEF, SYN, SYNC, WordNetVocab
from app.services import wordnet_status
from app.validators.question import validate

pytestmark = pytest.mark.skipif(not wordnet_status.available(), reason="WordNet corpus not installed")
LEAVES = [SYN, ANT, DEF, SYNC, ANTC]


@pytest.fixture(scope="module")
def lx():
    return lexicon.get()


@pytest.fixture(scope="module")
def questions(lx):
    g, out = WordNetVocab(), {}
    for leaf in LEAVES:
        out[leaf] = []
        for s in range(150):
            with contextlib.suppress(GenerationError):
                out[leaf].append(g.generate(leaf, (s % 3) + 1, random.Random(s)))
    return out


def test_wordnet_is_available_offline_and_lexicon_has_all_parts_of_speech(lx):
    assert {p for p, _ in lx.entries} == {"a", "n", "v"}
    assert sum(len(v) for v in lx.entries.values()) > 5000


def test_generators_work_with_the_network_disabled(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("network access attempted")

    monkeypatch.setattr(socket.socket, "connect", boom)
    monkeypatch.setattr(socket, "create_connection", boom)
    g = WordNetVocab()
    for leaf in LEAVES:
        ok = 0
        for s in range(30):
            try:
                g.generate(leaf, 2, random.Random(s))
                ok += 1
            except GenerationError:
                pass
        assert ok >= 20, leaf


@pytest.mark.parametrize("leaf", LEAVES)
def test_questions_are_valid_and_mostly_succeed(questions, leaf):
    qs = questions[leaf]
    assert len(qs) >= 120, f"{leaf}: only {len(qs)}/150 draws produced a question"
    for q in qs:
        assert validate(q) == [], (q.stem, validate(q))


@pytest.mark.parametrize("leaf,minimum", [(SYN, 100), (ANT, 100), (DEF, 80), (SYNC, 80), (ANTC, 45)])
def test_variety(questions, leaf, minimum):
    assert len({q.stem for q in questions[leaf]}) >= minimum


def test_no_blocked_words_anywhere(questions):
    for qs in questions.values():
        for q in qs:
            import re

            target = set(re.findall(r"[A-Z]{4,}", q.stem))
            words = {o.lower() for o in q.options if " " not in o} | {w.lower() for w in target}
            assert not (words & lexicon.BLOCKED), (q.stem, words & lexicon.BLOCKED)
            assert not lexicon.GLOSS_BAD.search(" ".join(q.options + q.explanations)), q.stem


def test_options_are_base_forms_for_word_questions(lx, questions):
    from nltk.corpus import wordnet as wn

    for q in questions[SYN] + questions[ANT]:
        for o in q.options:
            if " " not in o:
                assert any(wn.morphy(o, p) == o for p in ("n", "v", "a")), (q.stem, o)


def test_distractors_are_never_synonyms_or_antonyms_of_the_target(lx, questions):
    from nltk.corpus import wordnet as wn

    for q in questions[SYN]:
        if "closest in meaning" not in q.stem and "synonym" not in q.stem and "almost the same" not in q.stem:
            continue
        target = q.stem.split()[-1].strip("?.").lower() if "?" in q.stem else q.stem.split()[-1].strip(".").lower()
        close = set()
        for s in wn.synsets(target):
            close |= {lf.name() for lf in s.lemmas()}
            for r in s.similar_tos() + s.also_sees():
                close |= {lf.name() for lf in r.lemmas()}
        assert not (set(q.options[1:]) & close), (q.stem, set(q.options[1:]) & close)


def test_antonym_questions_include_a_synonym_trap_when_available(questions):
    traps = sum(1 for q in questions[ANT] if "is a synonym, not an antonym" in " ".join(q.explanations))
    assert traps >= 5  # traps appear whenever the word also has a known synonym


def test_correct_answer_matches_wordnet_for_antonyms(questions):
    from nltk.corpus import wordnet as wn

    checked = 0
    for q in questions[ANT]:
        word = q.stem.replace("?", "").replace(".", "").split()[-1].lower()
        ants = {a.name() for s in wn.synsets(word) for lf in s.lemmas() for a in lf.antonyms()}
        assert q.options[q.answer] in ants, (word, q.options[q.answer])
        checked += 1
    assert checked > 100


def test_missing_corpus_disables_generators_without_crashing(monkeypatch):
    registry.clear()
    monkeypatch.setattr(wordnet_status, "available", lambda: False)
    assert register_all() is False and registry.get(SYN) is None


def test_service_uses_generator_when_registered(client):
    registry.register(WordNetVocab())
    r = client.post("/api/sessions", json={"mode": "topic", "leaf_keys": [SYN], "count": 25, "seed": 4}).json()
    assert r["total"] == 25 and len({q["stem"] for q in r["questions"]}) >= 20
