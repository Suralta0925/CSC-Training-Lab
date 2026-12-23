from pydantic import BaseModel, Field


class SettingsIn(BaseModel):
    values: dict[str, str | int | float | bool | list | dict | None] = Field(default_factory=dict)


class RestoreIn(BaseModel):
    name: str


class ResetIn(BaseModel):
    confirm: str = ""
