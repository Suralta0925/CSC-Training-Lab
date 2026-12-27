"""Screened vocabulary built from the locally installed WordNet corpus and word-frequency data. Works offline."""

import difflib
import random
import re
import threading
from dataclasses import dataclass, field
from functools import lru_cache

# NLTK's WordNet reader shares file handles and is not thread-safe: every WordNet access takes this lock.
WN_LOCK = threading.RLock()

# Words never used as an answer or option (offensive, sexual, violent or otherwise unsuitable for study material).
BLOCKED = set(
    [
        "slut",
        "whore",
        "bitch",
        "bastard",
        "fuck",
        "shit",
        "damn",
        "crap",
        "crappy",
        "piss",
        "ass",
        "asinine",
        "sex",
        "sexy",
        "porn",
        "nude",
        "naked",
        "gay",
        "queer",
        "retarded",
        "lame",
        "crippled",
        "handicapped",
        "dumb",
        "moron",
        "idiot",
        "imbecile",
        "savage",
        "primitive",
        "nasty",
        "stupid",
        "fatty",
        "skinny",
        "ugly",
        "hell",
        "hellish",
        "damned",
        "bloody",
        "drunk",
        "drunken",
        "boozy",
        "stoned",
        "tipsy",
        "sauced",
        "pissed",
        "horny",
        "kinky",
        "erotic",
        "lustful",
        "lewd",
        "boob",
        "breast",
        "homosexual",
        "booty",
        "mating",
        "pistol",
        "gun",
        "rifle",
        "bomb",
        "weapon",
        "sperm",
        "semen",
        "urine",
        "feces",
        "vomit",
        "corpse",
        "cadaver",
        "casino",
        "gambling",
        "alcohol",
        "beer",
        "liquor",
        "wine",
        "whiskey",
        "vodka",
        "cigarette",
        "tobacco",
        "marijuana",
        "abortion",
        "pregnant",
        "pregnancy",
        "bosom",
        "nipple",
        "buttocks",
        "rectum",
        "anus",
        "bowel",
        "intercourse",
        "prostitute",
        "brothel",
        "mistress",
        "lover",
        "affair",
        "devil",
        "satan",
        "demon",
        "heaven",
        "god",
        "lord",
        "jackass",
        "twat",
        "cuckoo",
        "goof",
        "dork",
        "nerd",
        "geek",
        "jerk",
        "creep",
        "wimp",
        "sissy",
        "loser",
        "freak",
        "bum",
        "tramp",
        "hussy",
        "skank",
        "thug",
        "punk",
        "dope",
        "dopey",
        "bimbo",
        "hick",
        "yokel",
        "redneck",
        "honky",
        "chink",
        "spic",
        "wop",
        "kike",
        "dyke",
        "fag",
        "faggot",
        "homo",
        "tranny",
        "cripple",
        "gimp",
        "spaz",
        "lunatic",
        "psycho",
        "maniac",
        "crazy",
        "insane",
        "nuts",
        "nutty",
        "loony",
        "deranged",
        "demented",
        "mad",
        "murder",
        "rape",
        "suicide",
        "kill",
        "torture",
        "slave",
        "nazi",
        "terrorist",
        "genital",
        "genitals",
        "sexual",
        "erotic",
        "zero",
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
        "ten",
        "eleven",
        "twelve",
        "twenty",
        "thirty",
        "forty",
        "fifty",
        "sixty",
        "seventy",
        "eighty",
        "ninety",
        "hundred",
        "thousand",
        "million",
        "billion",
        "first",
        "second",
        "third",
        "fourth",
        "fifth",
        "sixth",
        "seventh",
        "eighth",
        "ninth",
        "tenth",
    ]
)
GLOSS_BAD = re.compile(
    r"\b(?:slang|vulgar|offensive|derogatory|obscene|sex\w*|genital\w*|racial|ethnic|disparag\w*|insulting|pejorative|religio\w*|"
    r"deity|saint|nazi|kill\w*|murder\w*|suicid\w*|rape|penis|vagina|anus|rectum|breast\w*|buttock\w*|nipple|excret\w*|"
    r"urin\w*|feces|faec\w*|erotic\w*|prostitut\w*|intercourse|pregnan\w*|menstru\w*|semen|sperm|drug\w*|narcotic\w*|"
    r"alcohol\w*|intoxicat\w*|gambl\w*|weapon\w*|torture|abuse\w*|corps\w*|cadaver|dead|death|die|dying)\b",
    re.I,
)


@dataclass
class Entry:
    word: str
    pos: str  # 'n', 'v', 'a'
    tier: int  # 1 easy, 2 intermediate, 3 hard
    gloss: str
    synonyms: list[str] = field(default_factory=list)
    antonyms: list[str] = field(default_factory=list)
    related: frozenset = frozenset()


def tier_of(z: float) -> int:
    return 1 if z >= 4.2 else 2 if z >= 3.4 else 3


def _variant(a: str, b: str) -> bool:
    return difflib.SequenceMatcher(None, a, b).ratio() > 0.78


