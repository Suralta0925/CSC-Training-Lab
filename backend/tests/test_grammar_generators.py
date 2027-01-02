"""Grammar generators (A2, A3, A4): validity for every category, plus checks that do not reuse the generators' own data."""

import random
import re

import pytest
from app.generators import registry, verbal
from app.validators.question import validate

cmudict = (
    pytest.importorskip("cmudict", reason="install requirements-dev.txt for the a/an pronunciation check")
    if False
    else None
)
try:
    import cmudict as _cmu

    CMU = _cmu.dict()
except Exception:  # noqa: BLE001
    CMU = None


@pytest.fixture(scope="module", autouse=True)
def _register():
    registry.clear()
    verbal.register_grammar()
    yield
    registry.clear()


def keys():
    return sorted(registry.registered())


def gen(key, d, seed):
    r = random.Random(seed)
    return registry.get(key).generate(key, d, r).shuffled(r)


def ok(q):
    return q.options[q.answer]


def test_all_grammar_categories_registered_and_real():
    assert len(keys()) == 35
    assert sum(k.startswith("A2/") for k in keys()) == 8
    assert sum(k.startswith("A3/") for k in keys()) == 15
    assert (
        sum(k.startswith("A4/") for k in keys()) == 11
    )  # 9 plus two reused for Parallel sentence construction and Sentence transformation
    assert sum(k.startswith("A5/") for k in keys()) == 1  # Paragraph coherence and cohesion reuses the transitions item


def test_every_question_validates_at_every_difficulty_and_is_deterministic():
    problems = []
    for k in keys():
        for d in (1, 2, 3):
            for s in range(60):
                try:
                    q = gen(k, d, s * 17 + d)
                    e = validate(q)
                    if e:
                        problems.append((k, d, s, e))
                    assert q.content_hash() == gen(k, d, s * 17 + d).content_hash()
                except Exception as ex:  # noqa: BLE001
                    problems.append((k, d, s, repr(ex)))
    assert not problems, problems[:5]


def test_no_mid_sentence_capital_after_a_time_marker():
    for k in keys():
        for s in range(80):
            q = gen(k, 2, s)
            text = q.stem + " " + " ".join(q.options)
            assert not re.search(
                r"(Yesterday|Last week|Every week|Every morning), (The|Each|One|Both|Several|Neither|Everyone|Somebody|Nobody|Either|Many|Few|A few|Our|My)\b",
                text,
            ), text


# ---------------------------------------------------------------- subject-verb agreement
def head_is_plural(subject: str) -> bool:
    s = subject.strip().lower()
    if s.startswith(("neither the", "either the")):
        last = re.split(r" nor | or ", s)[-1]
        return last.split()[-1].endswith("s") and not last.endswith("ss")
    if re.match(r"(each|one|neither|either|everyone|somebody|nobody)\b", s):
        return False
    if re.match(r"(both|several|few|many|a few)\b", s):
        return True
    if " and " in s.split(" of ")[0]:
        return True
    head = re.split(r" (of|in|on|to|for|at|from) ", s)[0]
    return head.split()[-1].endswith("s")


def test_subject_verb_agreement_matches_an_independent_analysis():
    for key in ("A2/Subject-verb agreement", "A3/Subject-verb agreement errors"):
        n = 0
        for s in range(300):
            q = gen(key, 2, s)
            if key.startswith("A2"):
                m = re.search(r"“(Last week|Every week), (.+?) ___ (.+?)\.”", q.stem)
                subj, marker = m[2], m[1]
                verb = ok(q)
                sentence = f"{subj} {verb}"
            else:
                sentence = ok(q)
                m = re.match(r"(Last week|Every week), (.+?) (is|are|was|were|has|have|had)\b", sentence)
                subj, marker, verb = m[2], m[1], m[3]
            plural = head_is_plural(subj)
            past = marker == "Last week"
            allowed = {"was", "were", "had"} if past else {"is", "are", "has", "have"}
            assert verb in allowed, (sentence,)
            if verb not in ("had",):
                assert (verb in ("are", "were", "have")) == plural, (subj, verb)
            n += 1
        assert n == 300


# ---------------------------------------------------------------- articles via pronunciation
LETTER_VOWEL = set("AEFHILMNORSX")


