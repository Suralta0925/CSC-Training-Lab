"""A1 vocabulary generators plus contextual-vocabulary items shared with A2 and A6."""

import re

from . import vocab_data as D1
from . import vocab_data2 as D2
from .bank import leaf, mcq

HOMOPHONE_WORDS = [w for a, _, b, _ in D1.HOMOPHONES for w in (a, b)]


def _classes() -> dict[str, set[str]]:
    """Words that sound alike (the table lists 'site' with both 'cite' and 'sight')."""
    cls: dict[str, set[str]] = {}
    for a, _, b, _ in D1.HOMOPHONES:
        merged = cls.get(a, {a}) | cls.get(b, {b})
        for w in merged:
            cls[w] = merged
    return cls


SOUND_CLASS = _classes()


def _pair(r):
    a, ga, b, gb = r.choice(D1.HOMOPHONES)
    return (a, ga, b, gb) if r.random() < 0.5 else (b, gb, a, ga)


# ---------------------------------------------------------------- homophones
@leaf("A1/Homophones")
def homophone_of(r, d, key):
    a, ga, b, gb = _pair(r)
    pool = [w for w in HOMOPHONE_WORDS if w not in SOUND_CLASS[a]]
    return mcq(
        key,
        d,
        f"Which word is a homophone of “{a}” (sounds the same but is spelled differently and means something else)?",
        b,
        pool,
        r,
        f"“{b}” sounds like “{a}” but means “{gb}”, while “{a}” means “{ga}”.",
        lambda w: f"“{w}” does not sound like “{a}”.",
        concept="Homophones",
        tip="Homophones sound the same, differ in spelling and meaning. Link the meaning to the spelling.",
    )


@leaf("A1/Homophones")
def homophone_meaning(r, d, key):
    a, ga, b, gb = _pair(r)
    pool = [w for w in HOMOPHONE_WORDS if w not in SOUND_CLASS[a]]
    return mcq(
        key,
        d,
        f"Which word means “{gb}”?",
        b,
        [a] + r.sample(pool, 3),
        r,
        f"“{b}” means “{gb}”. Its homophone “{a}” means “{ga}”.",
        lambda w: f"“{w}” means “{ga}”." if w == a else f"“{w}” has a different meaning.",
        concept="Homophones",
        tip="When two words sound alike, decide from the meaning which spelling you need.",
    )


# ---------------------------------------------------------------- senses (homonyms, contextual vocabulary)
def sense_item(r):
    w = r.choice(sorted(D1.SENSES))
    senses = D1.SENSES[w]
    i = r.randrange(len(senses))
    return w, senses, i


def sense_pool(w):
    return [m for k, v in D1.SENSES.items() if k != w for m, _ in v]


def sense_q(
    r,
    d,
    key,
    stem_fmt,
    passage_fn=None,
    concept="Homonyms",
    tip="Read the whole sentence; the other words show which meaning fits.",
):
    w, senses, i = sense_item(r)
    meaning, sentence = senses[i]
    others = [m for j, (m, _) in enumerate(senses) if j != i]
    pool = others + r.sample(sense_pool(w), 3)
    q = mcq(
        key,
        d,
        stem_fmt.format(w=w, s=sentence),
        meaning,
        pool,
        r,
        f"In “{sentence}” the word “{w}” means “{meaning}”.",
        lambda m: (
            f"“{w}” can mean “{m}”, but that meaning does not fit this sentence."
            if m in others
            else "This is a meaning of a different word."
        ),
        concept=concept,
        tip=tip,
    )
    if passage_fn:
        q.passage = passage_fn(w, sentence)
    return q


@leaf("A1/Homonyms")
def homonym_meaning(r, d, key):
    return sense_q(r, d, key, "Some words have several meanings. In the sentence “{s}” what does “{w}” mean?")


@leaf("A2/Contextual vocabulary")
def contextual_a2(r, d, key):
    return sense_q(
        r, d, key, "As used in the sentence “{s}” the word “{w}” most nearly means:", concept="Contextual vocabulary"
    )


# ---------------------------------------------------------------- idioms
@leaf("A1/Word knowledge/Idiomatic expressions")
def idiom_meaning(r, d, key):
    idi, mean, ex = r.choice(D1.IDIOMS)
    return mcq(
        key,
        d,
        f"What does the idiom “{idi}” mean?",
        mean,
        [m for _, m, _ in D1.IDIOMS],
        r,
        f"“{idi}” means {mean}. Example: {ex}",
        lambda m: "This is the meaning of a different idiom.",
        concept="Idioms",
        tip="An idiom's meaning is not the sum of its words; learn it as a whole.",
    )


