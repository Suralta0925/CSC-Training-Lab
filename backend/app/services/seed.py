"""Loads the syllabus and curated questions. Idempotent: only adds what is missing, never deletes or edits user data."""
import json
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.generators.base import QuestionDraft
from app.models import Question, QuestionCategory, QuestionOption, Subject
from app.repositories import settings as settings_repo

SEED_DIR = Path(__file__).resolve().parents[1] / "resources" / "seed"
SEED_VERSION = 3   # 2: adds the legacy generated pool; 3: adds curated_questions_d.json (General Information, built by scripts/build_curated_d.py)


def load_curated(file: str = "curated_questions.json", source: str = "curated") -> list[QuestionDraft]:
    out = []
    for r in json.loads((SEED_DIR / file).read_text()):
        out.append(QuestionDraft(leaf_key=r["leaf"], difficulty=r["difficulty"], stem=r["stem"], options=r["options"],
                                 answer=r["answer"], explanations=r["explanations"], passage=r["passage"],
                                 extra={k: v for k, v in (r.get("extra") or {}).items() if v},
                                 concept=r["concept"], tip=r["tip"], source=source))
    return out


def seed(db: Session) -> dict:
    added = {"subjects": 0, "categories": 0, "questions": 0}
    subjects = {s.code: s for s in db.scalars(select(Subject))}
    cats = {c.leaf_key: c for c in db.scalars(select(QuestionCategory))}
    for s in json.loads((SEED_DIR / "syllabus.json").read_text()):
        subj = subjects.get(s["code"])
        if not subj:
            subj = Subject(code=s["code"], name=s["name"], description=s["description"])
            db.add(subj); db.flush(); subjects[s["code"]] = subj; added["subjects"] += 1
        for leaf in s["leaves"]:
            if leaf["key"] not in cats:
                c = QuestionCategory(subject_id=subj.id, topic_code=leaf["topic_code"], topic_name=leaf["topic_name"],
                                     group_name=leaf["group"], name=leaf["name"], leaf_key=leaf["key"])
                db.add(c); cats[leaf["key"]] = c; added["categories"] += 1
    db.flush()
    have = set(db.scalars(select(Question.content_hash)))
    for q in load_curated() + load_curated("curated_questions_d.json") + load_curated("legacy_generated_questions.json", "legacy"):
        h = q.content_hash()
        if h in have or q.leaf_key not in cats:
            continue
        have.add(h)
        db.add(Question(category_id=cats[q.leaf_key].id, source=q.source, difficulty=q.difficulty, stem=q.stem,
                        passage=q.passage, extra_json=q.extra or None, concept=q.concept, tip=q.tip, content_hash=h,
                        options=[QuestionOption(position=i, text=t, is_correct=i == q.answer, explanation=q.explanations[i])
                                 for i, t in enumerate(q.options)]))
        added["questions"] += 1
    settings_repo.put(db, "seed_version", SEED_VERSION)
    return added


def ensure_seeded(db: Session) -> dict | None:
    cur = settings_repo.get_all(db).get("seed_version")
    if cur == SEED_VERSION:
        return None
    return seed(db)