def starts_with_vowel_sound(phrase: str) -> bool:
    first = re.split(r"[ -]", phrase)[0]
    if first.isupper() and len(first) > 1 or first == "X":
        return first[0] in LETTER_VOWEL
    w = first.lower()
    if w in CMU:
        return CMU[w][0][0][-1].isdigit()
    raise AssertionError(f"unknown word {w}")


@pytest.mark.skipif(CMU is None, reason="cmudict not installed (see requirements-dev.txt)")
def test_a_an_follows_pronunciation():
    for s in range(300):
        q = gen("A2/Articles", 1, s)
        art, rest = ok(q).split(" ", 1)
        assert (art == "an") == starts_with_vowel_sound(rest), ok(q)
        for o in q.options:
            if o != ok(q):
                a2, r2 = o.split(" ", 1)
                assert (a2 == "an") != starts_with_vowel_sound(r2), o


@pytest.mark.skipif(CMU is None, reason="cmudict not installed (see requirements-dev.txt)")
def test_article_error_leaf_has_exactly_one_wrong_sentence():
    for s in range(300):
        q = gen("A3/Incorrect article usage", 1, s)
        assert q.stem == "Which sentence uses the WRONG article?"
        wrong = []
        for o in q.options:
            m = re.search(r"\b(a|an) (\S.*?)[ .]", o + " ")
            art, rest = m[1], m[2]
            if (art == "an") != starts_with_vowel_sound(rest):
                wrong.append(o)
        assert wrong == [ok(q)], (q.options, ok(q))


# ---------------------------------------------------------------- tenses and pronouns
def test_irregular_verb_table_matches_known_forms():
    from app.generators.verbal.grammar import VERBS

    known = {
        "go": ("went", "gone"),
        "write": ("wrote", "written"),
        "take": ("took", "taken"),
        "begin": ("began", "begun"),
        "bring": ("brought", "brought"),
        "run": ("ran", "run"),
        "choose": ("chose", "chosen"),
        "forget": ("forgot", "forgotten"),
        "teach": ("taught", "taught"),
        "draw": ("drew", "drawn"),
        "do": ("did", "done"),
        "see": ("saw", "seen"),
        "break": ("broke", "broken"),
        "speak": ("spoke", "spoken"),
        "wear": ("wore", "worn"),
    }
    for v, (past, pp) in known.items():
        assert VERBS[v][1:3] == (past, pp), v


def test_tense_questions_use_the_form_the_signal_word_requires():
    from app.generators.verbal.grammar import VERBS

    for s in range(200):
        q = gen("A2/Verb tense consistency", 1, s)
        stem = q.stem
        base = next(b for b, f in VERBS.items() if ok(q) in (b, *f))
        s3, past, pp, ing = VERBS[base]
        want = (
            past
            if "Yesterday" in stem
            else pp
            if "has already" in stem
            else base
            if "will ___" in stem
            else ing
            if "is ___" in stem
            else s3
        )
        assert ok(q) == want, (stem, ok(q))
        assert {*q.options} <= {base, s3, past, pp, ing}


def test_pronoun_agreement_matches_noun():
    fem = ("Maria", "Ana", "Ms. Santos", "Mrs. Reyes", "Liza")
    masc = ("Pedro", "Mr. Cruz", "Ben", "Mr. Garcia", "Jose")
    for s in range(250):
        q = gen("A3/Pronoun reference errors", 1, s)
        sent = ok(q)
        if sent.startswith(fem):
            assert " her " in sent
        elif sent.startswith(masc):
            assert " his " in sent
        elif sent.startswith(("The clerks", "The applicants", "The employees", "The officers", "The visitors")):
            assert " their " in sent
        else:
            assert " its " in sent


# ---------------------------------------------------------------- tables with allowed sets
def test_prepositions_and_conjunctions_never_offer_an_acceptable_wrong_answer():
    from app.generators.verbal.grammar import CONJ, PREPS

    allowed = {t: a for t, a in PREPS}
    for s in range(250):
        q = gen("A2/Prepositions", 1, s)
        t = re.search(r"“(.+)”", q.stem)[1]
        assert ok(q) in allowed[t]
        assert all(o not in allowed[t] for o in q.options if o != ok(q)), (t, q.options)
    conj = {t: (set(o), set(w)) for t, o, w in CONJ}
    for s in range(250):
        q = gen("A2/Conjunctions", 1, s)
        t = re.search(r"“(.+)”", q.stem)[1]
        good, bad = conj[t]
        assert ok(q) in good and all(o in bad for o in q.options if o != ok(q))


