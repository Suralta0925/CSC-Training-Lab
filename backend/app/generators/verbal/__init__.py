from app.generators import registry
from app.generators.numerical.helpers import FAMILIES, FamilyGenerator
from app.services import wordnet_status


def register_grammar() -> None:
    """Rule-based grammar generators need no corpus, so they are always on."""
    from . import grammar, grammar2  # noqa: F401  (registers the families)

    gen = FamilyGenerator()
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
