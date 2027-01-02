import re

from app.generators import registry
from app.generators.numerical.helpers import FAMILIES, FamilyGenerator
from app.services import wordnet_status

# A3 stems whose right option is a whole correct sentence (the "WRONG article" item asks for the mistake instead).
SENTENCE_STEMS = ("Which sentence", "Which choice correctly joins", "Which of the following is a complete sentence")


class GrammarGenerator(FamilyGenerator):
    """Adds the corrected sentence to feedback where the right option already is one."""

    def generate(self, leaf_key, difficulty, rng):
        q = super().generate(leaf_key, difficulty, rng)
        wants = leaf_key.startswith("A3/") and "corrected" not in q.extra
        if wants and q.stem.startswith(SENTENCE_STEMS) and "WRONG" not in q.stem:
            q.extra["corrected"] = q.options[q.answer]
        if leaf_key == "A2/Transitional words" and "corrected" not in q.extra:
            m = re.search(r"“(.*___.*)”", q.stem)
            if m:
                q.extra["corrected"] = m.group(1).replace("___", q.options[q.answer])
        return q


def register_grammar() -> None:
    """Rule-based grammar generators need no corpus, so they are always on."""
    from . import grammar, grammar2  # noqa: F401  (registers the families)

    gen = GrammarGenerator()
    gen.leaf_keys = sorted(k for k in FAMILIES if k.startswith(("A2/", "A3/", "A4/", "A5/", "A6/")))
    registry.register(gen)


def register_vocab() -> None:
    """Table-driven vocabulary, paragraph and reading generators; their data ships with the code, so they are always on."""
    from . import paragraph, reading, vocab  # noqa: F401
    from .bank import TableGenerator

    registry.register(TableGenerator())


def register_all() -> bool:
    """Enables WordNet-dependent generators only when the local corpus is installed."""
    register_grammar()
    register_vocab()
    if not wordnet_status.available():
        return False
    from .wordnet_vocab import WordNetVocab

    registry.register(WordNetVocab())
    return True