@leaf("A1/Word knowledge/Idiomatic expressions")
def idiom_for_meaning(r, d, key):
    idi, mean, ex = r.choice(D1.IDIOMS)
    return mcq(
        key,
        d,
        f"Which idiom means “{mean}”?",
        idi,
        [i for i, _, _ in D1.IDIOMS],
        r,
        f"“{idi}” means {mean}. Example: {ex}",
        lambda i: "This idiom has a different meaning.",
        concept="Idioms",
        tip="Match the idiom to the situation it describes.",
    )


@leaf("A1/Word knowledge/Idiomatic expressions")
def idiom_in_sentence(r, d, key):
    idi, mean, ex = r.choice(D1.IDIOMS)
    return mcq(
        key,
        d,
        f"In the sentence “{ex}” what is meant by “{idi}”?",
        mean,
        [m for _, m, _ in D1.IDIOMS],
        r,
        f"Here “{idi}” means {mean}.",
        lambda m: "This is the meaning of a different idiom.",
        concept="Idioms",
        tip="Test each meaning by putting it in place of the idiom.",
    )


# ---------------------------------------------------------------- commonly confused words
@leaf("A1/Word knowledge/Commonly confused words")
def confused(r, d, key):
    sent, ok, wrongs, why = r.choice(D1.CONFUSED)
    q = mcq(
        key,
        d,
        f"Choose the word that correctly completes the sentence: “{sent}”",
        ok,
        wrongs,
        r,
        f"Correct: {why}.",
        lambda w: f"“{w}” does not fit here; {why}.",
        concept="Commonly confused words",
        tip="Check the part of speech and the meaning the sentence needs before choosing between look-alike words.",
    )
    return q


# ---------------------------------------------------------------- prefixes, suffixes, roots
STOP = {"of", "or", "to", "a", "the", "in", "and"}


def tokens(meaning: str) -> set[str]:
    return {t for t in re.split(r"[ ,]+", meaning) if t and t not in STOP}


def _affix_q(r, d, key, table, kind):
    af, (meaning, words) = r.choice(sorted(table.items()))
    bare = af.strip("-")
    pre = kind == "prefix"
    near = {
        k for k, (m, _) in table.items() if tokens(m) & tokens(meaning)
    }  # affixes whose meaning overlaps this one are never distractors
    pool_words = [
        w
        for k, (_, ws) in table.items()
        if k not in near
        for w in ws
        if not (w.startswith(bare) if pre else w.endswith(bare))
    ]
    pool_means = [m for k, (m, _) in table.items() if k not in near]
    if r.random() < 0.5:
        return mcq(
            key,
            d,
            f"What does the {kind} “{af}” mean?",
            meaning,
            pool_means,
            r,
            f"“{af}” means “{meaning}”, as in “{r.choice(words)}”.",
            lambda m: "This is the meaning of a different " + kind + ".",
            concept="Prefixes and suffixes",
            tip="Learn the meaning of common affixes; they unlock many words.",
        )
    w = r.choice(words)
    return mcq(
        key,
        d,
        f"Which word contains the {kind} that means “{meaning}”?",
        w,
        pool_words,
        r,
        f"“{w}” contains “{af}”, which means “{meaning}”.",
        lambda x: f"“{x}” does not contain “{af}”.",
        concept="Prefixes and suffixes",
        tip="Split the word into affix and base to see the meaning.",
    )


@leaf("A1/Word knowledge/Prefixes and suffixes")
def prefix_q(r, d, key):
    return _affix_q(r, d, key, D2.PREFIXES, "prefix")


@leaf("A1/Word knowledge/Prefixes and suffixes")
def suffix_q(r, d, key):
    return _affix_q(r, d, key, D2.SUFFIXES, "suffix")


