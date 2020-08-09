import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.middleware.profile import get_profile_id
from app.api.schemas.result_schema import ResultCreateSchema, ResultResponseSchema
from app.config.db import get_db
from app.content.course import course
from app.models import ExerciseResult
from app.services.repository.exercise_result import exercise_result_repository
from app.services.scoring import score

results_router = APIRouter(prefix="/results", tags=["Results"])


@results_router.post("", response_model=ResultResponseSchema, status_code=201)
def create_result(
    data: ResultCreateSchema,
    db: Session = Depends(get_db),
    profile_id: uuid.UUID = Depends(get_profile_id),
):
    exercise = course.get_exercise(data.exercise_slug)
    result = score(len(exercise.text), data.errors, data.duration_ms, exercise.module.target_cpm)
    previous_best = exercise_result_repository.best_cpm(db, profile_id, exercise.slug)
    exercise_result_repository.create(
        db,
        ExerciseResult(
            profile_id=profile_id,
            exercise_slug=exercise.slug,
            errors=data.errors,
            duration_ms=data.duration_ms,
            cpm=result.cpm,
            accuracy=result.accuracy,
            stars=result.stars,
        ),
    )
    return ResultResponseSchema(
        cpm=result.cpm,
        accuracy=result.accuracy,
        errors=data.errors,
        duration_ms=data.duration_ms,
        stars=result.stars,
        is_record=result.stars > 0 and previous_best is not None and result.cpm > previous_best,
        previous_best_cpm=previous_best,
    )
