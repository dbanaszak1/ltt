from typing import Optional

from pydantic import BaseModel, Field


class ResultCreateSchema(BaseModel):
    exercise_slug: str = Field(max_length=100)
    errors: int = Field(ge=0, le=100_000)
    duration_ms: int = Field(ge=100, le=24 * 60 * 60 * 1000)


class ResultResponseSchema(BaseModel):
    cpm: int
    accuracy: float
    errors: int
    duration_ms: int
    stars: int
    is_record: bool
    previous_best_cpm: Optional[int] = None