@leaf("A1/Word knowledge/Root words")
def root_q(r, d, key):
    root, (meaning, words) = r.choice(sorted(D2.ROOTS.items()))
    bad_looks = set(D2.ROOT_LOOKALIKES.get(root, []))
    near = {
        k for k, (m, _) in D2.ROOTS.items() if tokens(m) & tokens(meaning)
    }  # roots with overlapping meanings are never distractors
    pool_words = [
        w for k, (_, ws) in D2.ROOTS.items() if k not in near for w in ws if root not in w and w not in bad_looks
    ]
    pool_means = [m for k, (m, _) in D2.ROOTS.items() if k not in near]
    t = r.randrange(3)
    if t == 0:
        return mcq(
            key,
            d,
            f"The root “{root}” appears in the words {', '.join(r.sample(words, 3))}. What does it mean?",
            meaning,
            pool_means,
            r,
            f"“{root}” means “{meaning}”.",
            lambda m: "This is the meaning of a different root.",
            concept="Root words",
            tip="Find the part the words share; that part carries the core meaning.",
        )
    if t == 1:
        w = r.choice(words)
        return mcq(
            key,
            d,
            f"Which word contains a root meaning “{meaning}”?",
            w,
            pool_words,
            r,
            f"“{w}” contains “{root}”, meaning “{meaning}”.",
            lambda x: f"“{x}” does not contain “{root}”.",
            concept="Root words",
            tip="Look for a Latin or Greek root inside the word.",
        )
    w = r.choice(words)
    return mcq(
        key,
        d,
        f"The word “{w}” comes from the root “{root}”. Which meaning is carried by that root?",
        meaning,
        pool_means,
        r,
        f"“{root}” means “{meaning}”.",
        lambda m: "This is the meaning of a different root.",
        concept="Root words",
        tip="Connect the root's meaning to the word's meaning.",
    )


# ---------------------------------------------------------------- denotation and connotation
@leaf("A1/Word knowledge/Denotation and connotation")
def connotation(r, d, key):
    neu, pos, neg = r.choice(D2.CONNOTE)
    others = [x for g in D2.CONNOTE if g[0] != neu for x in g]
    kind = r.choice(["positive", "negative", "neutral"])
    ok = {"positive": pos, "negative": neg, "neutral": neu}[kind]
    siblings = [x for x in (neu, pos, neg) if x != ok]
    other_same = [g for g in D2.CONNOTE if g[0] != neu]
    pool = siblings + [
        r.choice(other_same)[{"positive": 2, "negative": 1, "neutral": 1}[kind]]
    ]  # a word of the opposite feeling from elsewhere
    return mcq(
        key,
        d,
        f"The words “{neu}”, “{pos}” and “{neg}” share a basic meaning. Which one has a {kind} connotation (the feeling it carries)?"
        if kind != "neutral"
        else f"The words “{neu}”, “{pos}” and “{neg}” share a basic meaning. Which one is the most neutral choice?",
        ok,
        siblings + [pool[-1]],
        r,
        f"“{ok}” carries a {kind} feeling; the literal meaning (denotation) of all three is about the same.",
        lambda w: "This word carries a different feeling.",
        concept="Denotation and connotation",
        tip="Denotation is the dictionary meaning; connotation is the feeling attached to the word.",
    )


# ---------------------------------------------------------------- figurative language
@leaf("A1/Word knowledge/Figurative language")
def figure_of(r, d, key):
    t = r.choice(sorted(D2.FIGURES))
    s = r.choice(D2.FIGURES[t])
    return mcq(
        key,
        d,
        f"Which figure of speech is used in: “{s}”",
        t,
        [x for x in D2.FIGURES if x != t],
        r,
        f"This is {t}: it {D2.FIG_DEF[t]}.",
        lambda x: f"{x.capitalize()} {D2.FIG_DEF[x]}; the sentence does not do this.",
        concept="Figurative language",
        tip="Look for “like/as” (simile), a direct equation (metaphor), human actions for objects (personification), exaggeration (hyperbole), or repeated sounds.",
    )


@leaf("A1/Word knowledge/Figurative language")
def sentence_with(r, d, key):
    t = r.choice(sorted(k for k, v in D2.FIGURES.items() if len(v) >= 4))
    ok = r.choice(D2.FIGURES[t])
    pool = [s for k, v in D2.FIGURES.items() if k != t for s in v]
    return mcq(
        key,
        d,
        f"Which sentence contains {'an' if t[0] in 'aeiou' else 'a'} {t}?",
        ok,
        pool,
        r,
        f"This sentence uses {t}: it {D2.FIG_DEF[t]}.",
        lambda s: f"This sentence does not use {t}.",
        concept="Figurative language",
        tip="Know the definition of each device, then test the sentence against it.",
    )


