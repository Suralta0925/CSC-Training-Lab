"""A3 error identification (continued) and A4 sentence structure. Every wrong option is wrong by construction."""

import random
import re

from app.generators.base import GenerationError
from app.generators.numerical.helpers import fam, mk

from .grammar import VERBS, cap1

A3, A4 = "A3", "A4"


def q(leaf, d, stem, ok, wrongs, why, concept, tip):
    return mk(leaf, d, stem, ok, wrongs, why, concept=concept, tip=tip, show=str)


# ------------------------------------------------------------------ capitalization (^ must be capital, ~ must be lower case)
CAPS = [
    "On ^Monday, the ~director of the ^Department of ^Health visited ^Cebu.",
    "^Mayor ^Reyes signed the ~ordinance in ^March.",
    "The ~clerk filed the papers in ^Manila last ^Friday.",
    "My ~uncle works at the ^Civil ^Service ^Commission.",
    "The ^Philippines celebrates its national ~holiday, ^Independence ^Day, in ^June.",
    "We visited ^Baguio and ^Burnham ^Park during the ~summer break.",
    "^Dr. ^Santos is a ~professor at the ^University of the ^Philippines.",
    "The ~mayor of ^Davao met the ~governor on ^Tuesday.",
    "Our ~office will close on ^Christmas ^Day and reopen in ^January.",
    "She studied ~engineering at ^Mapua before joining the ^Bureau of ^Customs.",
    "The ~river near ^Iloilo floods every ^August.",
    "^President ^Marcos spoke at the ~convention in ^Manila.",
    "The ~committee will meet in ^Cagayan de ^Oro next ^Wednesday.",
    "Ask ^Ms. ^Lim, the ~supervisor, about the ~schedule.",
]


def build_caps(text: str, mode: str = "ok") -> str:
    return re.sub(
        r"([\^~])([A-Za-z]+)",
        lambda m: m[2] if mode == "ok" else (m[2].lower() if m[1] == "^" else m[2].capitalize()),
        text,
    )


def cap_variants(text: str, r: random.Random) -> list[str]:
    toks = list(re.finditer(r"([\^~])([A-Za-z]+)", text))
    caps = [m for m in toks if m[1] == "^"]
    commons = [m for m in toks if m[1] == "~"]
    outs = set()
    for m in r.sample(caps, len(caps)):
        outs.add(rebuild(text, {m.start()}))
    for m in r.sample(commons, len(commons)):
        outs.add(rebuild(text, {m.start()}))
    if len(caps) >= 2 and commons:
        outs.add(rebuild(text, {caps[0].start(), commons[0].start()}))
    outs.discard(build_caps(text))
    return sorted(outs)


def rebuild(text: str, flip: set[int]) -> str:
    def sub(m):
        if m.start() in flip:
            return m[2].lower() if m[1] == "^" else m[2].capitalize()
        return m[2]

    return re.sub(r"([\^~])([A-Za-z]+)", sub, text)


@fam(
    A3,
    "Capitalization",
    concept="Capitalization",
    tip="Capitalize names of people, places, months, days, holidays, titles before names, and official offices. Do not capitalize common nouns or seasons.",
)
def capitalization(r, d, leaf):
    t = r.choice(CAPS)
    wr = cap_variants(t, r)
    if len(wr) < 3:
        raise GenerationError("capitalization variants")
    return q(
        leaf,
        d,
        "Which sentence is correctly capitalized?",
        build_caps(t),
        [(w, "a capital letter is missing or used where it does not belong.") for w in r.sample(wr, 3)],
        "Proper names, months, days, holidays and titles before names are capitalized; common nouns and seasons are not.",
        "Capitalization",
        "Capitalize names of people, places, months, days, holidays, titles before names, and official offices.",
    )


