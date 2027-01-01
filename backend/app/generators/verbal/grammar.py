"""A2 grammar and A3 error identification. Each item is built from a template and ONE controlled error, so exactly one option is right.

An item is (template with ___, correct word or phrase, wrong fillers, rule). A2 asks to fill the blank; A3 asks which full sentence is correct.
"""

import random
from collections.abc import Callable

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk

Item = tuple[str, str, list[tuple[str, str]], str]  # template, correct, [(wrong, why)], rule
A2, A3 = "A2", "A3"


def cap1(s):
    return s[0].upper() + s[1:]


def fill(template: str, word: str) -> str:
    return template.replace("___", word)


def blank_q(leaf: str, d: int, it: Item, concept: str, tip: str):
    t, ok, wr, rule = it
    q = mk(
        leaf,
        d,
        f"Choose the word or phrase that correctly completes the sentence: “{t}”",
        ok,
        wr,
        f"“{fill(t, ok)}” {rule}",
        concept=concept,
        tip=tip,
        show=str,
    )
    q.extra["corrected"] = fill(t, ok)
    return q


def correct_sentence_q(r, leaf: str, d: int, make: Callable[[random.Random], Item], concept: str, tip: str):
    """A3 style: one item gives the right sentence and three wrong fillers, all in the same frame."""
    t, ok, wr, rule = make(r)
    q = mk(
        leaf,
        d,
        "Which sentence is grammatically correct?",
        fill(t, ok),
        [(fill(t, w), f"“{w}” is incorrect here: {why}") for w, why in wr],
        f"“{fill(t, ok)}” {rule}",
        concept=concept,
        tip=tip,
        show=str,
    )
    q.extra["corrected"] = fill(t, ok)
    return q


def mid(s: str) -> str:
    """Lower-case the first letter of a subject placed after a comma, except titles and names."""
    return s if s.startswith(("Mr.", "Ms.", "Mrs.")) else s[0].lower() + s[1:]


def register(
    a2_leaf: str | None, a3_leaf: str | None, make: Callable[[random.Random, int], Item], concept: str, tip: str
):
    if a2_leaf:
        fam(A2, a2_leaf, concept=concept, tip=tip)(lambda r, d, leaf: blank_q(leaf, d, make(r, d), concept, tip))
    if a3_leaf:
        fam(A3, a3_leaf, concept=concept, tip=tip)(
            lambda r, d, leaf: correct_sentence_q(r, leaf, d, lambda rr: make(rr, d), concept, tip)
        )


# ------------------------------------------------------------------ subject-verb agreement
SING = [
    "The list of requirements",
    "The box of folders",
    "The manager of the branches",
    "Each of the clerks",
    "One of the applicants",
    "Neither of the reports",
    "Everyone in the offices",
    "The cost of the repairs",
    "The stack of forms",
    "Somebody from the departments",
    "The director of the programs",
    "Each employee",
    "The quality of the documents",
    "The schedule for the trainings",
    "Either of the supervisors",
    "The head of the committees",
    "Nobody in the queue",
    "The purpose of the memos",
]
PLUR = [
    "The clerks in the office",
    "The reports on the desk",
    "The employees of the agency",
    "Both of the applicants",
    "Several of the documents",
    "A few of the clients",
    "The keys to the cabinet",
    "The files in the drawer",
    "Many of the officers",
    "The managers and the clerks",
    "The director and the secretary",
    "The forms for the permit",
    "The windows at the counter",
    "Few of the visitors",
    "Neither the manager nor the clerks",
    "The members of the board",
    "The results of the audits",
    "The cashiers on duty",
]
PREDICATES = [
    ("ready for inspection", "is", "are", "was", "were"),
    ("on the supervisor's desk", "is", "are", "was", "were"),
    ("complete and signed", "is", "are", "was", "were"),
    ("late again", "is", "are", "was", "were"),
]
PRED_HAVE = ["submitted the monthly report", "completed the training", "received the notice", "approved the request"]
SING_PROX = [
    "Neither the clerks nor the manager",
    "Either the director or the secretary",
    "Neither the cashiers nor the supervisor",
    "Either the auditors or the accountant",
]


