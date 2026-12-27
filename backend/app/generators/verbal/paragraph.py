"""A5 paragraph organization, A2 sentence relationships and A4 phrase and arrangement generators."""

from itertools import permutations

from . import paragraph_data as P
from .bank import leaf, mcq
from .grammar import mid


def _num(sents):
    return "\n".join(f"{i}. {s}" for i, s in enumerate(sents, 1))


def _other(r, i):
    return r.choice([j for j in range(len(P.TOPICS)) if j != i])


def _topic(r):
    i = r.randrange(len(P.TOPICS))
    return i, P.TOPICS[i]


# ---------------------------------------------------------------- topic, details, conclusion, irrelevant
@leaf("A5/Topic sentences")
def topic_sentence(r, d, key):
    i, (t, det, c, irr) = _topic(r)
    body = " ".join(det + [c])
    j, k = r.sample([x for x in range(len(P.TOPICS)) if x != i], 2)
    wr = [r.choice(det), P.TOPICS[j][0], P.TOPICS[k][0]]
    return mcq(
        key,
        d,
        "Which sentence is the best topic sentence for the paragraph below?",
        t,
        wr,
        r,
        f"The paragraph is about one idea, “{t}”, and every other sentence supports it.",
        lambda w: "This sentence is too narrow or about a different subject.",
        passage=body,
        concept="Topic sentences",
        tip="The topic sentence names the main idea that all the other sentences develop.",
    )


@leaf("A5/Supporting details")
def supporting_detail(r, d, key):
    i, (t, det, c, irr) = _topic(r)
    ok = r.choice(det)
    j = _other(r, i)
    return mcq(
        key,
        d,
        f"Which sentence best supports the topic sentence “{t}”?",
        ok,
        list(irr) + [P.TOPICS[j][2]],
        r,
        "It gives a specific reason or example that develops the topic sentence.",
        lambda w: "This sentence does not develop the topic sentence.",
        concept="Supporting details",
        tip="A supporting detail gives a reason, fact, or example for the main idea.",
    )


@leaf("A5/Concluding sentences")
def concluding(r, d, key):
    i, (t, det, c, irr) = _topic(r)
    j, k = r.sample([x for x in range(len(P.TOPICS)) if x != i], 2)
    body = " ".join([t] + det[:3])
    return mcq(
        key,
        d,
        "Which sentence is the best concluding sentence for the paragraph below?",
        c,
        [det[3], P.TOPICS[j][2], P.TOPICS[k][2]],
        r,
        "It sums up the paragraph's main idea and closes the thought.",
        lambda w: "This sentence is either another detail or about a different subject.",
        passage=body,
        concept="Concluding sentences",
        tip="A concluding sentence restates or sums up the main idea; it does not add a new detail or change the subject.",
    )


@leaf("A5/Identifying irrelevant sentences")
def irrelevant(r, d, key):
    i, (t, det, c, irr) = _topic(r)
    body = [t] + r.sample(det, 3) + [c]
    bad = r.choice(irr)
    pos = r.randrange(1, len(body) + 1)  # 0-based index where the stray sentence goes, never first
    body.insert(pos, bad)
    nums = [str(n) for n in range(2, len(body) + 1)]
    ok = str(pos + 1)
    return mcq(
        key,
        d,
        "Which numbered sentence does not belong in the paragraph?",
        f"Sentence {ok}",
        [f"Sentence {n}" for n in nums],
        r,
        "It is not about the main idea of the paragraph.",
        lambda w: "This sentence develops the main idea of the paragraph.",
        passage=_num(body),
        concept="Unity in a paragraph",
        tip="Every sentence should support the topic sentence; cut the one that drifts to another subject.",
    )


# ---------------------------------------------------------------- organization patterns
def _orders(r, n, correct):
    base = list(range(n))
    cands = [p for p in permutations(base) if list(p) != base]
    return r.sample(cands, 3), base


def order_q(r, d, key, sents, concept, tip, stem):
    n = len(sents)
    idx = list(range(n))
    r.shuffle(idx)
    if idx == sorted(idx):
        idx = idx[1:] + idx[:1]
    shown = [sents[i] for i in idx]  # shown[k] is original sentence idx[k]
    pos_of = {orig: k + 1 for k, orig in enumerate(idx)}
    correct = "-".join(str(pos_of[o]) for o in range(n))
    wrongs: set[str] = set()
    while len(wrongs) < 3:
        p = list(range(n))
        r.shuffle(p)
        w = "-".join(str(pos_of[o]) for o in p)
        if w != correct:
            wrongs.add(w)
    q = mcq(
        key,
        d,
        stem,
        correct,
        sorted(wrongs),
        r,
        "Following the signal words and the way each sentence builds on the one before gives this order.",
        lambda w: (
            "In this order, a sentence refers to something that has not yet been introduced or a signal word is out of place."
        ),
        passage=_num(shown),
        concept=concept,
        tip=tip,
    )
    return q