# ------------------------------------------------------------------ punctuation (each wrong option has a definite error)
PUNCT = [
    (
        "The clerk bought pens, folders, and staplers.",
        [
            "The clerk bought pens folders, and staplers.",
            "The clerk bought, pens, folders, and staplers.",
            "The clerk, bought pens, folders, and staplers.",
        ],
    ),
    (
        "Although it was late, the manager signed the report.",
        [
            "Although it was late the manager signed the report.",
            "Although, it was late the manager signed the report.",
            "Although it was late, the manager, signed the report.",
        ],
    ),
    (
        "Ana studied hard, but she did not pass.",
        [
            "Ana studied hard but, she did not pass.",
            "Ana studied, hard but she did not pass.",
            "Ana studied hard; but she did not pass.",
        ],
    ),
    (
        "Mr. Cruz, the new supervisor, arrived early.",
        [
            "Mr. Cruz the new supervisor, arrived early.",
            "Mr. Cruz, the new supervisor arrived early.",
            "Mr. Cruz the new supervisor arrived early.",
        ],
    ),
    (
        "The meeting starts at 9:00 a.m.; lunch follows at noon.",
        [
            "The meeting starts at 9:00 a.m., lunch follows at noon.",
            "The meeting starts at 9:00 a.m. lunch follows at noon.",
            "The meeting starts at 9:00 a.m.; and lunch follows at noon.",
        ],
    ),
    (
        "Please bring the following: a pen, an ID, and a folder.",
        [
            "Please bring the following, a pen, an ID, and a folder.",
            "Please bring: the following a pen, an ID, and a folder.",
            "Please bring the following; a pen, an ID, and a folder.",
        ],
    ),
    (
        "It's raining, so the event is moved indoors.",
        [
            "Its raining, so the event is moved indoors.",
            "It's raining so, the event is moved indoors.",
            "Its' raining, so the event is moved indoors.",
        ],
    ),
    (
        "Ms. Lim, please sign here.",
        ["Ms. Lim please sign here.", "Ms. Lim; please sign here.", "Ms. Lim, please, sign here."],
    ),
    (
        "We need three things: time, money, and support.",
        [
            "We need three things, time, money, and support.",
            "We need: three things time, money, and support.",
            "We need three things; time, money, and support.",
        ],
    ),
    (
        "Before you leave, please lock the cabinet.",
        [
            "Before you leave please lock the cabinet.",
            "Before, you leave please lock the cabinet.",
            "Before you leave, please, lock the cabinet.",
        ],
    ),
    (
        "She was tired; nevertheless, she finished the audit.",
        [
            "She was tired, nevertheless, she finished the audit.",
            "She was tired nevertheless she finished the audit.",
            "She was tired: nevertheless, she finished the audit.",
        ],
    ),
    (
        "On June 5, 2027, the exam will be held.",
        [
            "On June 5 2027 the exam will be held.",
            "On June, 5, 2027, the exam will be held.",
            "On June 5, 2027; the exam will be held.",
        ],
    ),
    (
        "Cebu, Davao, and Iloilo are major cities.",
        [
            "Cebu Davao, and Iloilo are major cities.",
            "Cebu, Davao, and, Iloilo are major cities.",
            "Cebu, Davao, and Iloilo, are major cities.",
        ],
    ),
    (
        "He said that he would come.",
        ["He said, that he would come.", "He said that, he would come.", "He said that he would, come."],
    ),
    (
        "The report is incomplete; therefore, it cannot be approved.",
        [
            "The report is incomplete, therefore, it cannot be approved.",
            "The report is incomplete; therefore it, cannot be approved.",
            "The report is incomplete therefore, it cannot be approved.",
        ],
    ),
    (
        "The clerk's desk is near the window.",
        [
            "The clerks desk is near the window.",
            "The clerk's' desk is near the window.",
            "The clerk,s desk is near the window.",
        ],
    ),
]


@fam(
    A3,
    "Punctuation",
    concept="Punctuation",
    tip="Comma after an introductory clause, commas in a series and around extra information, semicolon between related complete sentences, colon before a list.",
)
def punctuation(r, d, leaf):
    ok, wrong = r.choice(PUNCT)
    return q(
        leaf,
        d,
        "Which sentence is correctly punctuated?",
        ok,
        [(w, "a punctuation mark is missing, misplaced, or the wrong kind.") for w in wrong],
        "The punctuation follows the standard rule for this kind of sentence.",
        "Punctuation",
        "Comma after an introductory clause, commas in a series and around extra information, semicolon between related complete sentences, colon before a list.",
    )


