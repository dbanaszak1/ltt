import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.middleware.profile import get_profile_id
from app.api.schemas.course_schema import (
    ExerciseListItemSchema,
    ExerciseSchema,
    KeyboardSchema,
    LinkSchema,
    ModuleSchema,
    SectionSchema,
)
from app.config.db import get_db
from app.constants.keyboard import FINGERS, KEYBOARD_ROWS, KEYMAP
from app.content.course import Section, course
from app.services.repository.exercise_result import Best, exercise_result_repository

course_router = APIRouter(tags=["Course"])


def _section_schema(section: Section, passed: dict[str, Best]) -> SectionSchema:
    exercises = []
    for exercise in section.exercises:
        best = passed.get(exercise.slug)
        exercises.append(
            ExerciseListItemSchema(
                slug=exercise.slug,
                title=exercise.title,
                stars=best.stars if best else 0,
                best_cpm=best.cpm if best else None,
            )
        )
    return SectionSchema(slug=section.slug, title=section.title, description=section.description, exercises=exercises)


@course_router.get("/course", response_model=list[ModuleSchema])
def get_course(db: Session = Depends(get_db), profile_id: uuid.UUID = Depends(get_profile_id)):
    passed = exercise_result_repository.passed(db, profile_id)
    return [
        ModuleSchema(
            slug=module.slug,
            title=module.title,
            subtitle=module.subtitle,
            description=module.description,
            target_cpm=module.target_cpm,
            sections=[_section_schema(section, passed) for section in module.sections],
        )
        for module in course.modules
    ]


@course_router.get("/exercises/{slug}", response_model=ExerciseSchema)
def get_exercise(slug: str, db: Session = Depends(get_db), profile_id: uuid.UUID = Depends(get_profile_id)):
    exercise = course.get_exercise(slug)
    following = course.next_after(exercise)
    return ExerciseSchema(
        slug=exercise.slug,
        title=exercise.title,
        text=exercise.text,
        number=exercise.number,
        section_title=exercise.section.title,
        section_size=len(exercise.section.exercises),
        module=LinkSchema(slug=exercise.module.slug, title=exercise.module.title),
        next=LinkSchema(slug=following.slug, title=following.title) if following else None,
        best_cpm=exercise_result_repository.best_cpm(db, profile_id, exercise.slug),
    )


@course_router.get("/keyboard", response_model=KeyboardSchema)
def get_keyboard():
    return {"rows": KEYBOARD_ROWS, "keymap": KEYMAP, "fingers": FINGERS}