def sva(r: random.Random, d: int) -> Item:
    present = r.random() < 0.5
    marker = "Every week" if present else "Last week"
    plural = r.random() < 0.5
    subj = r.choice(PLUR if plural else SING)
    if d > 1 and r.random() < 0.15:
        subj, plural = r.choice(SING_PROX), False  # nearest-subject rule: the verb follows the noun closest to it
    if r.choice(["be", "have"] if d > 1 else ["be", "be", "have"]) == "be":
        pred, s_, p_, ps, pp = r.choice(PREDICATES)
        forms = {(True, False): s_, (False, False): p_, (True, True): ps, (False, True): pp}  # (singular?, past?)
        right = forms[(not plural, not present)]
        template = f"{marker}, {mid(subj)} ___ {pred}."
        wr = [
            (forms[(plural, not present)], "the verb does not match the number of the subject."),
            (forms[(not plural, present)], "the tense does not match the time marker."),
            (forms[(plural, present)], "both the number and the tense are wrong."),
        ]
    else:
        verb = r.choice(PRED_HAVE)
        template = f"{marker}, {mid(subj)} ___ {verb}."
        if present:
            right = "have" if plural else "has"
            wr = [
                ("has" if plural else "have", "the verb does not match the number of the subject."),
                ("had", "the tense does not match the time marker."),
                ("having", "an -ing form cannot be the main verb here."),
            ]
        else:
            right = "had"
            wr = [
                ("have" if plural else "has", "the tense does not match the time marker."),
                ("have had" if plural else "has had", "this present perfect does not fit a past time marker."),
                ("having", "an -ing form cannot be the main verb here."),
            ]
    return template, right, wr, "agrees with its subject in number and with the time marker in tense."


register(
    "Subject-verb agreement",
    None,
    sva,
    "Subject-verb agreement",
    "Find the head noun, ignoring phrases that begin with of, in, on, to, for. Each, one, neither, everyone are singular.",
)
register(
    None,
    "Subject-verb agreement errors",
    sva,
    "Subject-verb agreement",
    "Find the head noun, ignoring phrases that begin with of, in, on, to, for.",
)

# ------------------------------------------------------------------ verb tense (irregular forms)
VERBS = {  # base: (3rd person, past, past participle, -ing)
    "go": ("goes", "went", "gone", "going"),
    "write": ("writes", "wrote", "written", "writing"),
    "take": ("takes", "took", "taken", "taking"),
    "give": ("gives", "gave", "given", "giving"),
    "begin": ("begins", "began", "begun", "beginning"),
    "choose": ("chooses", "chose", "chosen", "choosing"),
    "know": ("knows", "knew", "known", "knowing"),
    "see": ("sees", "saw", "seen", "seeing"),
    "speak": ("speaks", "spoke", "spoken", "speaking"),
    "break": ("breaks", "broke", "broken", "breaking"),
    "bring": ("brings", "brought", "brought", "bringing"),
    "buy": ("buys", "bought", "bought", "buying"),
    "send": ("sends", "sent", "sent", "sending"),
    "teach": ("teaches", "taught", "taught", "teaching"),
    "find": ("finds", "found", "found", "finding"),
    "drive": ("drives", "drove", "driven", "driving"),
    "eat": ("eats", "ate", "eaten", "eating"),
    "forget": ("forgets", "forgot", "forgotten", "forgetting"),
    "draw": ("draws", "drew", "drawn", "drawing"),
    "wear": ("wears", "wore", "worn", "wearing"),
    "do": ("does", "did", "done", "doing"),
    "run": ("runs", "ran", "run", "running"),
}
OBJ = ["the report", "the memo", "the letter", "the file", "the schedule", "the budget", "the form"]
SUBJ1 = ["The clerk", "Mr. Reyes", "The secretary", "Ms. Cruz", "The supervisor", "Our officer"]


