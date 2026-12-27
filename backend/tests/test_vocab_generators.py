"""A1 vocabulary generators: structural validity, plus checks against independent sources (cmudict) and word-shape rules."""

import random
import re

import pytest
from app.generators import registry
from app.generators import verbal as V
from app.generators.verbal import vocab_data as D1
from app.generators.verbal import vocab_data2 as D2
from app.validators.question import validate

try:
    import cmudict

    CMU = cmudict.dict()
except Exception:  # noqa: BLE001
    CMU = None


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


A1 = [
    k
    for k in [
        "A1/Homonyms",
        "A1/Homophones",
        "A1/Context clues/Example clues",
        "A1/Context clues/Inference clues",
        "A1/Word knowledge/Denotation and connotation",
        "A1/Word knowledge/Idiomatic expressions",
        "A1/Word knowledge/Commonly confused words",
        "A1/Word knowledge/Prefixes and suffixes",
        "A1/Word knowledge/Root words",
        "A1/Word knowledge/Figurative language",
        "A1/Word knowledge/Filipino vocabulary and word meanings",
        "A2/Contextual vocabulary",
    ]
]


def test_every_a1_leaf_is_registered_and_valid():
    problems = []
    for k in A1:
        assert registry.get(k) is not None, k
        for d in (1, 2, 3):
            for s in range(80):
                q = gen(k, d, s * 7 + d)
                e = validate(q)
                if e:
                    problems.append((k, e))
                assert q.content_hash() == gen(k, d, s * 7 + d).content_hash()
    assert not problems, problems[:3]


@pytest.mark.skipif(CMU is None, reason="cmudict not installed")
def test_homophone_table_is_pronounced_the_same():
    def prons(w):
        return {
            tuple(re.sub(r"\d", "", x).replace("EH", "AH") for x in p) for p in CMU.get(w, [])
        }  # unstressed AH/EH are the same sound in speech

    bad = [(a, b) for a, _, b, _ in D1.HOMOPHONES if a in CMU and b in CMU and not (prons(a) & prons(b))]
    assert not bad, bad


@pytest.mark.skipif(CMU is None, reason="cmudict not installed")
def test_homophone_wrong_options_do_not_sound_alike():
    def prons(w):
        return {
            tuple(re.sub(r"\d", "", x).replace("EH", "AH") for x in p) for p in CMU.get(w, [])
        }  # unstressed AH/EH are the same sound in speech

    for s in range(300):
        q = gen("A1/Homophones", 1, s)
        m = re.match(r"Which word is a homophone of “(.+?)”", q.stem)
        if not m:
            continue
        a = m[1]
        assert prons(a) & prons(ok(q)) or a not in CMU
        for o in q.options:
            if o != ok(q) and o in CMU and a in CMU:
                assert not prons(a) & prons(o), (a, o)


def test_confused_word_sentences_have_exactly_the_listed_answer():
    seen = set()
    for sent, correct, wrongs, _why in D1.CONFUSED:
        assert correct not in wrongs and len(set(wrongs)) == 3 and sent.count("___") == 1
        assert (sent, correct) not in seen
        seen.add((sent, correct))
    for s in range(200):
        q = gen("A1/Word knowledge/Commonly confused words", 1, s)
        sent = re.search(r"“(.+)”", q.stem)[1]
        row = next(x for x in D1.CONFUSED if x[0] == sent)
        assert ok(q) == row[1] and set(q.options) == {row[1], *row[2]}


def test_prefix_and_suffix_examples_really_have_the_affix():
    for af, (_m, words) in D2.PREFIXES.items():
        assert all(w.lstrip("ex-").startswith(af.strip("-")) or w.startswith(af.strip("-")) for w in words), af
    for af, (_m, words) in D2.SUFFIXES.items():
        assert all(w.endswith(af.strip("-")) for w in words), af
    for s in range(300):
        q = gen("A1/Word knowledge/Prefixes and suffixes", 1, s)
        m = re.search(r"Which word contains the (prefix|suffix) that means “(.+?)”", q.stem)
        if not m:
            continue
        table = D2.PREFIXES if m[1] == "prefix" else D2.SUFFIXES
        af = next(k for k, (mean, _) in table.items() if mean == m[2])
        bare = af.strip("-")
        has = (lambda w: w.startswith(bare)) if m[1] == "prefix" else (lambda w: w.endswith(bare))
        assert has(ok(q))
        assert not any(has(o) for o in q.options if o != ok(q)), q.options
        near = [
            k
            for k, (mm, _) in table.items()
            if set(re.split(r"[ ,]+", mm)) & set(re.split(r"[ ,]+", m[2])) - {"of", "or", "to", "a", "the", "in", "and"}
        ]
        near_words = {w for k in near for w in table[k][1]}
        assert not near_words & {o for o in q.options if o != ok(q)}, (m[2], q.options)