class Lexicon:
    def __init__(self, top_n: int = 30000):
        from nltk.corpus import wordnet as wn
        from wordfreq import top_n_list, zipf_frequency

        self.wn, self.zf = wn, lambda w: zipf_frequency(w, "en")
        self.entries: dict[tuple[str, int], list[Entry]] = {}
        self.by_word: dict[tuple[str, str], Entry] = {}
        for w in top_n_list("en", top_n):
            if not re.fullmatch(r"[a-z]{4,}", w) or w in BLOCKED or GLOSS_BAD.search(w) or not 2.5 <= self.zf(w) <= 6:
                continue
            for pos in ("n", "v", "a"):
                e = self._entry(w, pos)
                if e:
                    self.entries.setdefault((e.pos, e.tier), []).append(e)
                    self.by_word[(w, pos)] = e

    def _first(self, w, pos):
        ss = self.wn.synsets(w, pos=pos if pos != "a" else "a")
        if pos == "a":
            ss = [s for s in self.wn.synsets(w) if s.pos() in ("a", "s")]
        return ss[0] if ss else None

    def _ok_word(self, w: str) -> bool:
        return (
            bool(re.fullmatch(r"[a-z]{4,}", w))
            and w not in BLOCKED
            and self.zf(w) >= 3.0
            and not re.fullmatch(r"[ivxlcdm]+", w)
            and not GLOSS_BAD.search(w)
        )

    def _dominant(self, w: str, pos: str) -> bool:
        """The word's most common sense has this part of speech (avoids words like 'pitch' that are ambiguous)."""
        ss = self.wn.synsets(w)
        return bool(ss) and ss[0].pos() in (("a", "s") if pos == "a" else (pos,))

    def _entry(self, w: str, pos: str) -> Entry | None:
        s = self._first(w, pos)
        if s is None or s.pos() not in (("a", "s") if pos == "a" else (pos,)):
            return None
        # base form only (no plurals or verb forms) and not a proper noun (WordNet keeps proper names capitalised)
        if (
            self.wn.morphy(w, pos if pos != "a" else "a") != w
            or not any(lf.name() == w for lf in s.lemmas())
            or not self._dominant(w, pos)
        ):
            return None
        gloss = s.definition().split(";")[0].strip()
        if not 14 <= len(gloss) <= 80 or GLOSS_BAD.search(gloss) or w[:5] in gloss.lower() or len(gloss.split()) < 3:
            return None
        z = self.zf(w)
        syn = []
        for lem in s.lemmas():
            n = lem.name()
            if (
                n == w
                or not self._ok_word(n)
                or _variant(n, w)
                or n[:5] == w[:5]
                or self.wn.morphy(n, pos) != n
                or not self._dominant(n, pos)
            ):
                continue
            f = self._first(n, pos)
            if f == s and self.zf(n) >= max(3.0, min(z, 4.0) - 0.8):
                syn.append(n)
        ant = []
        for lem in s.lemmas():
            if lem.name() == w:
                for a in lem.antonyms():
                    n = a.name()
                    if (
                        self._ok_word(n)
                        and n[:5] != w[:5]
                        and not n.endswith(w)
                        and not w.endswith(n)
                        and self.wn.morphy(n, pos) == n
                        and self._dominant(n, pos)
                    ):
                        ant.append(n)
        rel = {lf.name() for lf in s.lemmas()} | set(syn) | set(ant)
        for other in self.wn.synsets(
            w
        ):  # every sense of the word, so a secondary meaning cannot make a distractor correct
            rel |= {lf.name() for lf in other.lemmas()}
            for r2 in other.similar_tos() + other.also_sees():
                rel |= {lf.name() for lf in r2.lemmas()}
        for rs in s.hypernyms() + s.hyponyms() + s.similar_tos() + s.also_sees() + s.hypernyms():
            rel |= {lf.name() for lf in rs.lemmas()}
        for a in ant:  # everything near the antonym is also off limits as a distractor
            for sa in self.wn.synsets(a):
                rel |= {lf.name() for lf in sa.lemmas()}
        for sy in syn:
            fs = self._first(sy, pos)
            if fs:
                rel |= {lf.name() for lf in fs.lemmas()}
        return Entry(
            w, pos, tier_of(z), gloss, list(dict.fromkeys(syn))[:4], list(dict.fromkeys(ant))[:2], frozenset(rel)
        )

    def distractors(self, e: Entry, rng: random.Random, n: int = 3, avoid: set | None = None) -> list[Entry]:
        """Unrelated words of the same part of speech and a similar difficulty tier."""
        pool = [
            x
            for t in {max(1, e.tier - 1), e.tier, min(3, e.tier + 1)}
            for x in self.entries.get((e.pos, t), [])
            if x.word not in e.related
            and e.word not in x.related
            and x.word != e.word
            and x.word not in (avoid or ())
            and self.zf(x.word) >= 3.4
        ]
        rng.shuffle(pool)
        out: list[Entry] = []
        s0 = self._first(e.word, e.pos)
        for x in pool:
            sx = self._first(x.word, x.pos)
            sim = (
                s0.path_similarity(sx) if (s0 and sx and e.pos in ("n", "v")) else None
            )  # not meaningful for adjectives
            if sim is not None and sim > 0.2:  # too close in meaning to be a safe wrong answer
                continue
            out.append(x)
            if len(out) == n:
                break
        return out

    def pick(self, pos: str | None, tier: int, rng: random.Random, need: str = "") -> Entry:
        pools = [self.entries.get((p, tier), []) for p in (("a", "v", "n") if pos is None else (pos,))]
        pool = [x for p in pools for x in p if (need != "syn" or x.synonyms) and (need != "ant" or x.antonyms)]
        return rng.choice(pool)


@lru_cache(maxsize=1)
def _build() -> Lexicon:
    with WN_LOCK:
        return Lexicon()


def get() -> Lexicon:
    return _build()
