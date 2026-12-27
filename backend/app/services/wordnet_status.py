"""Reports whether the locally installed NLTK WordNet corpus is usable. Never downloads anything."""

from functools import lru_cache


@lru_cache(maxsize=1)
def available() -> bool:
    try:
        from nltk.corpus import wordnet as wn

        return len(wn.synsets("test")) > 0
    except Exception:
        return False


def status() -> dict:
    ok = available()
    return {
        "available": ok,
        "message": "ready"
        if ok
        else "WordNet corpus not installed. Run scripts/setup.sh or: python -m nltk.downloader wordnet",
    }