def test_root_questions_never_offer_a_word_with_that_root():
    for s in range(400):
        q = gen("A1/Word knowledge/Root words", 1, s)
        m = re.search(r"Which word contains a root meaning “(.+?)”", q.stem)
        if not m:
            continue
        root = next(k for k, (mean, _) in D2.ROOTS.items() if mean == m[1])
        assert root in ok(q)
        assert all(root not in o for o in q.options if o != ok(q)), (root, q.options)


def test_root_meanings_in_distractors_do_not_overlap_the_answer():
    for s in range(300):
        q = gen("A1/Word knowledge/Root words", 1, s)
        if "What does it mean" in q.stem or "Which meaning" in q.stem:
            words = set(ok(q).split(", "))
            for o in q.options:
                if o != ok(q):
                    assert not words & set(o.split(", ")), q.options


def test_sense_sentences_use_the_word_and_only_the_listed_sense():
    for w, senses in D1.SENSES.items():
        assert len(senses) >= 2 and len({m for m, _ in senses}) == len(senses)
        for _m, sent in senses:
            assert re.search(rf"\b{w}\b", sent, re.I), (w, sent)
    for s in range(200):
        q = gen("A1/Homonyms", 1, s)
        sent = re.search(r"“(.+?)” what does", q.stem)[1]
        word = re.search(r"what does “(.+?)” mean", q.stem)[1]
        meaning = next(m for m, st in D1.SENSES[word] if st == sent)
        assert ok(q) == meaning


def test_figures_of_speech_sentences_are_not_reused_across_types():
    flat = [s for v in D2.FIGURES.values() for s in v]
    assert len(flat) == len(set(flat))
    for s in range(200):
        q = gen("A1/Word knowledge/Figurative language", 1, s)
        if q.stem.startswith("Which figure"):
            sent = re.search(r"“(.+)”", q.stem)[1]
            assert sent in D2.FIGURES[ok(q)]
        else:
            t = re.search(r"contains an? (\w+)\?", q.stem)[1]
            assert ok(q) in D2.FIGURES[t] and all(o not in D2.FIGURES[t] for o in q.options if o != ok(q))
    for s in D2.FIGURES["simile"]:
        assert re.search(r"\b(like|as)\b", s)
    for s in D2.FIGURES["metaphor"]:
        assert not re.search(r"\b(like|as)\b", s)


def test_connotation_groups_are_distinct_words():
    words = [w for g in D2.CONNOTE for w in g]
    assert len(words) == len(set(words))


def test_filipino_tables_have_no_conflicting_pairs():
    ops = {frozenset(p) for p in D2.FIL_OPPOSITES}
    syn = {frozenset(p) for p in D2.FIL_SYNONYMS}
    assert not ops & syn
    for s in range(200):
        q = gen("A1/Word knowledge/Filipino vocabulary and word meanings", 1, s)
        m = re.search(r"kasalungat ng salitang “(.+?)”", q.stem)
        if m:
            assert frozenset((m[1], ok(q))) in ops
            assert all(frozenset((m[1], o)) not in ops for o in q.options if o != ok(q))
        m = re.search(r"kasingkahulugan ng salitang “(.+?)”", q.stem)
        if m:
            assert frozenset((m[1], ok(q))) in syn
            assert all(frozenset((m[1], o)) not in syn for o in q.options if o != ok(q))


def test_idiom_and_clue_tables_have_unique_meanings():
    ms = [m for _, m, _ in D1.IDIOMS]
    assert len(ms) == len(set(ms))
    assert len({m for _, m, _, _ in D2.CLUES}) == len(D2.CLUES)
    for w, _m, ex, inf in D2.CLUES:
        assert w in ex.lower() or w in inf.lower()
        assert w in inf.lower() and (w in ex.lower())