# ------------------------------------------------------------------ fragments and run-ons
INDEP = [
    "The clerk filed the report",
    "The supervisor approved the budget",
    "Ana submitted her application",
    "The office closes at five",
    "The printer needs new ink",
    "Mr. Cruz reviewed the contract",
    "The staff attended the seminar",
    "The new policy takes effect in June",
    "The cashier counted the money",
    "The auditors finished the inspection",
]
DEP = [
    "Because the deadline was near",
    "Although the printer was broken",
    "When the supervisor arrived",
    "If the form is complete",
    "After the meeting ended",
    "Unless the fee is paid",
    "While the staff were at lunch",
    "Since the power was out",
]
PARTIC = [
    "Running down the hallway to the office",
    "Waiting for the approval of the budget",
    "Filled with files and old receipts",
    "To finish the report before noon",
    "Hoping for a quick response from the director",
    "Standing near the entrance of the building",
]
NOUNP = [
    "The tired clerk at the front counter",
    "A long line of applicants outside the office",
    "The report on the supervisor's desk",
    "Several boxes of unused folders",
    "The new employees from the Records Section",
    "An old printer in the storage room",
]


@fam(
    A3,
    "Sentence fragments",
    concept="Sentence fragments",
    tip="A complete sentence needs a subject, a verb, and a complete thought. A clause starting with because, although, when or if is not complete alone.",
)
def fragments(r, d, leaf):
    ok = r.choice(INDEP) + "."
    wrong = [r.choice(DEP) + ".", r.choice(PARTIC) + ".", r.choice(NOUNP) + "."]
    return q(
        leaf,
        d,
        "Which of the following is a complete sentence?",
        ok,
        [
            (wrong[0], "a clause that begins with a subordinating word cannot stand alone."),
            (wrong[1], "this phrase has no subject and main verb."),
            (wrong[2], "this noun phrase has no verb."),
        ],
        "It has a subject, a main verb, and expresses a complete thought.",
        "Sentence fragments",
        "A complete sentence needs a subject, a verb, and a complete thought.",
    )


PAIRS = [
    ("The deadline is tomorrow", "the staff are working late"),
    ("The server was down", "the clerks used paper forms"),
    ("Ana finished early", "she helped her teammates"),
    ("The budget was approved", "the project started on Monday"),
    ("The road was flooded", "the bus took another route"),
    ("The office was quiet", "the printer hummed in the corner"),
    ("Mr. Reyes was absent", "his assistant led the meeting"),
    ("The fee was paid", "the permit was released"),
    ("The exam is hard", "the reviewer is helpful"),
]


@fam(
    A3,
    "Run-on sentences",
    concept="Run-on sentences",
    tip="Two complete sentences must be joined with a semicolon, a period, or a comma plus a conjunction. Two sentences run together or joined by a bare comma are run-ons.",
)
def runons(r, d, leaf):
    a, b = r.choice(PAIRS)
    style = r.choice(["semi", "comma_and", "period"])
    ok = {"semi": f"{a}; {b}.", "comma_and": f"{a}, and {b}.", "period": f"{a}. {cap1(b)}."}[style]
    wr = [
        (f"{a} {b}.", "two complete sentences are run together with no punctuation (a fused sentence)."),
        (f"{a}, {b}.", "a comma alone cannot join two complete sentences (a comma splice)."),
        (f"{a}, therefore {b}.", "a comma before “therefore” still joins two sentences incorrectly; use a semicolon."),
    ]
    return q(
        leaf,
        d,
        "Which choice correctly joins the two ideas without a run-on?",
        ok,
        [(w, why) for w, why in wr],
        "The ideas are joined correctly.",
        "Run-on sentences",
        "Join two complete sentences with a semicolon, a period, or a comma plus a conjunction.",
    )


# ------------------------------------------------------------------ modifiers
MISPLACED = [
    (
        "The manager approved the request that was submitted late.",
        [
            "The manager that was submitted late approved the request.",
            "The manager approved that was submitted late the request.",
        ],
    ),
    (
        "The employees who worked overtime received a bonus.",
        ["The employees received a bonus who worked overtime.", "Who worked overtime the employees received a bonus."],
    ),
    (
        "She bought a laptop with a broken screen.",
        ["She with a broken screen bought a laptop.", "With a broken screen, she bought a laptop."],
    ),
    (
        "The visitor read the notice posted on the door.",
        ["The visitor posted on the door read the notice.", "Posted on the door, the visitor read the notice."],
    ),
    (
        "The clerk handed the folder stamped URGENT to the director.",
        [
            "The clerk stamped URGENT handed the folder to the director.",
            "Stamped URGENT, the clerk handed the folder to the director.",
        ],
    ),
    (
        "We received a letter from the bank about the loan.",
        [
            "We received about the loan a letter from the bank only.",
            "About the loan we received from the bank a letter .",
        ],
    ),
]


