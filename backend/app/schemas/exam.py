from datetime import datetime

from pydantic import BaseModel, Field


class SessionCreate(BaseModel):
    mode: str = Field(pattern="^(topic|subject|mixed|mistakes|mock)$")
    leaf_keys: list[str] = Field(default_factory=list)
    topic_code: str | None = None
    subject_code: str | None = None
    count: int = Field(default=10, ge=1, le=200)
    difficulty: int | None = Field(default=None, ge=1, le=3)
    minutes: int | None = Field(default=None, ge=1, le=600)
    seed: int | None = None
    label: str | None = None


class AnswerIn(BaseModel):
    chosen: int = Field(ge=0, le=9)
    time_spent_s: float | None = Field(default=None, ge=0)


class MarkIn(BaseModel):
    marked: bool


class ReflectionIn(BaseModel):
    error_category: str | None = None
    reflection: str | None = Field(default=None, max_length=2000)


class QuestionView(BaseModel):
    position: int
    leaf: str
    stem: str
    passage: str | None
    extra: dict
    options: list[str]
    difficulty: int
    marked: bool
    chosen: int | None
    locked: bool
    revealed: bool
    answer: int | None = None
    is_correct: bool | None = None
    explanations: list[str] | None = None
    concept: str | None = None
    tip: str | None = None
    error_category: str | None = None
    reflection: str | None = None


class SessionView(BaseModel):
    id: int
    mode: str
    label: str
    started_at: datetime
    deadline_at: datetime | None
    remaining_s: int | None
    submitted_at: datetime | None
    score: int | None
    total: int
    answered: int
    questions: list[QuestionView]


class SessionSummary(BaseModel):
    id: int
    mode: str
    label: str
    started_at: datetime
    submitted_at: datetime | None
    score: int | None
    total: int
