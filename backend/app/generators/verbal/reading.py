"""A6 reading-comprehension generators built from the passages in reading_data."""

from . import reading_data as R
from .bank import leaf, mcq


def OTHER_TITLES(p):
    return [x["title"] for x in R.PASSAGES if x is not p]


def _p(r):
    return r.choice(R.PASSAGES)


def _q(key, d, r, p, stem, ok, wrongs, why_ok, why_bad, concept, tip):
    return mcq(key, d, stem, ok, wrongs, r, why_ok, why_bad, passage=p["text"], concept=concept, tip=tip)


@leaf("A6/Main idea identification")
def main_idea(r, d, key):
    p = _p(r)
    return _q(
        key,
        d,
        r,
        p,
        "What is the main idea of the passage?",
        p["main"],
        p["main_wrong"],
        "It covers the whole passage, not just one detail.",
        "This choice is too narrow, too broad, or not stated in the passage.",
        "Main idea",
        "The main idea is the point that every sentence supports; a detail supports it but does not cover everything.",
    )


def _detail(key, d, r, stem_prefix=""):
    p = _p(r)
    q, a, w = r.choice(p["details"])
    return _q(
        key,
        d,
        r,
        p,
        stem_prefix + q,
        a,
        w,
        "The passage states this directly.",
        "The passage does not say this.",
        "Supporting details",
        "Return to the passage and find the sentence that answers the question.",
    )


@leaf("A6/Supporting details")
def details(r, d, key):
    return _detail(key, d, r)


@leaf("A6/Explicit information")
def explicit(r, d, key):
    return _detail(key, d, r)


def _infer(key, d, r, stem, concept):
    p = _p(r)
    ok, w = r.choice(p["infer"])
    return _q(
        key,
        d,
        r,
        p,
        stem,
        ok,
        w,
        "The passage's details support this, though it is not stated word for word.",
        "The passage does not support this.",
        concept,
        "Combine what the passage says with common sense; choose the answer the text supports most strongly.",
    )


@leaf("A6/Implied information")
def implied(r, d, key):
    return _infer(key, d, r, "Which statement is most strongly implied by the passage?", "Implied information")


@leaf("A6/Making inferences")
def inferences(r, d, key):
    return _infer(key, d, r, "What can the reader infer from the passage?", "Making inferences")


@leaf("A6/Drawing conclusions")
def conclusions(r, d, key):
    return _infer(key, d, r, "Which conclusion is best supported by the passage?", "Drawing conclusions")


@leaf("A6/Author's purpose")
def purpose(r, d, key):
    p = _p(r)
    return _q(
        key,
        d,
        r,
        p,
        "What is the author's main purpose in writing the passage?",
        p["purpose"],
        R.PURPOSES,
        "The passage's content and wording show this purpose.",
        lambda w: "The passage does not mainly do this.",
        "Author's purpose",
        "Ask whether the writer mainly informs, persuades, entertains, describes, or instructs.",
    )


@leaf("A6/Author's tone and attitude")
def tone(r, d, key):
    p = _p(r)
    t, w = p["tone"]
    return _q(
        key,
        d,
        r,
        p,
        "Which word best describes the author's tone?",
        t,
        w,
        "The word choice and the subject show this tone.",
        "The word choice does not show this tone.",
        "Tone and attitude",
        "Notice the feeling in the word choice, such as enthusiastic, concerned, humorous, or respectful.",
    )


@leaf("A6/Fact versus opinion")
def fact_opinion(r, d, key):
    p = _p(r)
    if len(p["facts"]) >= 3 and r.random() < 0.6:
        ok = r.choice(p["opinions"])
        return _q(
            key,
            d,
            r,
            p,
            "Which statement from the passage is an opinion?",
            ok,
            p["facts"],
            "It states a belief or judgment that cannot be proven.",
            "This statement can be checked or proven.",
            "Fact versus opinion",
            "A fact can be checked; an opinion expresses a judgment, often with words such as best, should, or truly.",
        )
    ok = r.choice([f for q in R.PASSAGES for f in q["facts"]])
    ops = [o for q in R.PASSAGES for o in q["opinions"]]
    return mcq(
        key,
        d,
        "Which of the following statements is a fact?",
        ok,
        ops,
        r,
        "It can be checked or proven.",
        "This is a judgment that cannot be proven.",
        concept="Fact versus opinion",
        tip="A fact can be checked; an opinion expresses a judgment, often with words such as best, should, or truly.",
    )


