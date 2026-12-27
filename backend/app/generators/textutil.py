"""Small text helpers shared by generator modules."""


def cap(s: str) -> str:
    """Upper-case the first letter and leave the rest alone (str.capitalize would lower-case the rest)."""
    return s[0].upper() + s[1:]