def _pattern_q(r, d, key, pat, concept, tip, allow_order=True):
    paras = P.PATTERN_DATA[pat]
    sents = r.choice(paras)
    if allow_order and pat in P.ORDERABLE and r.random() < 0.5:
        return order_q(
            r,
            d,
            key,
            sents,
            concept,
            tip,
            "Arrange the sentences into a well-organized paragraph. Which order is correct?",
        )
    others = [P.PATTERN_NAMES[k] for k in P.PATTERN_NAMES if k != pat]
    return mcq(
        key,
        d,
        "How is the paragraph below organized?",
        P.PATTERN_NAMES[pat],
        others,
        r,
        f"The signal words and the way the ideas are arranged show {P.PATTERN_NAMES[pat].lower()}.",
        lambda w: "The paragraph is not arranged this way.",
        passage=" ".join(sents),
        concept=concept,
        tip=tip,
    )


TIPS = {
    "chronological": "Look for time words: first, next, then, after, finally.",
    "spatial": "Look for place words: above, beside, behind, to the left, in the center.",
    "importance": "Look for words that rank ideas: least important, more important, most important.",
    "cause": "Look for because, as a result, consequently, therefore.",
    "compare": "Look for both, similarly, however, unlike, on the other hand.",
    "problem": "Look for the problem first, then words such as solution, answer, if, then.",
}
for pat, name in [
    ("chronological", "Chronological organization"),
    ("spatial", "Spatial organization"),
    ("importance", "Order of importance"),
    ("cause", "Cause-and-effect organization"),
    ("compare", "Compare-and-contrast organization"),
    ("problem", "Problem-and-solution organization"),
]:

    def _make(pat=pat, name=name):
        def fn(r, d, key):
            return _pattern_q(r, d, key, pat, name, TIPS[pat])

        return fn

    leaf(f"A5/{name}")(_make())


@leaf("A5/Sentence sequencing")
def sequencing(r, d, key):
    pat = r.choice(P.ORDERABLE)
    return order_q(
        r,
        d,
        key,
        r.choice(P.PATTERN_DATA[pat]),
        "Sentence sequencing",
        "Find the opening sentence first, then follow signal words and pronoun references.",
        "The sentences below are out of order. Which sequence makes the best paragraph?",
    )


# ---------------------------------------------------------------- A2 sentence relationships
@leaf("A2/Logical sentence relationships")
def relationship(r, d, key):
    rel = r.choice(sorted(P.RELATIONS))
    a, b = r.choice(P.RELATIONS[rel])
    return mcq(
        key,
        d,
        f"What is the relationship of the second sentence to the first? “{a} {b}”",
        rel,
        [x for x in P.RELATIONS if x != rel],
        r,
        f"The second sentence shows {rel.lower()}.",
        lambda w: f"The second sentence does not show {w.lower()}.",
        concept="Logical relationships between sentences",
        tip="Ask what the second sentence does: gives a result, a contrast, an extra idea, an example, a later event, or a condition.",
    )


# ---------------------------------------------------------------- A4 phrase identification, arrangement, reuse of grammar families
@leaf("A4/Phrase identification")
def phrase_id(r, d, key):
    s, ph, t = r.choice(P.PHRASES)
    return mcq(
        key,
        d,
        f"In the sentence “{s}” what kind of phrase is “{ph}”?",
        t,
        list(P.PHRASE_DEF),
        r,
        f"“{ph}” is a {t}: it is {P.PHRASE_DEF[t]}.",
        lambda w: f"A {w} is {P.PHRASE_DEF[w]}; “{ph}” is not that.",
        concept="Phrases",
        tip="Check the first word and the job of the phrase in the sentence.",
    )


@leaf("A4/Logical arrangement of sentence components")
def arrange(r, d, key):
    s, v, o = r.choice(P.SVO)
    parts = [s, v, o]
    ok = f"{s} {v} {o}."
    wr = [f"{v.capitalize()} {mid(s)} {o}.", f"{s} {o} {v}.", f"{v.capitalize()} {o} {mid(s)}."]
    shown = parts[:]
    r.shuffle(shown)
    return mcq(
        key,
        d,
        f"Arrange the parts into a correct sentence: “{' / '.join(shown)}”",
        ok,
        wr,
        r,
        "English puts the subject first, then the verb, then the object.",
        lambda w: "The parts are not in subject, verb, object order.",
        concept="Sentence order",
        tip="Find who does the action (subject), the action (verb), then what receives it (object).",
    )