def tense(r: random.Random, d: int) -> Item:
    base = r.choice(list(VERBS))
    s3, past, pp, ing = VERBS[base]
    subj, obj = r.choice(SUBJ1), r.choice(OBJ)
    kind = r.choice(["past", "pp", "base", "ing", "s3"])
    frames = {
        "past": (
            f"Yesterday, {mid(subj)} ___ {obj} before noon.",
            past,
            "past tense after the past time marker “yesterday”.",
        ),
        "pp": (f"{subj} has already ___ {obj}.", pp, "uses the past participle after “has”."),
        "base": (f"{subj} will ___ {obj} tomorrow.", base, "uses the base form after “will”."),
        "ing": (f"{subj} is ___ {obj} right now.", ing, "uses the -ing form after “is”."),
        "s3": (f"Every morning, {mid(subj)} ___ {obj}.", s3, "uses the -s form for a singular subject in the present."),
    }
    t, ok, rule = frames[kind]
    forms = {"base": base, "s3": s3, "past": past, "pp": pp, "ing": ing}
    names = {"base": "base form", "s3": "-s form", "past": "past form", "pp": "past participle", "ing": "-ing form"}
    wrong: list[tuple[str, str]] = []
    for k, v in forms.items():
        if k != kind and v != ok and v not in [w for w, _ in wrong]:
            wrong.append((v, f"this is the {names[k]}, which does not fit the sentence."))
    r.shuffle(wrong)
    wrong = wrong[:3]
    if len(wrong) < 3:
        raise GenerationError("tense: not enough distinct wrong forms")
    return t, ok, wrong, rule


register(
    "Verb tense consistency",
    "Incorrect verb tenses",
    tense,
    "Verb forms and tense",
    "Match the verb form to the signal word: yesterday (past), has/have (past participle), will (base), is/are (-ing).",
)

# ------------------------------------------------------------------ pronouns
FEM, MASC = ["Maria", "Ana", "Ms. Santos", "Mrs. Reyes", "Liza"], ["Pedro", "Mr. Cruz", "Ben", "Mr. Garcia", "Jose"]
GROUP_PL = ["The clerks", "The applicants", "The employees", "The officers", "The visitors"]
ORGS = ["The agency", "The department", "The office", "The company", "The bureau"]
THINGS = ["report", "application", "schedule", "proposal", "request"]


def pron_agree(r, d) -> Item:
    k = r.choice(["f", "m", "p", "o"])
    thing = r.choice(THINGS)
    if k == "f":
        t, ok, why = f"{r.choice(FEM)} submitted ___ {thing} on time.", "her", "refers to a woman"
    elif k == "m":
        t, ok, why = f"{r.choice(MASC)} submitted ___ {thing} on time.", "his", "refers to a man"
    elif k == "p":
        t, ok, why = f"{r.choice(GROUP_PL)} submitted ___ {thing}s on time.", "their", "refers to a plural noun"
    else:
        t, ok, why = f"{r.choice(ORGS)} released ___ {thing} on time.", "its", "refers to a single agency"
    wr = [(w, "it does not match the noun it refers to.") for w in ["his", "her", "their", "its"] if w != ok]
    return t, ok, wr, f"uses “{ok}” because the pronoun {why}."


CASES = [
    ("Mr. Cruz asked Ana and ___ to review the file.", "me", "object of the verb “asked”"),
    ("Between you and ___, the plan is risky.", "me", "object of the preposition “between”"),
    ("The award was given to Ben and ___.", "me", "object of the preposition “to”"),
    ("___ and Ben will lead the team.", "I", "subject of the sentence"),
    ("Ana and ___ attended the training.", "I", "subject of the sentence"),
    ("The supervisor told Liza and ___ to wait.", "me", "object of the verb “told”"),
]
POSS = [
    ("Ms. Cruz repaired the printer all by ___.", "herself", "refers back to the subject"),
    ("Mr. Reyes finished the report all by ___.", "himself", "refers back to the subject"),
    ("The interns organized the event all by ___.", "themselves", "refers back to the subject"),
    ("The agency will review ___ rules next year.", "its", "possessive for an agency"),
]