@fam(
    A3,
    "Misplaced modifiers",
    concept="Misplaced modifiers",
    tip="Place a modifier next to the word it describes. A modifier in the wrong place describes the wrong thing.",
)
def misplaced(r, d, leaf):
    rows = MISPLACED[:5]  # the sixth entry is kept out: its wrong options are not clean examples
    ok, bad = r.choice(rows)
    pool = [b for o, bs in rows if o != ok for b in bs[:1]]
    wr = [bad[0]] + r.sample(pool, 2)
    return q(
        leaf,
        d,
        "Which sentence has its modifier correctly placed?",
        ok,
        [(w, "the modifier sits next to the wrong word, so the meaning is confused.") for w in wr],
        "The modifier is next to the word it describes.",
        "Misplaced modifiers",
        "Place a modifier next to the word it describes.",
    )


DANGLE = [
    (
        "Walking to the office",
        "Ana",
        "saw a rainbow",
        ["a rainbow appeared in the sky", "the rain began to fall", "the umbrella was left at home"],
    ),
    (
        "After finishing the report",
        "the clerk",
        "went home",
        ["the lights were turned off", "the office was locked", "the computer was shut down"],
    ),
    (
        "Having studied all night",
        "Ben",
        "passed the exam",
        ["the exam was easy", "the questions seemed familiar", "the results were posted"],
    ),
    (
        "While waiting for the bus",
        "Liza",
        "read the memo",
        ["the memo was read twice", "the rain started again", "the schedule was checked"],
    ),
    (
        "To qualify for the promotion",
        "Mr. Cruz",
        "completed the training",
        ["the training was completed early", "the certificate was required", "a passing grade was needed"],
    ),
    (
        "Opening the file cabinet",
        "the secretary",
        "found the missing contract",
        ["the missing contract was found", "a dusty folder was inside", "the drawer was stuck"],
    ),
    (
        "Driving to the branch office",
        "Pedro",
        "heard the news on the radio",
        ["the news was heard on the radio", "the radio was playing loudly", "the traffic was heavy"],
    ),
    (
        "Tired after the long meeting",
        "the director",
        "left early",
        ["the afternoon was quiet", "the office was empty", "the lights were off"],
    ),
]


@fam(
    A3,
    "Dangling modifiers",
    concept="Dangling modifiers",
    tip="The word right after an opening phrase must be the one doing the action in that phrase.",
)
def dangling(r, d, leaf):
    mod, subj, pred, wrongs = r.choice(DANGLE)
    ok = f"{mod}, {subj} {pred}."
    wr = [f"{mod}, {w}." for w in r.sample(wrongs, 3)]
    return q(
        leaf,
        d,
        "Which sentence has NO dangling modifier?",
        ok,
        [(w, "the opening phrase describes a thing that cannot do that action.") for w in wr],
        f"“{cap1(subj) if subj[0].islower() else subj}” is the one who does the action in the opening phrase.",
        "Dangling modifiers",
        "The word right after an opening phrase must be the one doing the action in that phrase.",
    )


# ------------------------------------------------------------------ A4 voice
OBJS_S = ["the report", "the letter", "the budget", "the contract", "the schedule", "the file"]
OBJS_P = ["the reports", "the letters", "the budgets", "the contracts", "the schedules", "the files"]
AGENTS = ["the clerk", "the supervisor", "the secretary", "Ms. Cruz", "Mr. Reyes"]
AGENTS_P = ["the clerks", "the supervisors", "the secretaries", "the officers"]
VOICE_VERBS = ["write", "take", "give", "choose", "send", "break", "draw", "find", "buy", "bring", "teach", "see"]


def be(plural, tense):
    return {"past": "were" if plural else "was", "present": "are" if plural else "is", "future": "will be"}[tense]