# ---------------------------------------------------------------- Filipino vocabulary
@leaf("A1/Word knowledge/Filipino vocabulary and word meanings")
def fil_meaning(r, d, key):
    w = r.choice(sorted(D2.FIL_WORDS))
    m = D2.FIL_WORDS[w]
    t = r.randrange(4)
    if t == 0:
        return mcq(
            key,
            d,
            f"What is the English meaning of the Filipino word “{w}”?",
            m,
            list(D2.FIL_WORDS.values()),
            r,
            f"“{w}” means “{m}”.",
            lambda x: "This is the meaning of another Filipino word.",
            concept="Filipino vocabulary",
            tip="Learn paired words: a word together with its meaning and its opposite.",
        )
    if t == 1:
        return mcq(
            key,
            d,
            f"Which Filipino word means “{m}”?",
            w,
            list(D2.FIL_WORDS),
            r,
            f"“{w}” means “{m}”.",
            lambda x: "This Filipino word has a different meaning.",
            concept="Filipino vocabulary",
            tip="Learn paired words: a word together with its meaning and its opposite.",
        )
    if t == 2:
        a, b = r.choice(D2.FIL_OPPOSITES)
        a, b = (a, b) if r.random() < 0.5 else (b, a)
        pool = [x for x in D2.FIL_WORDS if x not in (a, b)]
        return mcq(
            key,
            d,
            f"Ano ang kasalungat ng salitang “{a}”?",
            b,
            pool,
            r,
            f"Ang kasalungat ng “{a}” ay “{b}”.",
            lambda x: f"Hindi kasalungat ng “{a}” ang “{x}”.",
            concept="Magkasalungat na salita",
            tip="Isipin ang kabaligtaran ng kahulugan ng salita.",
        )
    a, b = r.choice(D2.FIL_SYNONYMS)
    a, b = (a, b) if r.random() < 0.5 else (b, a)
    pool = [x for x in D2.FIL_WORDS if x not in (a, b)]
    return mcq(
        key,
        d,
        f"Alin ang kasingkahulugan ng salitang “{a}”?",
        b,
        pool,
        r,
        f"Magkasingkahulugan ang “{a}” at “{b}”.",
        lambda x: f"Hindi kasingkahulugan ng “{a}” ang “{x}”.",
        concept="Magkasingkahulugan na salita",
        tip="Pumili ng salitang halos pareho ang kahulugan.",
    )


@leaf("A1/Word knowledge/Filipino vocabulary and word meanings")
def sawikain(r, d, key):
    e, m = r.choice(D2.SAWIKAIN)
    if r.random() < 0.5:
        return mcq(
            key,
            d,
            f"Ano ang kahulugan ng sawikaing “{e}”?",
            m,
            [x for _, x in D2.SAWIKAIN],
            r,
            f"Ang “{e}” ay nangangahulugang {m}.",
            lambda x: "Kahulugan ito ng ibang sawikain.",
            concept="Sawikain",
            tip="Ang sawikain ay may kahulugang hindi literal.",
        )
    return mcq(
        key,
        d,
        f"Aling sawikain ang nangangahulugang “{m}”?",
        e,
        [x for x, _ in D2.SAWIKAIN],
        r,
        f"Ang “{e}” ay nangangahulugang {m}.",
        lambda x: "Iba ang kahulugan ng sawikaing ito.",
        concept="Sawikain",
        tip="Ang sawikain ay may kahulugang hindi literal.",
    )


# ---------------------------------------------------------------- context clues
def _clue_q(r, d, key, idx, label):
    w, m, ex, inf = r.choice(D2.CLUES)
    s = (ex, inf)[idx]
    return mcq(
        key,
        d,
        f"Read the sentence: “{s}” Which meaning best fits the word “{w}”?",
        m,
        [x[1] for x in D2.CLUES],
        r,
        f"The {label} in the sentence shows that “{w}” means “{m}”.",
        lambda x: "The clues in the sentence do not support this meaning.",
        concept="Context clues",
        tip=(
            "Examples after “such as”, a colon or a semicolon often show what the word means."
            if idx == 0
            else "Ask what the rest of the sentence tells you about the unknown word."
        ),
    )


@leaf("A1/Context clues/Example clues")
def example_clues(r, d, key):
    return _clue_q(r, d, key, 0, "examples")


@leaf("A1/Context clues/Inference clues")
def inference_clues(r, d, key):
    return _clue_q(r, d, key, 1, "surrounding ideas")