def pron_case(r, d) -> Item:
    t, ok, why = r.choice(CASES if r.random() < 0.7 else POSS)
    pool = {
        "me": ["I", "me", "myself", "my"],
        "I": ["I", "me", "myself", "my"],
        "herself": ["herself", "her", "she", "hers"],
        "himself": ["himself", "him", "he", "his"],
        "themselves": ["themselves", "them", "they", "their"],
        "its": ["its", "it's", "it", "itself"],
    }[ok]
    return (
        t,
        ok,
        [(w, "this form does not fit the job of the pronoun here.") for w in pool if w != ok],
        f"uses “{ok}”, the {why}.",
    )


def pron_any(r, d) -> Item:
    return pron_agree(r, d) if r.random() < 0.5 else pron_case(r, d)


register(
    "Pronoun agreement",
    None,
    pron_any,
    "Pronoun agreement and case",
    "The pronoun must match its noun in number and gender, and fit its job (subject, object, possessive, reflexive).",
)
register(
    None,
    "Pronoun reference errors",
    pron_agree,
    "Pronoun reference",
    "Each pronoun must clearly match the noun it replaces.",
)

# ------------------------------------------------------------------ prepositions (allowed sets guard against ambiguous frames)
PREPS = [
    ("The meeting is scheduled ___ Monday.", {"on", "for"}),
    ("The office opens ___ eight o'clock.", {"at", "from"}),
    ("She is good ___ mathematics.", {"at", "in"}),
    ("He is afraid ___ heights.", {"of"}),
    ("We are looking forward ___ your reply.", {"to"}),
    ("The form must be signed ___ ink.", {"in", "with"}),
    ("This gift is ___ you.", {"for", "from", "to"}),
    ("They arrived ___ the airport early.", {"at", "in"}),
    ("She depends ___ her supervisor for guidance.", {"on", "upon"}),
    ("He apologized ___ the delay.", {"for", "about", "over"}),
    ("The workers are responsible ___ the maintenance.", {"for"}),
    ("The manager agreed ___ the proposal.", {"to", "with", "on", "upon"}),
    ("The notice was posted ___ the bulletin board.", {"on", "at", "in"}),
    ("He was born ___ 1998.", {"in"}),
    ("The report was written ___ Ms. Lim.", {"by", "with"}),
    ("She is interested ___ public service.", {"in"}),
    ("Please divide the papers ___ the two folders.", {"between", "into", "among", "in"}),
    ("The train departs ___ platform two.", {"from", "at", "on"}),
    ("The class starts ___ June.", {"in", "from"}),
    ("They discussed the issue ___ lunch.", {"at", "over", "during", "with"}),
    ("She was absent ___ the meeting.", {"from", "at", "for"}),
    ("He is proud ___ his team.", {"of"}),
    ("The suspect was charged ___ theft.", {"with", "for", "over"}),
    ("We congratulated her ___ her promotion.", {"on", "for", "upon"}),
    ("The prize was shared ___ the three winners.", {"among", "between", "with", "by"}),
    ("I will wait ___ the lobby.", {"in", "at"}),
]
PREP_POOL = ["at", "in", "on", "for", "with", "to", "from", "of", "into", "over", "under", "through"]


def prep(r, d) -> Item:
    t, allowed = r.choice(PREPS)
    ok = sorted(allowed)[0] if len(allowed) == 1 else r.choice(sorted(allowed))
    cands = [p for p in PREP_POOL if p not in allowed]
    wr = [(w, "this preposition does not fit the usual phrase.") for w in r.sample(cands, 3)]
    return t, ok, wr, "uses the preposition that normally goes with this word or phrase."


register(
    "Prepositions",
    "Incorrect preposition usage",
    prep,
    "Prepositions",
    "Learn prepositions with their words: good at, afraid of, depend on, apologize for, interested in.",
)

# ------------------------------------------------------------------ articles: a or an follows the SOUND of the next word
ARTICLE_WORDS = [
    ("umbrella", True),
    ("hour", True),
    ("honest clerk", True),
    ("MBA graduate", True),
    ("X-ray", True),
    ("heir", True),
    ("SMS alert", True),
    ("FM station", True),
    ("unusual request", True),
    ("honor", True),
    ("NBI clearance", True),
    ("LTO office", True),
    ("hourly rate", True),
    ("apple", True),
    ("eight-hour shift", True),
    ("orange", True),
    ("university", False),
    ("European visitor", False),
    ("unit", False),
    ("one-peso coin", False),
    ("uniform", False),
    ("useful tool", False),
    ("union leader", False),
    ("UN delegate", False),
    ("one-way ticket", False),
    ("hotel", False),
    ("user", False),
    ("unique design", False),
    ("book", False),
    ("desk", False),
    ("file", False),
    ("report", False),
]