@fam(
    A4,
    "Active and passive voice",
    concept="Active and passive voice",
    tip="Passive: the receiver becomes the subject, then a form of “be” + past participle, then “by” + the doer.",
)
def voice(r, d, leaf):
    base = r.choice(VOICE_VERBS)
    s3, past, pp, ing = VERBS[base]
    plural_obj = r.random() < 0.5
    obj = r.choice(OBJS_P if plural_obj else OBJS_S)
    plural_ag = r.random() < 0.3
    agent = r.choice(AGENTS_P if plural_ag else AGENTS)
    tense = r.choice(["past", "present", "future"])
    verb_active = {"past": past, "present": base if plural_ag else s3, "future": f"will {base}"}[tense]
    active = f"{cap1(agent)} {verb_active} {obj}."
    passive = f"{cap1(obj)} {be(plural_obj, tense)} {pp} by {agent}."
    wrong_num = f"{cap1(obj)} {be(not plural_obj, tense) if tense != 'future' else 'will being'} {pp} by {agent}."
    other_t = [t for t in ("past", "present", "future") if t != tense][0]
    wrong_tense = f"{cap1(obj)} {be(plural_obj, other_t)} {pp} by {agent}."
    swapped = f"{cap1(agent)} {be(plural_ag, tense)} {pp} by {obj}."
    if tense == "future":
        wrong_num = f"{cap1(obj)} will {pp} by {agent}."
    return q(
        leaf,
        d,
        f"Which sentence is the passive voice form of: “{active}”",
        passive,
        [
            (wrong_num, "the verb phrase is not formed correctly."),
            (wrong_tense, "the tense changed from the original sentence."),
            (swapped, "the doer and receiver are swapped, which changes the meaning."),
        ],
        "The receiver becomes the subject, with “be” + past participle and “by” + the doer.",
        "Active and passive voice",
        "Passive: the receiver becomes the subject, then “be” + past participle, then “by” + the doer.",
    )


# ------------------------------------------------------------------ A4 direct and indirect speech
SPK = [("Ana", "she"), ("Maria", "she"), ("Ben", "he"), ("Mr. Cruz", "he"), ("Liza", "she")]
THINGS_DS = ["the report", "the memo", "the form", "the schedule"]


@fam(
    A4,
    "Direct and indirect speech",
    concept="Reported speech",
    tip="In reported speech, shift the tense back (am→was, will→would, finished→had finished), change pronouns, and change time words (tomorrow→the next day, yesterday→the day before).",
)
def reported(r, d, leaf):
    name, pro = r.choice(SPK)
    thing = r.choice(THINGS_DS)
    kind = r.choice(["be", "will", "past", "present"])
    if kind == "be":
        direct, ok = "I am busy today.", f"{name} said that {pro} was busy that day."
        wr = [
            f"{name} said that {pro} is busy today.",
            f"{name} said that I was busy that day.",
            f"{name} said that {pro} will be busy that day.",
        ]
    elif kind == "will":
        direct, ok = f"I will submit {thing} tomorrow.", f"{name} said that {pro} would submit {thing} the next day."
        wr = [
            f"{name} said that {pro} will submit {thing} tomorrow.",
            f"{name} said that {pro} would submit {thing} tomorrow.",
            f"{name} said that I would submit {thing} the next day.",
        ]
    elif kind == "past":
        direct, ok = f"I finished {thing} yesterday.", f"{name} said that {pro} had finished {thing} the day before."
        wr = [
            f"{name} said that {pro} finished {thing} yesterday.",
            f"{name} said that {pro} had finished {thing} yesterday.",
            f"{name} said that I had finished {thing} the day before.",
        ]
    else:
        direct, ok = f"I need {thing} now.", f"{name} said that {pro} needed {thing} then."
        wr = [
            f"{name} said that {pro} needs {thing} now.",
            f"{name} said that I needed {thing} then.",
            f"{name} said that {pro} needed {thing} now.",
        ]
    return q(
        leaf,
        d,
        f"Which is the correct indirect speech for: {name} said, “{direct}”",
        ok,
        [(w, "the tense, pronoun, or time word was not changed correctly.") for w in wr],
        "The tense moves back, the pronoun changes, and the time word changes.",
        "Reported speech",
        "Shift the tense back, change the pronouns, and change time words (tomorrow→the next day, yesterday→the day before).",
    )


