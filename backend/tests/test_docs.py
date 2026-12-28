"""Documentation must not drift from the code: routes, migrations and links."""

import re
from pathlib import Path

from app.main import create_app

DOCS = Path(__file__).resolve().parents[2] / "docs"
VERSIONS = Path(__file__).resolve().parents[1] / "alembic" / "versions"


def _norm(path: str) -> str:
    return re.sub(r"\{[^}]+\}", "{}", path)


def test_every_api_route_is_described_in_architecture_md(data_dir):
    text = _norm((DOCS / "ARCHITECTURE.md").read_text(encoding="utf-8"))
    missing = [p for p in create_app().openapi()["paths"] if _norm(p) not in text]
    assert missing == [], f"routes missing from docs/ARCHITECTURE.md: {missing}"


def test_architecture_names_the_latest_migration():
    latest = sorted(p.stem for p in VERSIONS.glob("0*.py"))[-1]
    assert latest in (DOCS / "ARCHITECTURE.md").read_text(encoding="utf-8")


def test_relative_links_in_docs_resolve():
    broken = []
    for md in [*DOCS.glob("*.md"), DOCS.parent / "README.md"]:
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / target).exists():
                broken.append(f"{md.name} -> {target}")
    assert broken == []