def articles(r, d):
    vowel = r.random() < 0.5
    w = r.choice([x for x in ARTICLE_WORDS if x[1] == vowel])[0]
    ok = f"{'an' if vowel else 'a'} {w}"
    wr = [(f"{'a' if vowel else 'an'} {w}", "the article does not match the first SOUND of the word.")]
    wr += [
        (f"{'a' if x[1] else 'an'} {x[0]}", "the article does not match the first SOUND of the word.")
        for x in r.sample([y for y in ARTICLE_WORDS if y[0] != w], 2)
    ]
    return ok, wr


def article_q(r, d, leaf):
    ok, wr = articles(r, d)  # every wrong phrase pairs a noun with the article for the opposite sound
    return mk(
        leaf,
        d,
        "Which phrase uses the correct article?",
        ok,
        [(w, why) for w, why in wr],
        "A or an depends on the first sound of the next word, not its first letter.",
        show=str,
        concept="Articles: a and an",
        tip="Use “an” before a vowel SOUND (hour, MBA) and “a” before a consonant sound (university, one-peso).",
    )


fam(
    A2,
    "Articles",
    concept="Articles: a and an",
    tip="Use “an” before a vowel SOUND (hour, MBA) and “a” before a consonant sound (university, one-peso).",
)(article_q)

ARTICLE_FRAMES = [
    "Please hand me ___ {w}.",
    "He is looking for ___ {w}.",
    "We need ___ {w} by Friday.",
    "She bought ___ {w} yesterday.",
    "They talked about ___ {w} at the meeting.",
    "I saw ___ {w} near the gate.",
]


@fam(
    A3,
    "Incorrect article usage",
    concept="Articles: a and an",
    tip="Use “an” before a vowel SOUND (hour, MBA) and “a” before a consonant sound (university, one-peso).",
)
def article_error_q(r, d, leaf):
    """A3 style: three sentences use the right article and one uses the wrong one; the examinee finds the error."""
    words = r.sample(ARTICLE_WORDS, 4)
    frames = r.sample(ARTICLE_FRAMES, 4)
    bad = r.randrange(4)
    sents = []
    for i, ((w, vowel), fr) in enumerate(zip(words, frames, strict=False)):
        art = ("a" if vowel else "an") if i == bad else ("an" if vowel else "a")
        sents.append(cap1(fill(fr, art).replace("{w}", w)) if fr.startswith("___") else fill(fr, art).replace("{w}", w))
    wrong_sentence = sents[bad]
    others = [
        (s, "the article in this sentence is correct for the sound of the next word.")
        for i, s in enumerate(sents)
        if i != bad
    ]
    return mk(
        leaf,
        d,
        "Which sentence uses the WRONG article?",
        wrong_sentence,
        others,
        f"“{wrong_sentence}” pairs the noun with the article for the opposite first sound.",
        concept="Articles: a and an",
        tip="Use “an” before a vowel SOUND (hour, MBA) and “a” before a consonant sound (university, one-peso).",
        show=str,
    )