# ------------------------------------------------------------------ A4 sentence types and clauses
SUBORD = [
    "because the deadline was near",
    "although it was raining",
    "when the bell rang",
    "if the form is complete",
    "after the meeting ended",
    "since the power was out",
]
CONJS = ["and", "but", "so"]
IND2 = [
    "The clerk filed the report",
    "The supervisor approved the budget",
    "Ana submitted her application",
    "The office closes at five",
    "The printer needs new ink",
    "Mr. Cruz reviewed the contract",
    "The staff attended the seminar",
    "The cashier counted the money",
]
IND_LOWER = lambda s: s if s.split()[0] in ("Ana", "Mr.", "Ms.") else s[0].lower() + s[1:]
SIMPLE_EXTRA = [
    "The clerk and the cashier checked and signed the form.",
    "The tired staff left the office quietly.",
    "After the long meeting, the director went home.",
    "The new policy takes effect in June.",
    "Ana and Ben reviewed the contract in the conference room.",
]


def sentence(r, kind: str) -> str:
    a, b = r.sample(IND2, 2)
    sub = r.choice(SUBORD)
    if kind == "simple":
        return r.choice(SIMPLE_EXTRA + [a + "."])
    if kind == "compound":
        return f"{a}, {r.choice(CONJS)} {IND_LOWER(b)}."
    if kind == "complex":
        return f"{a} {sub}." if r.random() < 0.5 else f"{cap1(sub)}, {IND_LOWER(a)}."
    if kind == "compound-complex":
        return f"{a}, {r.choice(CONJS)} {IND_LOWER(b)} {sub}."
    raise ValueError(kind)


TYPES = ["simple", "compound", "complex", "compound-complex"]
DEF = {
    "simple": "one independent clause and no dependent clause",
    "compound": "two independent clauses and no dependent clause",
    "complex": "one independent clause and at least one dependent clause",
    "compound-complex": "two independent clauses and at least one dependent clause",
}


def type_leaf(kind: str, leaf_name: str):
    def gen(r, d, leaf):
        ok = sentence(r, kind)
        wrongs = [sentence(r, k) for k in TYPES if k != kind]
        return q(
            leaf,
            d,
            f"Which of the following is a {kind} sentence?",
            ok,
            [
                (w, f"this is a {k} sentence, not a {kind} one.")
                for w, k in zip(wrongs, [k for k in TYPES if k != kind])
            ],
            f"A {kind} sentence has {DEF[kind]}.",
            "Sentence types",
            "Count the independent and dependent clauses: simple (1), compound (2+ independent), complex (1 + dependent), compound-complex (both).",
        )

    fam(A4, leaf_name, concept="Sentence types", tip="Count the independent and dependent clauses.")(gen)

    def gen2(r, d, leaf):
        s = sentence(r, kind)
        others = [k for k in TYPES if k != kind]
        return q(
            leaf,
            d,
            f"What kind of sentence is this? “{s}”",
            kind,
            [(k, f"count the clauses: this sentence has {DEF[kind]}.") for k in others],
            f"It has {DEF[kind]}, so it is {kind}.",
            "Sentence types",
            "Count the independent and dependent clauses.",
        )

    fam(A4, leaf_name, concept="Sentence types", tip="Count the independent and dependent clauses.")(gen2)


for _k, _n in [
    ("simple", "Simple sentences"),
    ("compound", "Compound sentences"),
    ("complex", "Complex sentences"),
    ("compound-complex", "Compound-complex sentences"),
]:
    type_leaf(_k, _n)


@fam(
    A4,
    "Dependent clauses",
    concept="Dependent clauses",
    tip="A dependent clause has a subject and verb but cannot stand alone; it starts with words like because, although, when, if, after, since.",
)
def dep_clauses(r, d, leaf):
    ok = r.choice(DEP_Q) + "."
    wr = r.sample([x + "." for x in INDEP], 3)
    return q(
        leaf,
        d,
        "Which of the following is a dependent clause?",
        ok,
        [(w, "this is an independent clause; it can stand alone as a sentence.") for w in wr],
        "It begins with a subordinating word and cannot stand alone.",
        "Dependent clauses",
        "A dependent clause cannot stand alone.",
    )