def test_transition_words_signal_the_right_relationship():
    from app.generators.verbal.grammar import TRANS

    word_rel = {w: k for k, (ws, _) in TRANS.items() for w in ws}
    for s in range(250):
        q = gen("A2/Transitional words", 1, s)
        rel = word_rel[ok(q)]
        wrong_rels = {word_rel[o] for o in q.options if o != ok(q)}
        assert rel not in wrong_rels
        if rel in ("addition", "example"):
            assert not wrong_rels & {"addition", "example"}


# ---------------------------------------------------------------- A3
REDUNDANT = [
    "return back",
    "free gift",
    "past history",
    "end result",
    "completely finished",
    "repeat again",
    "instructions again",
    "merge together",
    "future plans",
    "close proximity",
    "unexpected surprise",
    "new innovation",
    "PIN number",
    "personal opinion",
    "join together",
    "true fact",
    "added bonus",
]


def test_redundancy_correct_option_has_no_redundant_phrase_and_wrongs_all_do():
    for s in range(200):
        q = gen("A3/Redundancy", 1, s)
        assert not any(p in ok(q) for p in REDUNDANT), ok(q)
        assert all(any(p in o for p in REDUNDANT) for o in q.options if o != ok(q)), q.options


def test_capitalization_wrongs_differ_only_by_case():
    for s in range(200):
        q = gen("A3/Capitalization", 1, s)
        assert all(o.lower() == ok(q).lower() and o != ok(q) for o in q.options if o != ok(q))
        words = re.findall(r"\b[A-Z][a-z]+", ok(q))
        assert (
            any(
                w in ok(q)
                for w in (
                    "Monday",
                    "Manila",
                    "Cebu",
                    "Davao",
                    "Baguio",
                    "Iloilo",
                    "Philippines",
                    "Friday",
                    "Tuesday",
                    "Wednesday",
                    "June",
                    "March",
                    "January",
                    "August",
                )
            )
            or words
        )


def test_fragments_and_run_ons():
    from app.generators.verbal.grammar2 import DEP, INDEP, NOUNP, PARTIC

    for s in range(200):
        q = gen("A3/Sentence fragments", 1, s)
        assert ok(q)[:-1] in INDEP
        assert all(o[:-1] in DEP + PARTIC + NOUNP for o in q.options if o != ok(q))
        q = gen("A3/Run-on sentences", 1, s)
        c = ok(q)
        assert c.count(";") == 1 or ", and " in c or re.search(r"\. [A-Z]", c)
        assert all(
            not re.search(r"; |, and |(?<!Mr)(?<!Ms)(?<!Mrs)\. [A-Z]", o) or "therefore" in o
            for o in q.options
            if o != ok(q)
        )


def test_dangling_modifier_options_put_a_person_first():
    from app.generators.verbal.grammar2 import DANGLE

    people = {x[1] for x in DANGLE}
    for s in range(120):
        q = gen("A3/Dangling modifiers", 1, s)
        after = ok(q).split(", ", 1)[1]
        assert any(after.startswith(p) for p in people)
        for o in q.options:
            if o != ok(q):
                assert not any(o.split(", ", 1)[1].startswith(p) for p in people)


# ---------------------------------------------------------------- A4
def passive_of(active: str) -> str:
    """Independent active→passive conversion for the sentence shapes the generator produces."""
    from app.generators.verbal.grammar import VERBS

    m = re.match(r"(.+?) (will )?(\w+) (the \w+)\.$", active)
    agent, fut, verb, obj = m[1], m[2], m[3], m[4]
    base = next(b for b, f in VERBS.items() if verb in (b, *f))
    pp = VERBS[base][2]
    plural_obj = obj.endswith("s")
    past = verb == VERBS[base][1]
    aux = "will be" if fut else ("were" if plural_obj else "was") if past else ("are" if plural_obj else "is")
    return f"{obj[0].upper() + obj[1:]} {aux} {pp} by {agent[0].lower() + agent[1:] if agent.startswith('The') else agent}."


def test_passive_voice_matches_independent_conversion():
    for s in range(300):
        q = gen("A4/Active and passive voice", 1, s)
        active = re.search(r"“(.+)”", q.stem)[1]
        assert ok(q) == passive_of(active), (active, ok(q), passive_of(active))