# ------------------------------------------------------------------ conjunctions and transitions
CONJ = [
    ("The report was long, ___ it was easy to read.", ["but", "yet"], ["because", "so", "unless", "if"]),
    ("The form is incomplete, ___ it cannot be processed.", ["so"], ["but", "although", "unless", "yet"]),
    ("She stayed late ___ she wanted to finish the audit.", ["because"], ["although", "unless", "but", "so"]),
    ("You may pay in cash ___ by check.", ["or"], ["but", "so", "because", "unless"]),
    ("He studied hard, ___ he passed the exam.", ["so"], ["but", "although", "unless", "yet"]),
    ("___ it was raining, the program continued.", ["Although"], ["Because", "Unless", "So", "Therefore"]),
    ("The office will remain closed ___ the power is restored.", ["until"], ["because", "although", "but", "so"]),
    ("The clerk was friendly ___ efficient.", ["and"], ["because", "unless", "so", "although"]),
    (
        "I will call you ___ I reach the office.",
        ["when", "once", "as soon as"],
        ["although", "unless", "but", "because"],
    ),
    ("The deadline is near, ___ we must work faster.", ["so"], ["but", "although", "unless", "because"]),
    ("___ you submit the form today, you will miss the deadline.", ["Unless"], ["Although", "Because", "So", "Since"]),
    ("He is tired, ___ he keeps working.", ["but", "yet"], ["unless", "therefore", "if", "as a result"]),
    ("The roads were flooded, ___ the staff stayed home.", ["so"], ["but", "although", "unless", "yet"]),
    ("Ana will join the seminar ___ her schedule allows.", ["if"], ["although", "but", "unless"]),
    (
        "The trainees were given a break ___ the lecture ended.",
        ["after", "when", "once"],
        ["although", "unless", "but", "so"],
    ),
]


def conj(r, d) -> Item:
    t, oks, wrongs = r.choice(CONJ)
    ok = r.choice(oks)
    wr = [
        (w, "this connector gives the wrong relationship between the two ideas.")
        for w in r.sample(wrongs, min(3, len(wrongs)))
    ]
    return t, ok, wr, "uses a connector that matches the relationship between the two ideas."


register(
    "Conjunctions",
    None,
    conj,
    "Conjunctions",
    "Ask what the two ideas do: add (and), contrast (but), result (so), reason (because), condition (unless, if).",
)

TRANS = {
    "addition": (
        ["Moreover", "Furthermore", "In addition"],
        [
            ("The new system saves time.", "It also reduces printing costs."),
            ("The clerk is punctual.", "She is also very organized."),
            ("The training covers filing.", "It teaches data entry as well."),
        ],
    ),
    "contrast": (
        ["However", "Nevertheless", "On the other hand"],
        [
            ("The plan looked perfect on paper.", "It failed during the trial."),
            ("The office is small.", "It is very well organized."),
            ("Ana studied for only a week.", "She passed the exam."),
        ],
    ),
    "result": (
        ["Therefore", "As a result", "Consequently"],
        [
            ("The river overflowed.", "The road was closed for two days."),
            ("Mr. Cruz missed the deadline.", "His request was not processed."),
            ("The printer broke down.", "The reports were delayed."),
        ],
    ),
    "example": (
        ["For example", "For instance", "Specifically"],
        [
            ("Many offices use digital tools.", "The Records Section scans every file."),
            ("Some habits improve productivity.", "Making a daily to-do list helps."),
            ("Public servants must be honest.", "They never accept gifts for favors."),
        ],
    ),
}
REL_NAMES = {
    "addition": "adds a similar idea",
    "contrast": "shows a contrast",
    "result": "shows a result",
    "example": "introduces an example",
}


def transitions(r, d, leaf):
    rel = r.choice(["addition", "contrast", "result", "example"])
    words, pairs = TRANS[rel]
    a, b = r.choice(pairs)
    ok = r.choice(words)
    # addition and example can overlap in meaning, so they are never offered as wrong answers for each other
    banned = {rel} | ({"example"} if rel == "addition" else {"addition"} if rel == "example" else set())
    pool = [w for k in ("addition", "contrast", "result", "example") if k not in banned for w in TRANS[k][0]]
    wrong = r.sample(pool, 3)
    return mk(
        leaf,
        d,
        f"Choose the best transition word: “{a} ___, {b[0].lower() + b[1:]}”",
        ok,
        [(w, "this word signals a different relationship between the sentences.") for w in wrong],
        f"The second sentence {REL_NAMES[rel]}, so “{ok}” fits.",
        concept="Transitional words",
        tip="First decide the relationship (addition, contrast, result, example), then pick the word that signals it.",
        show=str,
    )


fam(
    A2,
    "Transitional words",
    concept="Transitional words",
    tip="First decide the relationship (addition, contrast, result, example, order), then pick the word that signals it.",
)(transitions)

