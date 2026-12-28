"""Loads the syllabus and curated questions. Idempotent: only adds what is missing, never deletes or edits user data."""

import json
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.generators.base import QuestionDraft
from app.models import Question, QuestionCategory, QuestionOption
from app.repositories import settings as settings_repo
from app.services import content_pack, lessons

SEED_DIR = Path(__file__).resolve().parents[1] / "resources" / "seed"
SEED_VERSION = 10  # 10: edges for the B3 lessons; 9: edges for the B2 lessons; 8: edges for the foundations lessons; 7: edges for the arithmetic lessons; 6: edges for the ratio lessons; 5: lesson prerequisites are copied into concept_prerequisites; 2: adds the legacy generated pool; 3: adds curated_questions_d.json (General Information, built by scripts/build_curated_d.py); 4: examinations and content packs


def load_curated(file: str = "curated_questions.json", source: str = "curated") -> list[QuestionDraft]:
    out = []
    for r in json.loads((SEED_DIR / file).read_text()):
        out.append(
            QuestionDraft(
                leaf_key=r["leaf"],
                difficulty=r["difficulty"],
                stem=r["stem"],
                options=r["options"],
                answer=r["answer"],
                explanations=r["explanations"],
                passage=r["passage"],
                extra={k: v for k, v in (r.get("extra") or {}).items() if v},
                concept=r["concept"],
                tip=r["tip"],
                source=source,
            )
        )
    return out


def seed(db: Session) -> dict:
    pack = json.loads((SEED_DIR / "csc_professional.json").read_text())
    pack["prerequisites"] = [*(pack.get("prerequisites") or []), *lessons.prerequisite_edges()]
    added = content_pack.install(db, pack, subjects=json.loads((SEED_DIR / "syllabus.json").read_text()))
    added.pop("prerequisites")
    added["questions"] = 0
    cats = {c.leaf_key: c for c in db.scalars(select(QuestionCategory))}
    have = set(db.scalars(select(Question.content_hash)))
    for q in (
        load_curated()
        + load_curated("curated_questions_d.json")
        + load_curated("legacy_generated_questions.json", "legacy")
    ):
        h = q.content_hash()
        if h in have or q.leaf_key not in cats:
            continue
        have.add(h)
        db.add(
            Question(
                category_id=cats[q.leaf_key].id,
                source=q.source,
                difficulty=q.difficulty,
                stem=q.stem,
                passage=q.passage,
                extra_json=q.extra or None,
                concept=q.concept,
                tip=q.tip,
                content_hash=h,
                options=[
                    QuestionOption(position=i, text=t, is_correct=i == q.answer, explanation=q.explanations[i])
                    for i, t in enumerate(q.options)
                ],
            )
        )
        added["questions"] += 1
    settings_repo.put(db, "seed_version", SEED_VERSION)
    return added


def ensure_seeded(db: Session) -> dict | None:
    cur = settings_repo.get_all(db).get("seed_version")
    if cur == SEED_VERSION:
        return None
    return seed(db)