def test_reported_speech_options():
    deictic = re.compile(r"\b(tomorrow|yesterday|today|now| will | am | is )\b|said that I\b")
    for s in range(250):
        q = gen("A4/Direct and indirect speech", 1, s)
        assert not deictic.search(ok(q)), ok(q)
        assert " had had" not in ok(q)
        for o in q.options:
            if o != ok(q):
                assert deictic.search(o) or "had finished the" in o and "yesterday" in o, o


def clauses(sentence: str):
    subordinators = r"\b(because|although|when|if|since)\b|\bafter the meeting ended\b"
    dep = len(re.findall(subordinators, sentence, flags=re.I))
    indep = 1 + len(re.findall(r", (and|but|so) ", sentence))
    return indep, dep


def test_sentence_types_by_independent_clause_count():
    from app.generators.verbal.grammar2 import SIMPLE_EXTRA

    names = {
        "A4/Simple sentences": "simple",
        "A4/Compound sentences": "compound",
        "A4/Complex sentences": "complex",
        "A4/Compound-complex sentences": "compound-complex",
    }
    for key, kind in names.items():
        for s in range(200):
            q = gen(key, 1, s)
            if q.stem.startswith("Which"):
                sent, label = ok(q), kind
            else:
                sent, label = re.search(r"“(.+)”", q.stem)[1], ok(q)
            assert label == kind
            if sent in SIMPLE_EXTRA:
                continue
            i, d = clauses(sent)
            got = "compound-complex" if i > 1 and d else "compound" if i > 1 else "complex" if d else "simple"
            assert got == kind, (sent, i, d)


def test_clause_and_subject_predicate_questions():
    from app.generators.verbal.grammar2 import DEP, INDEP

    for s in range(150):
        q = gen("A4/Dependent clauses", 1, s)
        assert ok(q)[:-1] in DEP and all(o[:-1] in INDEP for o in q.options if o != ok(q))
        q = gen("A4/Independent clauses", 1, s)
        assert ok(q)[:-1] in INDEP and all(o[:-1] in DEP for o in q.options if o != ok(q))
        q = gen("A4/Subject and predicate", 1, s)
        sent = re.search(r"“(.+)”", q.stem)[1]
        assert sent.startswith(ok(q)) if "subject" in q.stem else sent[:-1].endswith(ok(q))


def test_served_through_the_exam_service(client):
    s = client.post(
        "/api/sessions", json={"mode": "topic", "leaf_keys": ["A2/Subject-verb agreement"], "count": 15, "seed": 4}
    ).json()
    assert s["total"] == 15 and all(q["answer"] is None for q in s["questions"])
    got = client.put(f"/api/sessions/{s['id']}/answers/0", json={"chosen": 0}).json()["questions"][0]
    assert got["is_correct"] == (got["chosen"] == got["answer"])


def test_a2_and_a3_feedback_carries_the_corrected_sentence_without_changing_identity():
    """Template-built A2/A3 items show the corrected sentence. Other builders (articles, modifiers, punctuation and so on) do not yet."""
    with_it = 0
    for k in keys():
        if not k.startswith(("A2/", "A3/")):
            continue
        q = gen(k, 1, 5)
        if "corrected" not in q.extra:
            continue
        with_it += 1
        corrected = q.extra["corrected"]
        assert corrected and "___" not in corrected
        assert (ok(q) in corrected) if q.stem.startswith("Choose the") else (corrected == ok(q))
        plain = q.content_hash()
        del q.extra["corrected"]
        assert q.content_hash() == plain
    assert with_it >= 10


def test_a3_sentence_items_show_the_correct_sentence_except_the_wrong_article_item():
    missing = []
    for k in keys():
        if not k.startswith("A3/"):
            continue
        for seed in range(6):
            q = gen(k, 1 + seed % 3, seed)
            if "corrected" not in q.extra:
                missing.append(k)
                break
            assert q.extra["corrected"] in q.options[q.answer] or q.options[q.answer] in q.extra["corrected"]
    assert missing == ["A3/Incorrect article usage"]


def test_transition_items_show_the_completed_sentence():
    for seed in range(8):
        q = gen("A2/Transitional words", 1 + seed % 3, seed)
        assert "___" not in q.extra["corrected"]
        assert ok(q) in q.extra["corrected"]