# ------------------------------------------------------------------ parallel structure
ADJ = [
    ("punctual", "punctuality", "punctually", "punctualness"),
    ("reliable", "reliability", "reliably", "reliableness"),
    ("efficient", "efficiency", "efficiently", "efficientness"),
    ("honest", "honesty", "honestly", "honestness"),
    ("responsible", "responsibility", "responsibly", "responsibleness"),
    ("polite", "politeness", "politely", "politity"),
    ("patient", "patience", "patiently", "patientness"),
    ("accurate", "accuracy", "accurately", "accurateness"),
]
VERBF = [
    ("typing", "to type", "type", "typist"),
    ("filing", "to file", "file", "filer"),
    ("reading", "to read", "read", "reader"),
    ("writing", "to write", "write", "writer"),
    ("calculating", "to calculate", "calculate", "calculator"),
    ("organizing", "to organize", "organize", "organizer"),
    ("answering", "to answer", "answer", "answerer"),
    ("planning", "to plan", "plan", "planner"),
]


def parallel(r, d) -> Item:
    k = r.choice(["adj", "ger", "inf"])
    if k == "adj":
        a, b, c = r.sample(ADJ, 3)
        t = f"A good public servant is {a[0]}, {b[0]}, and ___."
        ok, wr = (
            c[0],
            [
                (c[1], "a noun breaks the pattern of adjectives."),
                (c[2], "an adverb breaks the pattern of adjectives."),
                (c[3], "this is not a standard adjective form."),
            ],
        )
    elif k == "ger":
        a, b, c = r.sample(VERBF, 3)
        t = f"The new clerk enjoys {a[0]}, {b[0]}, and ___."
        ok, wr = (
            c[0],
            [
                (c[1], "an infinitive breaks the pattern of -ing forms."),
                (c[2], "the base form breaks the pattern of -ing forms."),
                (c[3], "a noun for the person breaks the pattern."),
            ],
        )
    else:
        a, b, c = r.sample(VERBF, 3)
        t = f"The trainee learned to {a[2]}, to {b[2]}, and ___."
        ok, wr = (
            c[1],
            [
                (c[0], "an -ing form breaks the pattern of infinitives."),
                (c[3], "a noun breaks the pattern of verbs."),
                (f"to {c[3]}", "“to” must be followed by a verb, not a noun."),
            ],
        )
    return t, ok, wr, "keeps all items in the list in the same grammatical form."


register(
    "Parallel structure",
    "Faulty parallelism",
    parallel,
    "Parallel structure",
    "Items in a list must share one grammatical form: all adjectives, all -ing words, or all infinitives.",
)

# ------------------------------------------------------------------ double negatives, word forms
DN = [
    ("He didn't see ___ errors in the report.", "any", ["no", "none", "nothing"]),
    ("She doesn't have ___ complaints.", "any", ["no", "none", "nothing"]),
    ("There isn't ___ left in the supply room.", "anything", ["nothing", "none", "no"]),
    ("We couldn't find ___ in the drawer.", "anything", ["nothing", "none", "no one"]),
    ("The clerk didn't tell ___ about the change.", "anyone", ["no one", "nobody", "none"]),
    ("They haven't received ___ notice.", "any", ["no", "none", "nothing"]),
    ("I can't find the file ___.", "anywhere", ["nowhere", "no place", "none"]),
    ("The cashier hasn't made ___ mistakes today.", "any", ["no", "none", "nothing"]),
    ("We didn't get ___ replies to the survey.", "any", ["no", "none", "nothing"]),
    ("He never told ___ about the plan.", "anyone", ["no one", "nobody", "none"]),
    ("The office doesn't have ___ spare chairs.", "any", ["no", "none", "nothing"]),
    ("She hasn't read ___ of the reports.", "any", ["none", "no", "nothing"]),
    ("There wasn't ___ in the box.", "anything", ["nothing", "none", "no"]),
    ("I didn't meet ___ at the lobby.", "anyone", ["no one", "nobody", "none"]),
]


def double_neg(r, d) -> Item:
    t, ok, wrong = r.choice(DN)
    return (
        t,
        ok,
        [(w, "together with the negative verb, this makes a double negative.") for w in wrong],
        "uses one negative only.",
    )


