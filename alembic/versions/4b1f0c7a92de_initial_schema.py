"""initial schema

Revision ID: 4b1f0c7a92de
Revises:
Create Date: 2026-12-29 09:00:00

"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "4b1f0c7a92de"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "exercise_results",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("profile_id", sa.Uuid(), nullable=False),
        sa.Column("exercise_slug", sa.String(length=100), nullable=False),
        sa.Column("errors", sa.Integer(), nullable=False),
        sa.Column("duration_ms", sa.Integer(), nullable=False),
        sa.Column("cpm", sa.Integer(), nullable=False),
        sa.Column("accuracy", sa.Float(), nullable=False),
        sa.Column("stars", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        schema="ltt",
    )
    op.create_index(
        "ix_exercise_results_profile_slug", "exercise_results", ["profile_id", "exercise_slug"], schema="ltt"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index("ix_exercise_results_profile_slug", table_name="exercise_results", schema="ltt")
    op.drop_table("exercise_results", schema="ltt")
