import uuid
from dataclasses import dataclass

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import ExerciseResult


@dataclass(frozen=True)
class Best:
    stars: int
    cpm: int


class ExerciseResultRepository:
    def create(self, db: Session, result: ExerciseResult) -> ExerciseResult:
        db.add(result)
        db.commit()
        return result

    def best_cpm(self, db: Session, profile_id: uuid.UUID, slug: str) -> int | None:
        """Best speed among passed attempts, so that mashing keys does not set a record."""
        return (
            db.query(func.max(ExerciseResult.cpm))
            .filter(
                ExerciseResult.profile_id == profile_id,
                ExerciseResult.exercise_slug == slug,
                ExerciseResult.stars > 0,
            )
            .scalar()
        )

    def passed(self, db: Session, profile_id: uuid.UUID) -> dict[str, Best]:
        rows = (
            db.query(ExerciseResult.exercise_slug, func.max(ExerciseResult.stars), func.max(ExerciseResult.cpm))
            .filter(ExerciseResult.profile_id == profile_id, ExerciseResult.stars > 0)
            .group_by(ExerciseResult.exercise_slug)
            .all()
        )
        return {slug: Best(stars=stars, cpm=cpm) for slug, stars, cpm in rows}


exercise_result_repository = ExerciseResultRepository()