DEP_Q = DEP


@fam(
    A4,
    "Independent clauses",
    concept="Independent clauses",
    tip="An independent clause has a subject and a verb and expresses a complete thought.",
)
def indep_clauses(r, d, leaf):
    ok = r.choice(INDEP) + "."
    wr = r.sample([x + "." for x in DEP], 3)
    return q(
        leaf,
        d,
        "Which of the following is an independent clause?",
        ok,
        [(w, "this clause starts with a subordinating word, so it cannot stand alone.") for w in wr],
        "It can stand alone as a complete sentence.",
        "Independent clauses",
        "An independent clause expresses a complete thought.",
    )


SP = [
    ("The tired clerk", "typed the long report slowly"),
    ("My supervisor", "approved the new budget yesterday"),
    ("The young applicants", "filled out the long form"),
    ("Our new office", "opens early every morning"),
    ("The old printer", "jammed again this afternoon"),
    ("Ms. Cruz and Mr. Reyes", "reviewed the contract carefully"),
]


@fam(
    A4,
    "Subject and predicate",
    concept="Subject and predicate",
    tip="The complete subject is who or what the sentence is about, with its describing words. The predicate says what the subject does or is.",
)
def subj_pred(r, d, leaf):
    subj, pred = r.choice(SP)
    sent = f"{subj} {pred}."
    ask = r.choice(["subject", "predicate"])
    other = r.choice([x for x in SP if x[0] != subj])
    if ask == "subject":
        wr = [
            (pred, "this is the predicate."),
            (subj.split()[-1] if " and " not in subj else subj.split(" and ")[0], "this is only part of the subject."),
            (f"{subj} {pred.split()[0]}", "this mixes the subject with the verb."),
        ]
        return q(
            leaf,
            d,
            f"What is the complete subject of: “{sent}”",
            subj,
            [(w, why) for w, why in wr],
            "The complete subject names who or what the sentence is about.",
            "Subject and predicate",
            "Ask who or what the sentence is about.",
        )
    wr = [
        (subj, "this is the subject."),
        (" ".join(pred.split()[1:]), "this leaves out the verb."),
        (pred.split()[0], "this is only the verb, not the whole predicate."),
    ]
    return q(
        leaf,
        d,
        f"What is the complete predicate of: “{sent}”",
        pred,
        [(w, why) for w, why in wr],
        "The predicate says what the subject does.",
        "Subject and predicate",
        "The predicate says what the subject does or is.",
    )


# ------------------------------------------------------------------ neighbouring categories get their own question formats
from .grammar import REL_NAMES, TRANS, parallel  # noqa: E402

LEADS = [
    "Good record keeping is the foundation of an efficient office.",
    "Public offices serve people best when their routines are clear.",
    "Small habits at work can change how a team performs.",
    "Every agency depends on staff who understand their duties.",
]


@fam(
    "A5",
    "Paragraph coherence and cohesion",
    concept="Cohesion within a paragraph",
    tip="Transitions link sentences: decide the relationship first, then choose the signal word.",
)
def paragraph_cohesion(r, d, leaf):
    rel = r.choice(["addition", "contrast", "result", "example"])
    words, pairs = TRANS[rel]
    a, b = r.choice(pairs)
    lead = r.choice(LEADS)
    ok = r.choice(words)
    if r.random() < 0.5:
        banned = {rel} | ({"example"} if rel == "addition" else {"addition"} if rel == "example" else set())
        pool = [w for k in ("addition", "contrast", "result", "example") if k not in banned for w in TRANS[k][0]]
        return q(
            leaf,
            d,
            f"Which transition best links the last two sentences of the paragraph? “{lead} {a} ___, {b[0].lower() + b[1:]}”",
            ok,
            [(w, "this word signals a different relationship between the two sentences.") for w in r.sample(pool, 3)],
            f"The last sentence {REL_NAMES[rel]}, so “{ok}” fits.",
            "Cohesion within a paragraph",
            "Decide how the sentences relate, then pick the signal word.",
        )
    names = list(REL_NAMES)
    wr = [(f"It {REL_NAMES[n]}.", "the transition word signals a different relationship.") for n in names if n != rel]
    return q(
        leaf,
        d,
        f"Read the paragraph. How does its last sentence relate to the sentence before it? “{lead} {a} {ok}, {b[0].lower() + b[1:]}”",
        f"It {REL_NAMES[rel]}.",
        wr,
        f"“{ok}” signals that the last sentence {REL_NAMES[rel]}.",
        "Cohesion within a paragraph",
        "The transition word names the relationship between two sentences.",
    )