register(
    None,
    "Double negatives",
    double_neg,
    "Double negatives",
    "A negative verb (not, n't) needs “any” words (any, anything, anyone), not “no” words (no, nothing, none).",
)
fam(A3, "Double negatives", concept="Double negatives", tip="A negative verb needs “any” words, not “no” words.")(
    lambda r, d, leaf: blank_q(
        leaf, d, double_neg(r, d), "Double negatives", "A negative verb needs “any” words, not “no” words."
    )
)

WF_FRAMES = {
    "adj": [("He is a very ___ employee.", 0), ("Public servants should be ___.", 0)],
    "noun": [("The supervisor praised his ___.", 1), ("We value ___ in public servants.", 1)],
    "adv": [("He completed the task ___.", 2), ("She answered every question ___.", 2)],
}


def word_form(r, d) -> Item:
    slot = r.choice(list(WF_FRAMES))
    row = r.choice(ADJ)
    t, idx = r.choice(WF_FRAMES[slot])
    names = ["adjective", "noun", "adverb"]
    ok = row[idx]
    wr = [
        (row[i], f"this is the {names[i]} form; the blank needs the {names[idx]} form.") for i in range(3) if i != idx
    ] + [(row[3], "this is not a standard word.")]
    return t, ok, wr, f"needs the {names[idx]} form of the word."


register(
    None,
    "Incorrect word forms",
    word_form,
    "Word forms",
    "Check the job of the blank: describes a noun (adjective), names a thing (noun), or describes a verb (adverb).",
)

RED = [
    ("The manager asked the staff to return the documents.", "return back"),
    ("The package is a gift.", "free gift"),
    ("We reviewed the history of the program.", "past history"),
    ("The final result surprised everyone.", "end result"),
    ("The report is finished.", "completely finished"),
    ("Please repeat the instructions.", "repeat again"),
    ("The two offices will merge.", "merge together"),
    ("The supervisor made plans for the next quarter.", "future plans"),
    ("The shop is near the plaza.", "in close proximity to"),
    ("The audit gave an unexpected result.", "unexpected surprise"),
    ("The new policy is an innovation.", "new innovation"),
    ("Please enter your PIN.", "PIN number"),
    ("The clerk gave her opinion.", "personal opinion"),
    ("The staff will join the seminar.", "join together"),
    ("It is a fact that the fee increased.", "true fact"),
    ("The bonus was a pleasant addition.", "added bonus"),
]
RED_FULL = {
    "return back": "The manager asked the staff to return back the documents.",
    "free gift": "The package is a free gift.",
    "past history": "We reviewed the past history of the program.",
    "end result": "The end result surprised everyone.",
    "completely finished": "The report is completely finished.",
    "repeat again": "Please repeat the instructions again.",
    "merge together": "The two offices will merge together.",
    "future plans": "The supervisor made future plans for the next quarter.",
    "in close proximity to": "The shop is in close proximity to the plaza.",
    "unexpected surprise": "The audit gave an unexpected surprise.",
    "new innovation": "The new policy is a new innovation.",
    "PIN number": "Please enter your PIN number.",
    "personal opinion": "The clerk gave her personal opinion.",
    "join together": "The staff will join together in the seminar.",
    "true fact": "It is a true fact that the fee increased.",
    "added bonus": "The bonus was an added bonus.",
}


def redundancy(r, d, leaf):
    good, _ = r.choice(RED)
    bad = r.sample([RED_FULL[p] for _, p in RED if RED_FULL[p] != good], 3)
    return mk(
        leaf,
        d,
        "Which sentence is free of redundancy (unnecessary repetition)?",
        good,
        [(b, "this sentence repeats an idea that its words already contain.") for b in bad],
        "It says the idea once, without repeating it.",
        concept="Redundancy",
        tip="Cut words that repeat what another word already says: return back, free gift, past history.",
        show=str,
    )


fam(
    A3,
    "Redundancy",
    concept="Redundancy",
    tip="Cut words that repeat what another word already says: return back, free gift, past history.",
)(redundancy)
