from typing import Optional

from pydantic import BaseModel


class ExerciseListItemSchema(BaseModel):
    slug: str
    title: str
    stars: int  # 0 = not passed yet
    best_cpm: Optional[int]


class SectionSchema(BaseModel):
    slug: str
    title: str
    description: str
    exercises: list[ExerciseListItemSchema]


class ModuleSchema(BaseModel):
    slug: str
    title: str
    subtitle: str
    description: str
    target_cpm: int
    sections: list[SectionSchema]


class LinkSchema(BaseModel):
    slug: str
    title: str


class ExerciseSchema(BaseModel):
    slug: str
    title: str
    text: str
    number: int
    section_title: str
    section_size: int
    module: LinkSchema
    next: Optional[LinkSchema]
    best_cpm: Optional[int]


class KeySchema(BaseModel):
    id: str
    label: str
    shifted: str
    alt: str
    finger: str
    width: float


class HintSchema(BaseModel):
    keys: list[str]
    fingers: list[str]


class KeyboardSchema(BaseModel):
    rows: list[list[KeySchema]]
    keymap: dict[str, HintSchema]
    fingers: dict[str, str]