@fam(
    "A4",
    "Parallel sentence construction",
    concept="Parallel structure",
    tip="Items in a list must share one grammatical form.",
)
def parallel_revision(r, d, leaf):
    t, ok, wr, rule = parallel(r, d)
    faulty = wr[0][0]
    rest = [w for w, _ in wr[1:]]
    options = [(t.replace("___", w), "this revision still breaks the pattern of the list.") for w in rest]
    options.append(("No change is needed.", "the sentence is not parallel, so it needs a change."))
    return q(
        leaf,
        d,
        f"Which is the best revision of this sentence? “{t.replace('___', faulty)}”",
        t.replace("___", ok),
        options,
        f"“{t.replace('___', ok)}” {rule}",
        "Parallel structure",
        "Make every item in a list the same grammatical form.",
    )


NEG = {"can": "cannot", "will": "will not", "must": "must not", "should": "should not"}


@fam(
    "A4",
    "Sentence transformation",
    concept="Sentence transformation",
    tip="Change the form, keep the meaning: a statement becomes a negative or a question using do/does/did or the helping verb.",
)
def transform(r, d, leaf):
    subj = r.choice(["The clerk", "Mr. Reyes", "The secretary", "Ms. Cruz", "The supervisor", "Our officer"])
    base = r.choice(VOICE_VERBS)
    s3, past, pp, ing = VERBS[base]
    obj = r.choice(OBJS_S)
    lower = subj if subj.startswith(("Mr.", "Ms.")) else subj[0].lower() + subj[1:]
    kind = r.choice(["present", "past", "modal"] if d > 1 else ["present", "past"])
    ask = r.choice(["negative", "question"])
    if kind == "present":
        stmt = f"{subj} {s3} {obj}."
        right = f"{subj} does not {base} {obj}." if ask == "negative" else f"Does {lower} {base} {obj}?"
        wr = (
            [f"{subj} does not {s3} {obj}.", f"{subj} do not {base} {obj}.", f"{subj} not {base} {obj}."]
            if ask == "negative"
            else [f"Does {lower} {s3} {obj}?", f"Do {lower} {base} {obj}?", f"{subj} does {base} {obj}?"]
        )
    elif kind == "past":
        stmt = f"{subj} {past} {obj}."
        right = f"{subj} did not {base} {obj}." if ask == "negative" else f"Did {lower} {base} {obj}?"
        wr = (
            [f"{subj} did not {past} {obj}.", f"{subj} does not {base} {obj}.", f"{subj} not {past} {obj}."]
            if ask == "negative"
            else [f"Did {lower} {past} {obj}?", f"Does {lower} {base} {obj}?", f"{subj} did {base} {obj}?"]
        )
    else:
        m = r.choice(list(NEG))
        stmt = f"{subj} {m} {base} {obj}."
        right = f"{subj} {NEG[m]} {base} {obj}." if ask == "negative" else f"{cap1(m)} {lower} {base} {obj}?"
        wr = (
            [f"{subj} {m} not {s3} {obj}.", f"{subj} does not {m} {base} {obj}.", f"{subj} {NEG[m]} {past} {obj}."]
            if ask == "negative"
            else [f"Does {lower} {m} {base} {obj}?", f"{cap1(m)} {lower} {s3} {obj}?", f"{subj} {m} {base} {obj}?"]
        )
    why = "the helping verb or the verb form is not used correctly."
    stem = (
        f"Which sentence is the negative form of: “{stmt}”"
        if ask == "negative"
        else f"Which sentence turns this statement into a yes/no question: “{stmt}”"
    )
    return q(
        leaf,
        d,
        stem,
        right,
        [(w, why) for w in wr if w != right],
        "Use do/does/did (or the helping verb) with the base verb; in a question the helping verb comes first.",
        "Sentence transformation",
        "Change the form, keep the meaning.",
    )
