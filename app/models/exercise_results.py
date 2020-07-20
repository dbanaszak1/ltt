import uuid

from sqlalchemy import Float, Index, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, CreatedAtMixin


class ExerciseResult(CreatedAtMixin, Base):
    __tablename__ = "exercise_results"
    __table_args__ = (Index("ix_exercise_results_profile_slug", "profile_id", "exercise_slug"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    # random id kept in the browser cookie, there are no accounts
    profile_id: Mapped[uuid.UUID] = mapped_column(Uuid)
    # exercises live in app/content, not in the database
    exercise_slug: Mapped[str] = mapped_column(String(100))
    errors: Mapped[int]
    duration_ms: Mapped[int]
    cpm: Mapped[int]
    accuracy: Mapped[float] = mapped_column(Float)
    stars: Mapped[int]
