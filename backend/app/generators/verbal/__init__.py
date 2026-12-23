from app.generators import registry
from app.services import wordnet_status


def register_all() -> bool:
    """Enables WordNet-dependent generators only when the local corpus is installed."""
    if not wordnet_status.available():
        return False
    from .wordnet_vocab import WordNetVocab
    registry.register(WordNetVocab())
    return True