@leaf("A6/Cause and effect")
def cause(r, d, key):
    p = _p(r)
    q, a, w = p["cause"]
    return _q(
        key,
        d,
        r,
        p,
        q,
        a,
        w,
        "The passage links the cause to its effect.",
        "The passage does not give this as the cause.",
        "Cause and effect",
        "Look for because, so, as a result, and therefore.",
    )


@leaf("A6/Contextual vocabulary")
def vocab(r, d, key):
    p = _p(r)
    w, m, wr = p["vocab"]
    return _q(
        key,
        d,
        r,
        p,
        f"As used in the passage, the word “{w}” most nearly means:",
        m,
        wr,
        f"The sentence around “{w}” shows that it means “{m}”.",
        "This meaning does not fit the sentence.",
        "Contextual vocabulary",
        "Replace the word with each choice and see which one keeps the sentence's meaning.",
    )


@leaf("A6/Identifying the best title")
def best_title(r, d, key):
    p = _p(r)
    return _q(
        key,
        d,
        r,
        p,
        "Which title best fits the passage?",
        p["title"],
        OTHER_TITLES(p),
        "It names the subject of the whole passage.",
        "This title belongs to a different subject.",
        "Best title",
        "A good title names the main subject without being too narrow or too broad.",
    )


@leaf("A6/Evaluating arguments")
def evaluating(r, d, key):
    p = _p(r)
    claim, support = p["claim"]
    pool = [x["claim"][1] for x in R.PASSAGES if x is not p]
    return _q(
        key,
        d,
        r,
        p,
        f"Which sentence from the passage best supports the claim that “{claim[0].lower() + claim[1:-1]}”?",
        support,
        pool,
        "It gives evidence for the claim.",
        "This sentence comes from a different passage and gives no evidence here.",
        "Evaluating arguments",
        "Good support is a fact or example that connects directly to the claim.",
    )


@leaf("A6/English reading comprehension")
def english_mixed(r, d, key):
    fn = r.choice([main_idea, details, implied, cause, vocab, best_title, tone, purpose])
    return fn(r, d, key)


# ---------------------------------------------------------------- Filipino
@leaf("A6/Filipino reading comprehension")
def filipino(r, d, key):
    p = r.choice(R.FIL)
    kind = r.choice(["main", "detail", "cause", "infer", "title"])
    if kind == "main":
        stem, ok, wr = "Ano ang pangunahing diwa ng talata?", p["main"], p["main_wrong"]
    elif kind == "detail":
        stem, ok, wr = p["detail"][0], p["detail"][1], p["detail"][2]
    elif kind == "cause":
        stem, ok, wr = p["cause"][0], p["cause"][1], p["cause"][2]
    elif kind == "infer":
        stem, ok, wr = "Alin ang maaaring mahinuha mula sa talata?", p["infer"][0], p["infer"][1]
    else:
        stem, ok, wr = (
            "Alin ang pinakaangkop na pamagat ng talata?",
            p["title"],
            [x["title"] for x in R.FIL if x is not p] + ["Ang Aking Bakasyon", "Ang Bagong Bahay"],
        )
    return mcq(
        key,
        d,
        stem,
        ok,
        wr,
        r,
        "Sinusuportahan ito ng talata.",
        "Hindi ito sinusuportahan ng talata.",
        passage=p["text"],
        concept="Pag-unawa sa binasa",
        tip="Balikan ang talata at hanapin ang pangungusap na sumasagot sa tanong.",
    )
