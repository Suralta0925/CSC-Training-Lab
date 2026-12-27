"""Vocabulary generators backed by the local WordNet corpus (Synonyms, Antonyms, context clues)."""

import random

from app.generators.base import GenerationError, QuestionDraft

from . import lexicon

SYN, ANT = "A1/Synonyms", "A1/Antonyms"
DEF, SYNC, ANTC = (
    "A1/Context clues/Definition clues",
    "A1/Context clues/Synonym clues",
    "A1/Context clues/Antonym clues",
)
NOTE = " Questions in this category are machine-generated from the WordNet dictionary."


def _why(x: lexicon.Entry, target: str) -> str:
    return f"“{x.word}” means “{x.gloss}”, which is not what “{target}” means."


def _draft(leaf, d, stem, ans, wrongs, why, concept, tip) -> QuestionDraft:
    opts = [ans] + [w for w, _ in wrongs]
    if len(set(opts)) != len(opts) or len(opts) != 4:
        raise GenerationError("options not distinct")
    return QuestionDraft(
        leaf_key=leaf,
        difficulty=d,
        stem=stem,
        options=opts,
        answer=0,
        explanations=[why] + [r for _, r in wrongs],
        concept=concept,
        tip=tip + NOTE,
    )


class WordNetVocab:
    leaf_keys = [SYN, ANT, DEF, SYNC, ANTC]

    def generate(self, leaf: str, d: int, rng: random.Random) -> QuestionDraft:
        lx = lexicon.get()
        with lexicon.WN_LOCK:
            return self._generate(lx, leaf, d, rng)

    def _generate(self, lx, leaf: str, d: int, rng: random.Random) -> QuestionDraft:
        if leaf == SYN:
            return self._syn(lx, d, rng)
        if leaf == ANT:
            return self._ant(lx, d, rng)
        if leaf == DEF:
            return self._def(lx, d, rng)
        if leaf == SYNC:
            return self._synclue(lx, d, rng)
        return self._antclue(lx, d, rng)

    def _syn(self, lx, d, rng):
        e = lx.pick(rng.choice(["a", "v", "n"]), d, rng, "syn")
        ans = rng.choice(e.synonyms)
        bad = lx.distractors(e, rng, avoid={ans})
        if len(bad) < 3:
            raise GenerationError("not enough safe distractors")
        stem = rng.choice(
            [
                f"Which word is closest in meaning to {e.word.upper()}?",
                f"Choose the synonym of {e.word.upper()}.",
                f"Which word means almost the same as {e.word.upper()}?",
            ]
        )
        if rng.random() < 0.3:
            stem = f"Which word means “{e.gloss}”?"
            ans = e.word
            bad = lx.distractors(e, rng, avoid={ans})
            if len(bad) < 3:
                raise GenerationError("not enough safe distractors")
            return _draft(
                SYN,
                d,
                stem,
                ans,
                [(x.word, _why(x, e.word)) for x in bad[:3]],
                f"“{e.word}” means “{e.gloss}”.",
                "Synonyms",
                "Match the meaning, not the spelling or the topic.",
            )
        return _draft(
            SYN,
            d,
            stem,
            ans,
            [(x.word, _why(x, e.word)) for x in bad[:3]],
            f"“{e.word}” means “{e.gloss}”. “{ans}” has nearly the same meaning.",
            "Synonyms",
            "Match the meaning, not the spelling or the topic.",
        )

    def _ant(self, lx, d, rng):
        e = lx.pick(rng.choice(["a", "v", "n"]), d, rng, "ant")
        ans = e.antonyms[0]
        wrongs = []
        if e.synonyms:
            wrongs.append(
                (
                    e.synonyms[0],
                    f"“{e.synonyms[0]}” means almost the same as “{e.word}”. It is a synonym, not an antonym.",
                )
            )
        for x in lx.distractors(e, rng, 3, avoid={ans}):
            if len(wrongs) < 3:
                wrongs.append((x.word, f"“{x.word}” means “{x.gloss}”, which is not the opposite of “{e.word}”."))
        if len(wrongs) < 3:
            raise GenerationError("not enough safe distractors")
        stem = rng.choice(
            [f"Choose the antonym of {e.word.upper()}.", f"Which word is opposite in meaning to {e.word.upper()}?"]
        )
        return _draft(
            ANT,
            d,
            stem,
            ans,
            wrongs,
            f"“{e.word}” means “{e.gloss}”. Its opposite is “{ans}”.",
            "Antonyms",
            "Find the exact opposite, and beware of synonyms used as traps.",
        )

    def _def(self, lx, d, rng):
        e = lx.pick("a", d, rng, "syn")
        ans = e.synonyms[0]
        bad = lx.distractors(e, rng, avoid={ans})
        if len(bad) < 3:
            raise GenerationError("not enough safe distractors")
        return _draft(
            DEF,
            d,
            f"The report uses the word “{e.word}”, meaning “{e.gloss}”. Which word is closest in meaning to {e.word.upper()}?",
            ans,
            [(x.word, _why(x, e.word)) for x in bad[:3]],
            f"The clue after the comma defines the word: {e.word} means “{e.gloss}”, so “{ans}” fits.",
            "Definition clues",
            "A definition clue restates the word right beside it, often after a comma, a dash, or “meaning”.",
        )

    def _synclue(self, lx, d, rng):
        e = lx.pick("a", d, rng, "syn")
        wrongs = [(x.gloss, f"This is the meaning of “{x.word}”, not “{e.word}”.") for x in lx.distractors(e, rng, 3)]
        if len(wrongs) < 3:
            raise GenerationError("not enough safe distractors")
        return _draft(
            SYNC,
            d,
            f"The auditors described the finding as “{e.word}”, or “{e.synonyms[0]}”, in their summary. As used here, {e.word.upper()} most nearly means:",
            e.gloss,
            wrongs,
            f"“{e.word}” is restated as “{e.synonyms[0]}”, so it means “{e.gloss}”.",
            "Synonym clues",
            "A synonym clue gives another word for the hard word, often after “or” or a comma.",
        )

    def _antclue(self, lx, d, rng):
        for _ in range(30):
            e = lx.pick("a", d, rng, "ant")
            a = lx.by_word.get((e.antonyms[0], "a"))
            if a:
                break
        else:
            raise GenerationError("no adjective with a known antonym")
        wrongs = [(a.gloss, f"This is the meaning of “{a.word}”, the opposite of “{e.word}”.")]
        wrongs += [(x.gloss, f"This is the meaning of “{x.word}”, not “{e.word}”.") for x in lx.distractors(e, rng, 2)]
        if len(wrongs) < 3:
            raise GenerationError("not enough safe distractors")
        return _draft(
            ANTC,
            d,
            f"Unlike the {a.word} first version, the second version was {e.word}. As used here, {e.word.upper()} most nearly means:",
            e.gloss,
            wrongs,
            f"“Unlike” signals a contrast. The first version was “{a.word}” ({a.gloss}), so “{e.word}” means “{e.gloss}”.",
            "Antonym clues",
            "Words such as “unlike”, “but” and “however” signal that the hard word is the opposite of a word you know.",
        )
